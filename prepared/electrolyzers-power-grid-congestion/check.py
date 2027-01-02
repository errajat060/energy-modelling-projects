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


def series(name, values):
    return f"Parameter {name}(t) /\n" + "\n".join(f"  t{k + 1:03d} {float(x)!r}" for k, x in enumerate(values)) + "\n/;\n"


def gams_data():
    _, made, need = m.stuck(2.0)
    i = RES["two_weeks"]["first_hour"]
    return series("made", made[i:i + 336]) + series("need", need[i:i + 336])


GAMS_JOBS = [((f"--south={k}",), [(f"MWh lost in two weeks, electrolyzers in the {name}", RES["two_weeks"][name], 1e-7)]) for k, name in ((1, "south"), (0, "north"))]
OTHER = [(f"full hours per year with {g} times the plants", RES["growth"][g]["full_hours"], 1e-7) for g in ("2.0", "3.0", "4.0")] + [("TWh stuck per year with 2 times the plants", RES["growth"]["2.0"]["stuck_twh"], 1e-7),
         ("the same with the planned link", RES["with_link_twh"]["2.0"], 1e-7), ("growth of the plants for 2,000 full hours", RES["growth_for_2000"], 1e-7)]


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
    if "--dry" not in sys.argv:
        (HERE / "results" / "checks.json").write_text(json.dumps(rows, indent=1) + "\n", encoding="utf-8")
    for r in rows:
        print(f'{r["result"]:5}{r["program"]:13}{r["what"]:62}{r.get("value", "")} {r.get("python", "")}')
    n = {k: sum(r["result"] == k for r in rows) for k in ("PASS", "FAIL", "SKIP")}
    print(n)
    return n["FAIL"]


if __name__ == "__main__":
    sys.exit(bool(main()))
