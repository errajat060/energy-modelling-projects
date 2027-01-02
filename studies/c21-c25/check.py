"""Calculates C21 to C25 a second time with GAMS, MATLAB and another method in Python. Writes data/checks.json.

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
MAC = Path("/Library/Frameworks/GAMS.framework/Versions/Current/Resources/gams")
GAMS = shutil.which("gams") or (str(MAC) if MAC.exists() else None)


def gams(model, solver, *extra):
    with tempfile.TemporaryDirectory() as d:
        price = m.PRICE[m.MAY]                                   # hours that fit into the free GAMS licence
        rows = "\n".join(f"t{i + 1:03d} {float(x)!r}" for i, x in enumerate(price))
        (Path(d) / "data.gms").write_text(f"Set t /t001*t{len(price)}/;\nParameter p(t) /\n{rows}\n/;\n")
        r = subprocess.run([GAMS, str(HERE / "models" / f"{model}.gms"), "lo=3", f"lp={solver}", f"idir={d}", *extra], cwd=d, capture_output=True, text=True, timeout=60)
        if "Unknown solver name" in r.stdout + r.stderr:
            return "SKIP"
        out = Path(d) / "out.txt"
        v = [float(x) for x in out.read_text().split()] if out.exists() and not r.returncode else [0]
        return v[1] if v[0] == 1 else None


def main():
    res, rows = json.loads((HERE / "data" / "results.json").read_text()), []

    def add(study, program, what, value, reference, tol):
        ok = "SKIP" if value == "SKIP" else "PASS" if value is not None and abs(value - reference) <= tol * abs(reference) else "FAIL"
        rows.append(dict(study=study, program=program, what=what, value=value, python=reference, tolerance=tol, result=ok))

    def skip(program, why):
        rows.append(dict(study="all", program=program, what=why, result="SKIP"))

    c21, c22, c23, c24, c25 = (res[k] for k in ("C21", "C22", "C23", "C24", "C25"))
    if GAMS:
        jobs = [("C21", "c21", s, f"EUR saved in two weeks, {float(r):.0%} per hour", c21["ramps"][r]["two_weeks"], (f"--ramp={r}",)) for s, r in (("cplex", "0.05"), ("highs", "0.05"), ("cplex", "0.02"), ("highs", "0.02"))]
        jobs += [("C23", "c23", s, "days of mean use in the smallest store", c23["store_days"], ()) for s in ("cplex", "highs")]
        with ThreadPoolExecutor(3) as ex:
            done = [ex.submit(gams, j[1], j[2], *j[5]) for j in jobs]
            for j, f in zip(jobs, done):
                add(j[0], f"GAMS {j[2].upper()}", j[3], f.result(), j[4], 1e-7)
    else:
        skip("GAMS", "not installed")
    near, far = c25["km"]["100"], c25["km"]["200"]
    ref = [("C22", "hours with hydrogen at 2 EUR/kg", c22["hours"]["2.0"], 1e-9), ("C22", "hours with hydrogen at 3 EUR/kg", c22["hours"]["3.0"], 1e-9), ("C22", "EUR/kg allowed for 4,000 hours", c22["allowed"]["4000"], 1e-7),
           ("C23", "t of hydrogen per day, best case", c23["left"]["ideal"], 1e-7), ("C23", "t of hydrogen per day, assumed losses", c23["left"]["usual"], 1e-7),
           ("C24", "share covered without a store", c24["mix"]["0"], 1e-7), ("C24", "share covered with a store for a day", c24["mix"]["24"], 1e-7), ("C24", "share covered with a store for a week", c24["mix"]["168"], 1e-7),
           ("C25", "MW per 1,000 km, stations every 100 km", near["mw_1000km"], 1e-6), ("C25", "MW per 1,000 km, stations every 200 km", far["mw_1000km"], 1e-6),
           ("C25", "hours of flow that still fit in, 100 km", near["room_hours_1000km"], 1e-6), ("C25", "hours of flow that still fit in, 200 km", far["room_hours_1000km"], 1e-6)]
    saved = HERE / "data" / "matlab.json"
    if saved.exists():
        for (s, what, reference, tol), x in zip(ref, json.loads(saved.read_text())["values"], strict=True):
            add(s, "MATLAB", what, x, reference, tol)
    else:
        skip("MATLAB", "not run yet, start scripts/matlab_checks.m in MATLAB")
    add("C21", "Python, by hand", "EUR saved in the year if the reformer changes at once", float(np.maximum(m.SMR - m.KWH * m.PRICE, 0).sum()), c21["ramps"]["1.0"]["saved"], 1e-9)
    (HERE / "data" / "checks.json").write_text(json.dumps(rows, indent=1) + "\n")
    for r in rows:
        print(f'{r["result"]:5}{r["study"]:5}{r["program"]:22}{r["what"]:58}{r.get("value", "")} {r.get("python", "")}')
    n = {k: sum(r["result"] == k for r in rows) for k in ("PASS", "FAIL", "SKIP")}
    print(n)
    return n["FAIL"]


if __name__ == "__main__":
    sys.exit(bool(main()))
