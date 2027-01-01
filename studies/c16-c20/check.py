"""Calculates C16 to C20 a second time with GAMS, Octave, MATLAB and another method in Python. Writes data/checks.json.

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

import models as m

HERE = Path(__file__).parent
OCTAVE, GAMS = shutil.which("octave"), shutil.which("gams")
FORT = slice(0, 336)                            # hours that fit into the free GAMS licence
JULY = slice(4584, 4920)                        # two weeks in July


def data(**series):
    """A GAMS file with one parameter per series and the scalars."""
    n = max([len(v) for v in series.values() if np.ndim(v)], default=0)
    text = f"Set t /t001*t{n}/;\n" if n else ""
    for k, v in series.items():
        rows = "\n".join(f"t{i + 1:03d} {float(x)!r}" for i, x in enumerate(v)) if np.ndim(v) else ""
        text += f"Parameter {k}(t) /\n{rows}\n/;\n" if np.ndim(v) else f"Scalar {k} /{float(v)!r}/;\n"
    return text


def gams(model, solver, series, *extra):
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "data.gms").write_text(data(**series))
        r = subprocess.run([GAMS, str(HERE / "models" / f"{model}.gms"), "lo=3", f"lp={solver}", f"mip={solver}", f"idir={d}", *extra], cwd=d, capture_output=True, text=True, timeout=60)
        if "Unknown solver name" in r.stdout + r.stderr:
            return "SKIP"
        out = Path(d) / "out.txt"
        v = [float(x) for x in out.read_text().split()] if out.exists() and not r.returncode else [0]
        return v[1] if v[0] in (1, 8) else None


def fewest(made, room, tank=550.0):
    """Fewest homes for some hours, as a fraction. For every stretch of hours: what is made minus the tank must find a place."""
    a, b = np.r_[0, np.cumsum(made)], np.r_[0, np.cumsum(room)]
    need = [((a[i + 1:] - a[i] - tank) / np.maximum(b[i + 1:] - b[i], 1e-12)).max() for i in range(len(made)) if b[-1] > b[i]]
    return max(need)


def main():
    res, rows = json.loads((HERE / "data" / "results.json").read_text()), []

    def add(study, program, what, value, reference, tol):
        ok = "SKIP" if value == "SKIP" else "PASS" if value is not None and abs(value - reference) <= tol * abs(reference) else "FAIL"
        rows.append(dict(study=study, program=program, what=what, value=value, python=reference, tolerance=tol, result=ok))

    def skip(program, why):
        rows.append(dict(study="all", program=program, what=why, result="SKIP"))

    price = m.PRICE[FORT]
    made, into, _ = m.run(price, 500.0, 250.0, 250.0)
    money, _, extra = m.surplus(200, 76, price)
    sun = np.minimum(m.PV * m.solar(m.SKY["sestu_sun_wm2"], m.SKY["sestu_temp_c"]), m.CELLS)[JULY] * 1000 / m.KWH
    room = m.home()[JULY] * m.share(.2) / m.LOW
    if GAMS:
        jobs = [("C16", "c16", s, "EUR for power in two weeks, store for 500 t", m.bill(made, into, price) + 1e-3 * float(into.sum()), 1e-7, dict(p=price), ()) for s in ("cplex", "highs")]
        jobs += [("C17", "c17", "cplex", "GW that must be booked in 2040", res["C17"]["need"]["2040"], 1e-7, {}, ("--full=2040",)), ("C17", "c17", "highs", "GW that must be booked in 2035", res["C17"]["need"]["2035"], 1e-7, {}, ("--full=2035",)),
                 ("C17", "c17", "cplex", "fee if the bookings come five years late", res["C17"]["fee_late"], 1e-7, {}, ("--full=2045", f"--gw={res['C17']['need']['2040']!r}"))]
        jobs += [("C18", "c18", s, "EUR from the surplus of two weeks", money, 1e-7, dict(p=price, extra=extra, steam=m.STEAM, boiler=76.0), ()) for s in ("cplex", "highs")]
        jobs += [("C19", "c19", s, "fewest homes for two weeks in July", float(fewest(sun, room)), 1e-6, dict(made=sun, room=room), ()) for s in ("cplex", "highs")]
        jobs += [("C20", "c20", s, f"EUR earned in two weeks with {n}", m.dispatch(price, m.fuel_price(v, 4.0))[1], 1e-6, dict(p=price, cost=m.fuel_price(v, 4.0)), ()) for s, n, v in (("cplex", "natural gas", 0), ("highs", "50 % hydrogen", .5))]
        with ThreadPoolExecutor(3) as ex:
            done = [ex.submit(gams, j[1], j[2], j[6], *j[7]) for j in jobs]
            for j, f in zip(jobs, done):
                add(j[0], f"GAMS {j[2].upper()}", j[3], f.result(), j[4], j[5])
    else:
        skip("GAMS", "not installed")
    c = res["C18"]["contract"]["200"]
    ref = [("C16", "EUR/kg for power without a store", res["C16"]["none"], 1e-9), ("C17", "GW that must be booked in 2040", res["C17"]["need"]["2040"], 1e-8), ("C17", "fee if the bookings come five years late", res["C17"]["fee_late"], 1e-8),
           ("C18", "share covered by 200 MW of wind power", c["cover"], 1e-7), ("C18", "EUR/MWh of surplus with the best boiler", c["with_steam"], 1e-7), ("C19", "fewest homes for 20 % hydrogen", res["C19"]["need"]["0.2"], 1e-9),
           ("C20", "EUR earned in 2025 with natural gas", res["C20"]["gas"]["profit"], 1e-8), ("C20", "EUR earned in 2025 with 50 % hydrogen", res["C20"]["mix"]["4.0"]["profit"], 1e-8)]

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
    made = np.tile(np.minimum(m.PV * m.solar(m.SKY["sestu_sun_wm2"], m.SKY["sestu_temp_c"]), m.CELLS) * 1000 / m.KWH, 2)
    add("C19", "Python, by stretches", "fewest homes for 20 % hydrogen", int(np.ceil(fewest(made, np.tile(m.home() * m.share(.2) / m.LOW, 2)))), res["C19"]["need"]["0.2"], 1e-9)
    add("C20", "Python, by hand", "EUR/kg at which hydrogen costs as much as gas and CO2", (35 + 56.1 * .0036 * 80) * .03333, res["C20"]["even"], 1e-9)
    (HERE / "data" / "checks.json").write_text(json.dumps(rows, indent=1) + "\n")
    for r in rows:
        print(f'{r["result"]:5}{r["study"]:5}{r["program"]:22}{r["what"]:58}{r.get("value", "")} {r.get("python", "")}')
    n = {k: sum(r["result"] == k for r in rows) for k in ("PASS", "FAIL", "SKIP")}
    print(n)
    return n["FAIL"]


if __name__ == "__main__":
    sys.exit(bool(main()))
