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
    return f"Scalar meanPrice / {float(m.PRICE.mean())!r} /;\n"


GAMS_JOBS = [((f"--truck={m.LOAD[k]:.0f}", f"--day={d}"), [(f"km, {m.LOAD[k]:,.0f} kg per truck, {int(d):,} kg made per day", RES["km"][d][k], 1e-6)]) for d in RES["km"] for k in ("new", "old")]
OTHER = [("kWh of power to compress 1 kg", RES["compression_kwh"], 1e-8)] + [(f"km, {m.LOAD[k]:,.0f} kg per truck, {int(d):,} kg made per day", RES["km"][d][k], 1e-8) for d in RES["km"] for k in ("new", "old")]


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
    try:
        from CoolProp.CoolProp import PropsSI
        real, p = 0.0, [30e5 * (500 / 30) ** (i / 3) for i in range(4)]
        for low, high in zip(p, p[1:]):
            start, s = (PropsSI(x, "P", low, "T", 303.15, "Hydrogen") for x in "HS")
            real += (PropsSI("H", "P", high, "S", s, "Hydrogen") - start) / 0.75 / 0.95 / 3.6e6
        add("CoolProp", "kWh of power to compress 1 kg, from the enthalpy", real, m.squeeze(), 0.03)
    except ImportError:
        skip("CoolProp", "not installed")
    if "--dry" not in sys.argv:
        (HERE / "results" / "checks.json").write_text(json.dumps(rows, indent=1) + "\n", encoding="utf-8")
    for r in rows:
        print(f'{r["result"]:5}{r["program"]:13}{r["what"]:62}{r.get("value", "")} {r.get("python", "")}')
    n = {k: sum(r["result"] == k for r in rows) for k in ("PASS", "FAIL", "SKIP")}
    print(n)
    return n["FAIL"]


if __name__ == "__main__":
    sys.exit(bool(main()))
