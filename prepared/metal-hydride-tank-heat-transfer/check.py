"""Calculates the main numbers a second time with other programs and compares them. Writes results/checks.json.

Every line is a real comparison of two numbers. A missing program is reported as SKIP, never as PASS.
MATLAB: open matlab/check.m in MATLAB and press Run. It saves results/matlab.json, and this file compares it.
Run: python check.py
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import model as m

HERE = Path(__file__).resolve().parent
OCTAVE = shutil.which("octave")
RES = json.loads((HERE / "results" / "results.json").read_text(encoding="utf-8"))


NAMES = (("plain bed, water", 10), ("with graphite, water", 20), ("plain bed, air", 10))
OTHER = [(f"s to {do}, {mm} mm, {name}", RES["tank"][name][str(mm)][do]["seconds"], 0.01) for name, mm in NAMES for do in ("fill", "empty")]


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
    for do in ("fill", "empty"):
        new, _, y = m.bed(do == "fill", 10, n=80)
        add("Python, finer grid", f"s to {do}, 10 mm, plain bed, water, 80 cells", new["seconds"], RES["tank"]["plain bed, water"]["10"][do]["seconds"], 0.01)
        warmer, more = y[:80].mean() - m.ROOM, y[80:160].mean() - (do == "empty")
        add("Python, energy balance", f"J/m2 through the wall to {do} 10 mm", float(m.RHO * 0.01 * (m.CP * warmer - m.W * m.DH / m.M * more)), new["heat_j_m2"], 1e-4)
    if "--dry" not in sys.argv:
        (HERE / "results" / "checks.json").write_text(json.dumps(rows, indent=1) + "\n", encoding="utf-8")
    for r in rows:
        print(f'{r["result"]:5}{r["program"]:23}{r["what"]:62}{r.get("value", "")} {r.get("python", "")}')
    n = {k: sum(r["result"] == k for r in rows) for k in ("PASS", "FAIL", "SKIP")}
    print(n)
    return n["FAIL"]


if __name__ == "__main__":
    sys.exit(bool(main()))
