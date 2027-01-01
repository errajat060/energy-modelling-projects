"""Solves P31 to P35 again with GAMS (several solvers) and with Octave or MATLAB, and compares. Writes data/checks.json.

Every line is a real comparison of two numbers. A missing program is reported as SKIP, never as PASS.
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
OCTAVE = shutil.which("matlab") or shutil.which("octave")
GAMS = shutil.which("gams")


def gdx():
    """Writes the price blocks (P31) and two weeks of prices (P32, P34, P35) for GAMS."""
    b, h = m.blocks(), m.WEEKS
    text = "Set b /b001*b%03d/, h /h001*h%03d/;\nParameter pb(b) /\n%s\n/, ph(h) /\n%s\n/;\n" % (
        len(b), len(h), "\n".join(f"b{i + 1:03d} {v!r}" for i, v in enumerate(map(float, b))), "\n".join(f"h{i + 1:03d} {v!r}" for i, v in enumerate(map(float, h))))
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "w.gms").write_text(text); r = subprocess.run([GAMS, "w.gms", "lo=0", f"gdx={HERE / 'data' / 'gams.gdx'}"], cwd=d)
    assert r.returncode == 0


def gams(model, solver, kind, *extra):
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "data").mkdir(); shutil.copy(HERE / "data" / "gams.gdx", Path(d) / "data")
        r = subprocess.run([GAMS, str(HERE / "models" / f"{model}.gms"), "lo=3", f"{kind}={solver}", "optcr=0", *extra], cwd=d, capture_output=True, text=True, timeout=60)
        if "Unknown solver name" in r.stdout + r.stderr:
            return ["SKIP"]
        out = Path(d) / "out.txt"
        if r.returncode or not out.exists():
            return None
        v = [float(x) for x in out.read_text().split()]
        return v[1:] if v[0] in (1, 2) else None


def main():
    rows = []

    def add(study, program, what, value, reference, tol=1e-5):
        ok = "SKIP" if value == "SKIP" else "FAIL" if value is None else "PASS" if abs(value - reference) <= tol * abs(reference) else "FAIL"
        rows.append({"study": study, "program": program, "what": what, "value": value, "python": reference, "result": ok})

    w = m.WEEKS
    ref = {"p31": m.booking(4000, price=m.blocks(), width=10)["cost"], "p32": m.coupling(40, 80, price=w)["cost"],
           "p34": m.bidding(4, price=w)["objective"], "p35": m.buffer(24, price=w) * len(w) * 1000}
    flow = {n: m.capacity("hydrogen", k)["kg_s"] for n, k in zip(("new", "used", "rough"), m.ROUGH.values())}
    if GAMS:
        gdx()
        with ThreadPoolExecutor(4) as ex:
            jobs = [(s, v, ex.submit(gams, s, v, "lp"), ref[s], 1e-6) for s in ref for v in ("cplex", "highs", "cbc", "soplex", "conopt", "ipopt")]
            jobs += [("p33 " + p, v, ex.submit(gams, "p33", v, "nlp", f"--pipe={p}"), flow[p], 1e-4) for p in flow for v in ("conopt", "ipopt")]
            for s, v, f, r, tol in jobs:
                add(s.upper().replace("USED", "used").replace("NEW", "new").replace("ROUGH", "rough"), f"GAMS {v.upper()}", "flow in kg/s" if "p33" in s else "objective in EUR", (f.result() or [None])[0], r, tol)
    else:
        rows.append({"study": "all", "program": "GAMS", "what": "not installed", "result": "SKIP"})
    if OCTAVE:
        name = "MATLAB" if "matlab" in OCTAVE else "GNU Octave"
        r = subprocess.run([OCTAVE, "-batch", "run('models/checks.m')"] if name == "MATLAB" else [OCTAVE, "--no-gui", "--quiet", "models/checks.m"], cwd=HERE, capture_output=True, text=True)
        v = [float(x) for x in r.stdout.split()[-6:]] if r.returncode == 0 else [None] * 6
        for (s, what, reference, tol), x in zip([("P31", "yearly cost in EUR", m.booking(4000)["cost"], 1e-7), ("P31", "tariff limit", m.tariff_limit(4000), 1e-7),
                                                  *[(f"P33 {n}", "flow in kg/s", f, 1e-6) for n, f in flow.items()], ("P34", "yearly margin in EUR", m.bidding(4)["objective"], 1e-7)], v):
            add(s, name, what, x, reference, tol)
    else:
        rows.append({"study": "all", "program": "MATLAB or Octave", "what": "not installed", "result": "SKIP"})
    try:
        from CoolProp.CoolProp import PropsSI
        for g in m.GASES:
            add("P33", "CoolProp", f"density of {g} at 70 bar in kg/m3", float(m.rho(70e5, g)), PropsSI("D", "T", 283.15, "P", 70e5, g), .03)
            add("P33", "CoolProp", f"viscosity of {g} at 70 bar in Pa s", m.GASES[g]["mu"], PropsSI("V", "T", 283.15, "P", 70e5, g), .06)
    except ImportError:
        rows.append({"study": "P33", "program": "CoolProp", "what": "not installed", "result": "SKIP"})
    (HERE / "data" / "checks.json").write_text(json.dumps(rows, indent=1) + "\n")
    for r in rows:
        print(r["result"], r["study"], r["program"], r["what"], r.get("value"), r.get("python"))
    print({k: sum(r["result"] == k for r in rows) for k in ("PASS", "FAIL", "SKIP")})
    return any(r["result"] == "FAIL" for r in rows)


if __name__ == "__main__":
    sys.exit(main())
