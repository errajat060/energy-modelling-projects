"""Calculates C11 to C15 a second time with GAMS, Octave, MATLAB and another method in Python. Writes data/checks.json.

Every line is a real comparison of two numbers. A missing program is reported as SKIP, never as PASS.
MATLAB: run scripts/matlab_checks.m in MATLAB. It saves data/matlab.json, and this file compares it.
"""
import json
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
from scipy.optimize import linprog, minimize_scalar
from scipy.sparse import diags, eye, hstack

import models as m

HERE = Path(__file__).parent
OCTAVE, GAMS = shutil.which("octave"), shutil.which("gams")
FORT = slice(0, 336)                            # hours that fit into the free GAMS licence
MAY = slice(2904, 3240)                         # two weeks in spring with much sun in the south
EVERY = slice(0, 8760, 26)                      # every 26th hour: all hours of the day and all seasons


def data(**series):
    """A GAMS file with one parameter per series and the scalars."""
    n = max(len(v) for v in series.values() if np.ndim(v))
    text = f"Set t /t001*t{n}/; Alias (t, tt);\n"
    for k, v in series.items():
        rows = "\n".join(f"t{i + 1:03d} {float(x)!r}" for i, x in enumerate(v)) if np.ndim(v) else ""
        text += f"Parameter {k}(t) /\n{rows}\n/;\n" if np.ndim(v) else f"Scalar {k} /{float(v)!r}/;\n"
    return text


def gams(model, solver, series, *extra):
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "data.gms").write_text(data(**series))
        r = subprocess.run([GAMS, str(HERE / "models" / f"{model}.gms"), "lo=3", f"lp={solver}", f"idir={d}", *extra], cwd=d, capture_output=True, text=True, timeout=60)
        if "Unknown solver name" in r.stdout + r.stderr:
            return "SKIP"
        out = Path(d) / "out.txt"
        v = [float(x) for x in out.read_text().split()] if out.exists() and not r.returncode else [0]
        return v[1] if v[0] == 1 else None


def sample_cost(sun):
    """Lowest EUR per kg for the hours in sun, one ratio for all."""
    full = lambda q: np.minimum(q * sun, 1).sum()
    cost = lambda q: (m.yearly(m.PLANT * 1000) + m.yearly(m.PV * 1000 * q, .015)) * m.KWH / 1000 / full(q) * len(sun) / 8760
    return minimize_scalar(cost, bounds=(1, 8), method="bounded", options={"xatol": 1e-10}).fun


def battery_lp(power, load, size):
    """The most that a battery can move, as a linear program over the whole year."""
    n = len(power); gap = power - load; step = diags([np.ones(n), -np.ones(n - 1)], [0, -1])
    r = linprog(np.r_[np.zeros(n), -np.ones(n), np.zeros(n)], A_eq=hstack([-m.ROUND * eye(n), eye(n), step]).tocsr(), b_eq=np.zeros(n), method="highs",
                bounds=[*((0, min(size / m.LONG, max(g, 0))) for g in gap), *((0, min(size / m.LONG, max(-g, 0))) for g in gap), *[(0, size)] * n])
    return -r.fun


def main():
    res, rows = json.loads((HERE / "data" / "results.json").read_text()), []

    def add(study, program, what, value, reference, tol):
        ok = "SKIP" if value == "SKIP" else "PASS" if value is not None and abs(value - reference) <= tol * abs(reference) else "FAIL"
        rows.append(dict(study=study, program=program, what=what, value=value, python=reference, tolerance=tol, result=ok))

    def skip(program, why):
        rows.append(dict(study="all", program=program, what=why, result="SKIP"))

    price, use, top = m.PRICE[FORT], m.fills(336), res["C12"]["mw"] * 1000 / m.STATION
    power = m.FARM * m.wind(m.SKY["papenburg_wind_ms"], m.HUB, 11.0); load = power.mean()
    made, need = (x[MAY] for x in m.south(2.0)); stuck = np.maximum(made - need - m.LINE, 0)
    sun = m.solar(m.SKY["brindisi_sun_wm2"], m.SKY["brindisi_temp_c"])[EVERY]
    if GAMS:
        fort, grid = dict(p=price, use=use, top=top), dict(made=made, need=need)
        jobs = [("C11", "c11", s, "EUR earned in two weeks with hydrogen at " + h + " EUR/kg", m.site(float(h), 100, 70, 50, price, 20.0), 1e-7, dict(p=price), (f"--h2={h}",)) for h, s in (("4", "cplex"), ("2", "highs"))]
        jobs += [("C12", "c12", s, "EUR for power in two weeks", float(m.plan(price, 300.0, res["C12"]["mw"], use) @ price * m.STATION / 1000), 1e-6, fort, ()) for s in ("cplex", "highs")]
        jobs += [("C12", "c12_peak", s, f"MW of the smallest plant with {k} kg of store", res["C12"]["peak"][k], 1e-6, fort, (f"--store={k}",)) for k, s in (("100", "cplex"), ("200", "highs"))]
        jobs += [("C13", "c13", s, "MWh moved by the battery in two weeks", float(m.battery(power[FORT], load, 4 * load)[0].sum()), 1e-6, dict(wind=power[FORT], load=load), ()) for s in ("cplex", "highs")]
        jobs += [("C14", "c14", s, "MWh lost in two weeks, electrolyzers " + w, float((np.maximum(stuck - 500, 0) if w == "south" else stuck).sum()), 1e-7, grid, (f"--south={int(w == 'south')}",)) for w, s in (("south", "cplex"), ("north", "highs"))]
        jobs += [("C15", "c15", s, "EUR/kg with the best solar field, 337 hours", float(sample_cost(sun)), 1e-6, dict(pv=sun), ()) for s in ("cplex", "highs")]
        with ThreadPoolExecutor(3) as ex:
            done = [ex.submit(gams, j[1], j[2], j[6], *j[7]) for j in jobs]
            for j, f in zip(jobs, done):
                add(j[0], f"GAMS {j[2].upper()}", j[3], f.result(), j[4], j[5])
    else:
        skip("GAMS", "not installed")
    ref = [("C11", "EUR/kg at which hydrogen earns as much as heat", res["C11"]["h2_needed"]["20"], 1e-7), ("C12", "MW of the smallest plant with 200 kg of store", res["C12"]["peak"]["200"], 1e-7), ("C12", "g of CO2 per kWh, mean of the year", res["C12"]["grid_mean"], 1e-9),
           ("C13", "share covered in the same hour", res["C13"]["direct"], 1e-7), ("C13", "share covered with a battery for 4 hours", res["C13"]["size"]["4"]["match"], 1e-7), ("C14", "full hours of 500 MW south of the line, twice the plants", res["C14"]["growth"]["2.0"]["hours"], 1e-7),
           ("C15", "EUR/kg from solar power with the planned field", res["C15"]["ratio"]["plan"]["eur_kg"], 1e-8), ("C15", "EUR/kg with the best solar field", res["C15"]["ratio"]["best"]["eur_kg"], 1e-6)]

    def eight(name, v):
        for (s, what, reference, tol), x in zip(ref, v, strict=True):
            add(s, name, what, x, reference, tol)

    if OCTAVE:
        r = subprocess.run([OCTAVE, "--no-gui", "--quiet", "models/checks.m"], cwd=HERE, capture_output=True, text=True)
        eight("GNU Octave", [float(x) for x in r.stdout.split()[-8:]] if r.returncode == 0 else [None] * 8)
    else:
        skip("GNU Octave", "not installed")
    saved = HERE / "data" / "matlab.json"
    if saved.exists():
        eight("MATLAB", json.loads(saved.read_text())["values"])
    else:
        skip("MATLAB", "not run yet, start scripts/matlab_checks.m in MATLAB")
    add("C13", "Python, HiGHS", "MWh moved by the battery in the whole year", float(battery_lp(power, load, 4 * load)), float(m.battery(power, load, 4 * load)[0].sum()), 1e-6)
    add("C15", "Python, by hand", "full hours for 260 million m3 with 160 MW", 260e6 * .08988 * 54 / 160000, res["C15"]["need_hours"], 1e-9)
    (HERE / "data" / "checks.json").write_text(json.dumps(rows, indent=1) + "\n")
    for r in rows:
        print(f'{r["result"]:5}{r["study"]:5}{r["program"]:18}{r["what"]:60}{r.get("value", "")} {r.get("python", "")}')
    n = {k: sum(r["result"] == k for r in rows) for k in ("PASS", "FAIL", "SKIP")}
    print(n)
    return n["FAIL"]


if __name__ == "__main__":
    sys.exit(bool(main()))
