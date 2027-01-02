"""Calculates C31 to C35 a second time with GAMS, GNU Octave, MATLAB and CoolProp. Writes data/checks.json.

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
OCTAVE = shutil.which("octave")


def gams(solver):
    """Six numbers, or SKIP if this solver is not part of the installation."""
    with tempfile.TemporaryDirectory() as d:
        rows = "\n".join(f"  t{k + 1:03d} {float(v)!r}" for k, v in enumerate(m.PRICE[:336]))
        (Path(d) / "data.gms").write_text(f"Set t /t001*t336/;\nScalar meanPrice /{float(m.PRICE.mean())!r}/;\nParameter price(t) /\n{rows}\n/;\n")
        out = Path(d) / "out.txt"
        r = subprocess.run([GAMS, str(HERE / "models" / "c31-c35.gms"), "lo=3", f"lp={solver}", f"idir={d}", f"--out={out}"], cwd=d, capture_output=True, text=True, timeout=90)
        if "Unknown solver name" in r.stdout + r.stderr:
            return ["SKIP"] * 6
        return [float(x) for x in out.read_text().split()] if out.exists() and not r.returncode else [None] * 6


def main():
    res, rows = json.loads((HERE / "data" / "results.json").read_text()), []

    def add(study, program, what, value, reference, tol):
        ok = "SKIP" if value == "SKIP" else "PASS" if value is not None and abs(value - reference) <= tol * abs(reference) else "FAIL"
        rows.append(dict(study=study, program=program, what=what, value=value, python=reference, tolerance=tol, result=ok))

    def skip(program, why):
        rows.append(dict(study="all", program=program, what=why, result="SKIP"))

    c31, c32, c33, c34, c35 = (res[k] for k in ("C31", "C32", "C33", "C34", "C35"))
    if GAMS:
        two = float(np.maximum(c34["worth"] - m.PRICE[:336], 0).sum() * c34["size"])
        ref = [("C31", "EUR for 150 hours of power in two weeks", c31["two_weeks"]), ("C32", "EUR per t of methanol, lowest energy cost", c32["cost"]["both"]), ("C33", "t of tank, every second ship 7 days late", c33["tank"]["7"]),
               ("C34", "EUR earned in two weeks at the border", two), ("C35", "kg of store for one day", c35["buffer"]), ("C35", "minutes in the queue, four dispensers", c35["wait"]["4"])]
        with ThreadPoolExecutor(2) as ex:
            for solver, values in zip(("cplex", "highs"), ex.map(gams, ("cplex", "highs"))):
                for (s, what, reference), x in zip(ref, values, strict=True):
                    add(s, f"GAMS {solver.upper()}", what, x, reference, 1e-6)
    else:
        skip("GAMS", "not installed")
    ref = [("C31", "EUR/kg saved by 500 hours of free power", c31["gain"]["500"]), ("C31", "hours of free power that pay for the network", c31["enough"]), ("C32", "share of the steam from the reactor", c32["share"]),
           ("C32", "EUR per t of methanol with the heat of the reactor", c32["cost"]["both"]), ("C33", "t of tank for 200 ships, up to 7 days late", c33["tank"]["7"]), ("C34", "hours with power cheap enough", c34["hours"]),
           ("C34", "EUR earned per kW in 2025", c34["earned"]), ("C34", "million EUR of wrong bills", c34["wrong"]), ("C34", "EUR/kg at which the plant pays for itself", c34["need_price"]),
           ("C35", "minutes in the queue, three dispensers", c35["wait"]["3"]), ("C35", "minutes in the queue, four dispensers", c35["wait"]["4"]), ("C35", "minutes in the queue, two small stations", c35["two"]), ("C35", "kg of store for one day", c35["buffer"])]

    def compare(name, values):
        for (s, what, reference), x in zip(ref, values, strict=True):
            add(s, name, what, x, reference, 1e-6)

    if OCTAVE:
        r = subprocess.run([OCTAVE, "--no-gui", "--quiet", "models/checks.m"], cwd=HERE, capture_output=True, text=True)
        compare("GNU Octave", [float(x) for x in r.stdout.split()[-len(ref):]] if r.returncode == 0 else [None] * len(ref))
    else:
        skip("GNU Octave", "not installed")
    saved = HERE / "data" / "matlab.json"
    if saved.exists():
        compare("MATLAB", json.loads(saved.read_text())["values"])
    else:
        skip("MATLAB", "not run yet, start scripts/matlab_checks.m in MATLAB")
    try:
        from CoolProp.CoolProp import PropsSI
        add("C32", "CoolProp", "kJ per kg of steam of 150 C from water of 20 C", (PropsSI("H", "T", 423.15, "Q", 1, "Water") - PropsSI("H", "T", 293.15, "P", 5e5, "Water")) / 1000, m.STEAM, 1e-3)
    except ImportError:
        skip("CoolProp", "not installed")
    (HERE / "data" / "checks.json").write_text(json.dumps(rows, indent=1) + "\n")
    for r in rows:
        print(f'{r["result"]:5}{r["study"]:5}{r["program"]:12}{r["what"]:58}{r.get("value", "")} {r.get("python", "")}')
    n = {k: sum(r["result"] == k for r in rows) for k in ("PASS", "FAIL", "SKIP")}
    print(n)
    return n["FAIL"]


if __name__ == "__main__":
    sys.exit(bool(main()))
