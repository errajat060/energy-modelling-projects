"""Calculates C06 to C10 a second time with GAMS, Octave, MATLAB, CoolProp and by hand. Writes data/checks.json.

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
WEEKS = slice(0, 336)                           # hours that fit into the free GAMS licence


def gdx(cap):
    """Writes prices and the test hours of two weeks for GAMS."""
    rows = lambda v: "\n".join(f"t{i + 1:03d} {float(x)!r}" for i, x in enumerate(v))
    text = f"Set t /t001*t336/; Parameter p(t) /\n{rows(m.PRICE[WEEKS])}\n/, use(t) /\n{rows(m.tests(336))}\n/; Scalar cap /{cap}/;\n"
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

    cap, two = res["C08"]["cap"], m.PRICE[WEEKS]
    if GAMS:
        gdx(cap)
        jobs = [("C06", "c06", "mip", s, "EUR gained in two weeks", m.chp(two)["gain"], 1e-6, ()) for s in ("cplex", "highs")]
        jobs += [("C07", "c07", "lp", s, f"EUR/kg of the cheapest mix, {q} kg CO2 per kg", res["C07"]["mix"][f"{q}|0.05"]["eur_kg"], 1e-7, (f"--lim={q}",)) for q, s in (("7", "cplex"), ("5", "highs"))]
        jobs += [("C07", "c07_allocation", "lp", "highs", "cost of the small allocation test", 6000.0, 1e-9, ())]
        jobs += [("C08", "c08", "mip", s, "EUR for power and starts in two weeks", m.loop(cap, 25.0, two)["total"], 1e-6, ()) for s in ("cplex", "highs")]
        jobs += [("C09", "c09", "lp", s, f"million EUR per year, CO2 limit {q} %", res["C09"]["caps"][q]["meur"], 1e-7, (f"--pct={q}",)) for q, s in (("90", "cplex"), ("60", "highs"))]
        with ThreadPoolExecutor(3) as ex:
            done = [ex.submit(gams, j[1], j[2], j[3], *j[7]) for j in jobs]
            for j, f in zip(jobs, done):
                add(j[0], f"GAMS {j[3].upper()}", j[4], f.result(), j[5], j[6])
    else:
        skip("GAMS", "not installed")
    ref = [("C06", "EUR gained per year", res["C06"]["base"]["gain"], 1e-8), ("C07", "power price at which electrolysis equals pyrolysis", res["C07"]["equal_power"]["35"], 1e-8), ("C07", "hours of 2025 below this price", res["C07"]["hours_2025"], 1e-9),
           ("C08", "EUR for power and starts per year", res["C08"]["tank"][str(cap)]["total"], 1e-8), ("C09", "MW of electrolyzers", res["C09"]["mw"], 1e-7), ("C09", "EUR per t of CO2, second step", res["C09"]["caps"]["60"]["co2_price"], 1e-7), ("C10", "EUR/kg with one year of delay", res["C10"]["delay"]["1"], 1e-7)]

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
    # C10: the mean of the random runs against the exact mean. Overrun and delay do not depend on each other.
    lo, mid, hi = m.LATE; x = np.linspace(lo, hi, 400001); w = np.where(x <= mid, 2 * (x - lo) / ((hi - lo) * (mid - lo)), 2 * (hi - x) / ((hi - lo) * (hi - mid)))
    f = 1.06 ** x * w; wait = ((f[1:] + f[:-1]) / 2 * np.diff(x)).sum(); up = m.OM_SHARE()
    add("C10", "Python, exact mean", "EUR/kg, mean of 200,000 random runs", res["C10"]["monte_carlo"]["mean"], m.tariff() * (1 + m.OVER[0]) * ((1 - up) * wait + up), .003)
    a = res["C07"]["allocation"]
    add("C07", "Python, by hand", "cost of the small allocation test, 20 PEM and 80 pyrolysis", 20 * 80 + 80 * 55, a["cost"], 1e-9)
    try:
        from CoolProp.CoolProp import PropsSI
        D = lambda p: PropsSI("D", "P", p, "T", m.TEMP, "Hydrogen")
        add("C08", "CoolProp", "kg of hydrogen in the tank between 10 and 50 bar", m.VOLUME * (D(m.P_HIGH) - D(m.P_LOW)), res["C08"]["tank_kg"], .005)
    except ImportError:
        skip("CoolProp", "not installed")
    (HERE / "data" / "checks.json").write_text(json.dumps(rows, indent=1) + "\n")
    for r in rows:
        print(f'{r["result"]:5}{r["study"]:5}{r["program"]:20}{r["what"]:60}{r.get("value", "")} {r.get("python", "")}')
    n = {k: sum(r["result"] == k for r in rows) for k in ("PASS", "FAIL", "SKIP")}
    print(n)
    return n["FAIL"]


if __name__ == "__main__":
    sys.exit(bool(main()))
