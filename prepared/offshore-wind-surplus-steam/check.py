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
    return series("price", m.PRICE[m.TWO_WEEKS]) + series("extra", m.surplus(200, 0.0, m.TWO_WEEKS)[2]) + f"Scalar steam / {m.STEAM!r} /;\n"


GAMS_JOBS = [((), [("EUR from the surplus of two weeks, boiler with 76 MW", RES["two_weeks"], 1e-7)])]
OTHER = [(f"share of the need covered by {c} MW", RES["contract"][c]["cover"], 1e-8) for c in ("100", "150", "200", "300")] + [("EUR per MWh of surplus at the market, 200 MW", RES["contract"]["200"]["market_eur_mwh"], 1e-8),
         ("MW of the best boiler, 200 MW", RES["contract"]["200"]["boiler_mw"], 1e-9), ("EUR per MWh of surplus with this boiler", RES["contract"]["200"]["with_steam_eur_mwh"], 1e-8), ("t of CO2 saved per year", RES["contract"]["200"]["co2_t"], 1e-8)]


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
