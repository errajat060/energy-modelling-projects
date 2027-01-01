"""Calculates C01 to C05 a second time with GAMS, Octave, MATLAB, CoolProp and another method in Python. Writes data/checks.json.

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
WEEKS = 336                                     # hours that fit into the free GAMS licence


def gdx(w):
    """Writes the largest production of two weeks for GAMS."""
    text = f"Set t /t001*t{len(w)}/; Parameter w(t) /\n" + "\n".join(f"t{i + 1:03d} {v!r}" for i, v in enumerate(map(float, w))) + "\n/;\n"
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "w.gms").write_text(text)
        assert subprocess.run([GAMS, "w.gms", "lo=0", f"gdx={HERE / 'data' / 'gams.gdx'}"], cwd=d).returncode == 0


def gams(model, kind, solver, *extra):
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "data").mkdir(); shutil.copy(HERE / "data" / "gams.gdx", Path(d) / "data")
        r = subprocess.run([GAMS, str(HERE / "models" / f"{model}.gms"), "lo=3", f"{kind}={solver}", *extra], cwd=d, capture_output=True, text=True, timeout=60)
        if "Unknown solver name" in r.stdout + r.stderr:
            return "SKIP"
        out = Path(d) / "out.txt"
        v = [float(x) for x in out.read_text().split()] if out.exists() and not r.returncode else [0]
        return v[1] if v[0] in (1, 2, 8) else None


def main():
    res, rows = json.loads((HERE / "data" / "results.json").read_text()), []

    def add(study, program, what, value, reference, tol):
        ok = "SKIP" if value == "SKIP" else "PASS" if value is not None and abs(value - reference) <= tol * abs(reference) else "FAIL"
        rows.append(dict(study=study, program=program, what=what, value=value, python=reference, tolerance=tol, result=ok))

    def skip(program, why):
        rows.append(dict(study="all", program=program, what=why, result="SKIP"))

    cf = m.wind(0); two = cf[:WEEKS]
    if GAMS:
        gdx(np.minimum(two * 600, m.EL) / m.KWH)
        jobs = [("C01", "c01", "lp", s, "t of store, two weeks, 600 MW wind", m.store(600, 2.0, two), 1e-5, ()) for s in ("cplex", "highs")]
        jobs += [("C03", "c03_blend", "lp", "highs", "cost of the small blending test", 6500.0, 1e-9, ())]
        jobs += [("C03", "c03", "mip", s, f"million EUR saved, CO2 price rises to {c}", res["C03"]["contracts"][c]["saving_meur"], 1e-6, (f"--co2={c}",)) for c, s in (("250", "cplex"), ("350", "cplex"), ("350", "cbc"), ("450", "highs"))]
        jobs += [("C04", "c04", "nlp", s, f"EUR/kg at {q} Mt per year", res["C04"]["flows"][q]["total"], 1e-6, (f"--mt={q}",)) for q, s in (("2", "conopt"), ("4", "conopt"), ("4", "ipopt"))]
        with ThreadPoolExecutor(3) as ex:
            done = [ex.submit(gams, j[1], j[2], j[3], *j[7]) for j in jobs]
            for j, f in zip(jobs, done):
                add(j[0], f"GAMS {j[3].upper()}", j[4], f.result(), j[5], j[6])
    else:
        skip("GAMS", "not installed")
    flex, one = res["C02"]["value"]["6"]["flex"], res["C05"]["size"]["1"]
    ref = [("C02", "EUR per year at 6 EUR/kg, best load of every hour", flex["margin"], 1e-6), ("C02", "running hours per year", flex["hours"], 1e-9), ("C02", "EUR/kg at half load", res["C02"]["steady"]["0.5"]["total"], 1e-7),
           ("C03", "break-even price of hydrogen in EUR/kg", res["C03"]["breakeven_h2"]["35|120"], 1e-7), ("C04", "bar before the next compressor", res["C04"]["flows"]["4"]["p2_bar"], 1e-6),
           ("C05", "TWh used by 1 GW", one["twh"], 1e-6), ("C05", "EUR/kg with 1 GW", one["eur_kg"], 1e-6)]

    def seven(name, v):
        for (s, what, reference, tol), x in zip(ref, v):
            add(s, name, what, x, reference, tol)

    if OCTAVE:
        r = subprocess.run([OCTAVE, "--no-gui", "--quiet", "models/checks.m"], cwd=HERE, capture_output=True, text=True)
        seven("GNU Octave", [float(x) for x in r.stdout.split()[-7:]] if r.returncode == 0 else [None] * 7)
    else:
        skip("GNU Octave", "not installed")
    saved = HERE / "data" / "matlab.json"
    if saved.exists():
        seven("MATLAB", json.loads(saved.read_text())["values"])
    else:
        skip("MATLAB", "not run yet, start scripts/matlab_checks.m in MATLAB")
    add("C01", "Python, HiGHS", "t of store, whole year, 600 MW wind", m.store_lp(600, 2.0, cf), m.store(600, 2.0, cf), 1e-6)
    b = res["C03"]["blend"]
    add("C03", "Python, by hand", "cost of the small blending test, 60 gas and 40 hydrogen", 60 * 45 + 40 * 95, b["cost"], 1e-9)
    try:
        from CoolProp.CoolProp import PropsSI
        H = lambda *a: PropsSI(*a, "Hydrogen")
        v = res["C04"]["flows"]["4"]; q, p2 = 4e9 / (8760 * 3600), v["p2_bar"] * 1e5
        add("C04", "CoolProp", "density at 80 bar and 15 C", H("D", "P", 80e5, "T", m.TEMP), m.density(80e5), .005)
        h1 = H("H", "P", p2, "T", m.TEMP); work = H("H", "P", 80e5, "S", H("S", "P", p2, "T", m.TEMP)) - h1
        add("C04", "CoolProp", "MW of one compressor station, real gas", q * work / m.ETA / 1e6, m.compressor(q, p2), .02)
    except ImportError:
        skip("CoolProp", "not installed")
    (HERE / "data" / "checks.json").write_text(json.dumps(rows, indent=1) + "\n")
    for r in rows:
        print(f'{r["result"]:5}{r["study"]:5}{r["program"]:18}{r["what"]:60}{r.get("value", "")} {r.get("python", "")}')
    n = {k: sum(r["result"] == k for r in rows) for k in ("PASS", "FAIL", "SKIP")}
    print(n)
    return n["FAIL"]


if __name__ == "__main__":
    sys.exit(bool(main()))
