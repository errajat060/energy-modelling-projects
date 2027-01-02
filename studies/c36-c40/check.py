"""Calculates C36 to C40 a second time with GAMS, GNU Octave, MATLAB and CoolProp. Writes data/checks.json.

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
    """Seven numbers, or SKIP if this solver is not part of the installation."""
    with tempfile.TemporaryDirectory() as d:
        def rows(name, v):
            return f"Parameter {name}(t) /\n" + "\n".join(f"  t{k + 1:03d} {float(x)!r}" for k, x in enumerate(v[:336])) + "\n/;\n"
        c = json.loads((HERE / "data" / "results.json").read_text())["C39"]
        (Path(d) / "data.gms").write_text(f"Scalars meanPrice /{float(m.PRICE.mean())!r}/, gasKwh /{c['gas_kwh']!r}/, liquidPlant /{c['plant']['10000']!r}/;\n" + rows("price", m.PRICE) + rows("west", m.WEST) + rows("sea", m.OFFSHORE))
        out = Path(d) / "out.txt"
        r = subprocess.run([GAMS, str(HERE / "models" / "c36-c40.gms"), "lo=3", f"lp={solver}", f"mip={solver}", f"idir={d}", f"--out={out}"], cwd=d, capture_output=True, text=True, timeout=90)
        if "Unknown solver name" in r.stdout + r.stderr:
            return ["SKIP"] * 7
        return [float(x) for x in out.read_text().split()] if out.exists() and not r.returncode else [None] * 7


def main():
    res, rows = json.loads((HERE / "data" / "results.json").read_text()), []

    def add(study, program, what, value, reference, tol):
        ok = "SKIP" if value == "SKIP" else "PASS" if value is not None and abs(value - reference) <= tol * abs(reference) else "FAIL"
        rows.append(dict(study=study, program=program, what=what, value=value, python=reference, tolerance=tol, result=ok))

    def skip(program, why):
        rows.append(dict(study="all", program=program, what=why, result="SKIP"))

    c36, c37, c38, c39, c40 = (res[k] for k in ("C36", "C37", "C38", "C39", "C40"))
    if GAMS:
        ref = [("C36", "MWh used in two weeks, one block", c36["two_weeks"]["1"]), ("C36", "MWh used in two weeks, eight blocks", c36["two_weeks"]["8"]), ("C37", "EUR lost by 1 MW of reserve in two weeks", c37["two_weeks"]),
               ("C38", "EUR for power in two weeks, matched over the time", c38["two_weeks"]["month"]), ("C38", "EUR for power in two weeks, matched by the hour", c38["two_weeks"]["hour"]),
               ("C39", "km at which liquid hydrogen costs the same", c39["km"]["new"]), ("C40", "EUR for power in two weeks with 30 MW", c40["two_weeks"])]
        with ThreadPoolExecutor(2) as ex:
            for solver, values in zip(("cplex", "highs"), ex.map(gams, ("cplex", "highs"))):
                for (s, what, reference), x in zip(ref, values, strict=True):
                    add(s, f"GAMS {solver.upper()}", what, x, reference, 1e-6)
    else:
        skip("GAMS", "not installed")
    a = c37["5.0"]
    ref = [("C36", "t per year, one block", c36["blocks"]["1"]["t"]), ("C36", "t per year, eight blocks", c36["blocks"]["8"]["t"]), ("C36", "hours without hydrogen, one block", c36["blocks"]["1"]["stopped"]),
           ("C36", "hours without hydrogen, eight blocks", c36["blocks"]["8"]["stopped"]), ("C37", "EUR per MW and hour to use less", a["less"]), ("C37", "EUR per MW and hour to use more", a["more"]),
           ("C37", "EUR per MW and hour, free choice", a["best"]), ("C37", "share of blocks without a loss", a["free"]), ("C38", "MW of wind, matched by the month", c38["month"]), ("C38", "MW of wind, matched by the hour", c38["hour"]),
           ("C39", "kWh per kg to compress to 500 bar", c39["gas_kwh"]), ("C39", "km at which liquid hydrogen costs the same", c39["km"]["new"]), ("C40", "EUR/kg saved in cheaper hours", c40["cheaper"]),
           ("C40", "EUR/kg for 10 MW more", c40["extra"]), ("C40", "EUR/kg for the oxygen", c40["oxygen_eur"])]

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
        h, p, ratio = 0.0, 30e5, (500 / 30) ** (1 / 3)
        for _ in range(3):
            s, start = (PropsSI(x, "T", 303.15, "P", p, "Hydrogen") for x in "SH")
            h, p = h + PropsSI("H", "S", s, "P", p * ratio, "Hydrogen") - start, p * ratio
        add("C39", "CoolProp", "kWh per kg to compress to 500 bar", h / 3.6e6 / 0.75 / 0.95, c39["gas_kwh"], 1e-2)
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
