"""Calculates the main numbers a second time with other programs and compares them. Writes results/checks.json.

Every line is a real comparison of two numbers. A missing program is reported as SKIP, never as PASS.
MATLAB: open matlab/check.m in MATLAB and press Run. It saves results/matlab.json, and this file compares it.
Run: python check.py
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import model as m

HERE = Path(__file__).resolve().parent
GAMS = os.environ.get("GAMS") or shutil.which("gams")
OCTAVE = shutil.which("octave")
RES = json.loads((HERE / "results" / "results.json").read_text(encoding="utf-8"))


def gams_data():
    return "Parameter part(h) /\n" + "\n".join(f"  h{k + 1} {float(x)!r}" for k, x in enumerate(m.SHAPE)) + "\n/;\n"


GAMS_JOBS = [((f"--c={c}",), [(f"minutes in the queue, {c} dispensers", RES["dispensers"][str(c)]["minutes"], 1e-6)] + ([("kg of hydrogen in the store", RES["store_kg"], 1e-7)] if c == 4 else [])) for c in (3, 4, 5)]
OTHER = [(f"minutes in the queue, {c} dispensers", RES["dispensers"][str(c)]["minutes"], 1e-7) for c in (3, 4, 5)] + [("minutes in the queue, two stations with 2 dispensers", RES["two_stations"]["minutes"], 1e-7), ("kg of hydrogen in the store", RES["store_kg"], 1e-8)]


def gams(solver, *extra):
    """Numbers from gams/model.gms, or SKIP if this solver is not part of the installation."""
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "data.gms").write_text(gams_data(), encoding="utf-8")
        out = Path(d) / "out.txt"
        r = subprocess.run([GAMS, str(HERE / "gams" / "model.gms"), "lo=3", f"lp={solver}", f"idir={d}", f"--out={out}", *extra], cwd=d, capture_output=True, text=True, timeout=100)
        if "Unknown solver name" in r.stdout + r.stderr:
            return "SKIP"
        return [float(x) for x in out.read_text().split()] if out.exists() and r.returncode == 0 else None


def main():
    rows = []

    def add(program, what, value, python, tol):
        ok = value is not None and abs(value - python) <= tol * max(abs(python), 1e-9)
        rows.append({"program": program, "what": what, "value": value, "python": python, "tolerance": tol, "result": "PASS" if ok else "FAIL"})

    def compare(program, references, values):
        for (what, python, tol), x in zip(references, values or [None] * len(references), strict=True):
            add(program, what, x, python, tol)

    def skip(program, why):
        rows.append({"program": program, "what": why, "result": "SKIP"})

    for solver in ("CPLEX", "HIGHS"):
        for extra, references in GAMS_JOBS:
            values = gams(solver, *extra) if GAMS else "SKIP"
            if values == "SKIP":
                skip(f"GAMS {solver}", "not installed")
            else:
                compare(f"GAMS {solver}", references, values)
    if OCTAVE:
        r = subprocess.run([OCTAVE, "--no-gui", "--quiet", "matlab/check.m"], cwd=HERE, capture_output=True, text=True, timeout=100)
        compare("GNU Octave", OTHER, [float(x) for x in r.stdout.split()[-len(OTHER):]] if r.returncode == 0 else None)
    else:
        skip("GNU Octave", "not installed")
    saved = HERE / "results" / "matlab.json"
    if saved.exists():
        compare("MATLAB", OTHER, json.loads(saved.read_text(encoding="utf-8"))["values"])
    else:
        skip("MATLAB", "not run yet")
    for c in (3, 4):
        add("Python, simulation", f"minutes in the queue, {c} dispensers, 400,000 trucks", m.simulate(RES["rush"], c), RES["dispensers"][str(c)]["minutes"], 0.05)
    if "--dry" not in sys.argv:
        (HERE / "results" / "checks.json").write_text(json.dumps(rows, indent=1) + "\n", encoding="utf-8")
    for r in rows:
        print(f'{r["result"]:5}{r["program"]:23}{r["what"]:62}{r.get("value", "")} {r.get("python", "")}')
    n = {k: sum(r["result"] == k for r in rows) for k in ("PASS", "FAIL", "SKIP")}
    print(n)
    return n["FAIL"]


if __name__ == "__main__":
    sys.exit(bool(main()))
