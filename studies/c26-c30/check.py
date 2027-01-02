"""Calculates C26 to C30 a second time with GAMS and MATLAB. Writes data/checks.json.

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

import models as m

HERE = Path(__file__).parent
MAC = Path("/Library/Frameworks/GAMS.framework/Versions/Current/Resources/gams")
GAMS = shutil.which("gams") or (str(MAC) if MAC.exists() else None)


def data():
    """Two weeks of input for each hourly GAMS model, so that it fits into the free licence."""
    i = m.hardest()
    columns = {"supply26": m.made(1.0)[i : i + 336], "price27": m.PRICE[m.FEBRUARY], "need27": m.town()[m.FEBRUARY], "supply29": m.park(2.0)[m.SUMMER]}
    text = ["Set t /t001*t336/;", f"Scalar meanPrice /{float(m.PRICE.mean())!r}/;"]
    for name, values in columns.items():
        text += [f"Parameter {name}(t) /", *(f"  t{k + 1:03d} {float(v)!r}" for k, v in enumerate(values)), "/;"]
    return "\n".join(text) + "\n"


def gams(solver, text):
    """Seven numbers, or SKIP if this solver is not part of the installation."""
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "data.gms").write_text(text)
        out = Path(d) / "out.txt"
        r = subprocess.run([GAMS, str(HERE / "models" / "c26-c30.gms"), "lo=3", f"lp={solver}", f"idir={d}", f"--out={out}"], cwd=d, capture_output=True, text=True, timeout=90)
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

    c26, c27, c28, c29, c30 = (res[k] for k in ("C26", "C27", "C28", "C29", "C30"))
    if GAMS:
        ref = [("C26", "MW of backup in the hardest two weeks", c26["two_weeks"]), ("C27", "EUR for heat in two weeks, store for 600 MWh", c27["two_weeks"]),
               ("C28", "lowest cost with a pipeline in 2034", c28["own_million"] / m.TONNES * 1000), ("C28", "share of the own plant in the best plan", 1.0),
               ("C29", "MWh sent in two weeks", c29["two_weeks_sent"]), ("C30", "payment per year, 1 % above inflation", c30["pay"]["0.01"]), ("C30", "payment per year, 3 % above inflation", c30["pay"]["0.03"])]
        text = data()
        with ThreadPoolExecutor(2) as ex:
            for solver, values in zip(("cplex", "highs"), ex.map(lambda s: gams(s, text), ("cplex", "highs"))):
                for (s, what, reference), x in zip(ref, values, strict=True):
                    add(s, f"GAMS {solver.upper()}", what, x, reference, 1e-6)
    else:
        skip("GAMS", "not installed")
    big, low, gone = c29["sizes"]["2.0"], c30["hoped_2_got_0"], c30["taken_100"]
    ref = [("C26", "MWh from the backup plant", c26["times"]["1.0"]["mwh"]), ("C26", "MWh from the backup plant, twice the wind and sun", c26["times"]["2.0"]["mwh"]),
           ("C27", "EUR for heat in 2025 without a store", c27["stores"]["0"]["eur"]), ("C27", "the same with 30 EUR/MWh of fees", c27["fee_30"]["0"]["eur"]),
           ("C28", "years of waiting, hydrogen by road at 9 EUR/kg", c28["break_even"]["9.0"]), ("C28", "years of waiting, hydrogen by road at 7 EUR/kg", c28["break_even"]["7.0"]),
           ("C29", "share left over without a battery", big["no_battery"]), ("C29", "share left over with a battery", big["battery"]), ("C29", "full hours of the electrolyzers", big["ely_hours"]),
           ("C30", "year in which the fund is empty, no return", low["year"]), ("C30", "million EUR of open work, no return", low["open"]),
           ("C30", "year in which the fund is empty, 100 million taken", gone["year"]), ("C30", "million EUR of open work, 100 million taken", gone["open"])]
    saved = HERE / "data" / "matlab.json"
    if saved.exists():
        for (s, what, reference), x in zip(ref, json.loads(saved.read_text())["values"], strict=True):
            add(s, "MATLAB", what, x, reference, 1e-6)
    else:
        skip("MATLAB", "not run yet, start scripts/matlab_checks.m in MATLAB")
    (HERE / "data" / "checks.json").write_text(json.dumps(rows, indent=1) + "\n")
    for r in rows:
        print(f'{r["result"]:5}{r["study"]:5}{r["program"]:12}{r["what"]:58}{r.get("value", "")} {r.get("python", "")}')
    n = {k: sum(r["result"] == k for r in rows) for k in ("PASS", "FAIL", "SKIP")}
    print(n)
    return n["FAIL"]


if __name__ == "__main__":
    sys.exit(bool(main()))
