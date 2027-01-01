"""Calculates TC-01 to TC-04 a second time with GAMS, Octave or MATLAB, CoolProp and a finer grid. Writes data/checks.json.

Every line is a real comparison of two numbers. A missing program is reported as SKIP, never as PASS.
COMSOL is listed as SKIP until a solved model is compared here.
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
OCTAVE, GAMS = shutil.which("matlab") or shutil.which("octave"), shutil.which("gams")


def gams(y, p, solver):
    with tempfile.TemporaryDirectory() as d:
        r = subprocess.run([GAMS, str(HERE/"models"/"tc01.gms"), "lo=3", f"nlp={solver}", f"--y={y}", f"--p={p}"], cwd=d, capture_output=True, text=True, timeout=60)
        if "Unknown solver name" in r.stdout + r.stderr:
            return "SKIP"
        f = Path(d)/"out.txt"
        v = [float(x) for x in f.read_text().split()] if f.exists() else [0]
        return v[1] if v[0] in (1, 2) else None


def main():
    res, rows = json.loads((HERE/"data"/"results.json").read_text()), []

    def add(study, program, what, value, reference, tol):
        ok = "SKIP" if value == "SKIP" else "PASS" if value is not None and abs(value - reference) <= tol*abs(reference) else "FAIL"
        rows.append(dict(study=study, program=program, what=what, value=value, python=reference, tolerance=tol, result=ok))

    def skip(program, why):
        rows.append(dict(study="all", program=program, what=why, result="SKIP"))

    mix, tank = res["TC-01"]["mix"], res["TC-03"]["tank"]
    if GAMS:
        with ThreadPoolExecutor(3) as ex:
            jobs = [(k, s, ex.submit(gams, *k.split("|"), s)) for k in ("0.5|20", "0.75|20", "0.8|20") for s in ("conopt", "ipopt")]
            for k, s, f in jobs:
                add("TC-01", f"GAMS {s.upper()}", f"recovery, hydrogen share and bar {k}", f.result(), mix[k]["recovery"], 1e-4)
    else:
        skip("GAMS", "not installed")
    if OCTAVE:
        name = "MATLAB" if "matlab" in OCTAVE else "GNU Octave"
        r = subprocess.run([OCTAVE, "-batch", "run('models/checks.m')"] if name == "MATLAB" else [OCTAVE, "--no-gui", "--quiet", "models/checks.m"], cwd=HERE, capture_output=True, text=True)
        v = [float(x) for x in r.stdout.split()[-7:]] if r.returncode == 0 else [None]*7
        ref = [("TC-03", "s to charge 10 mm with water", tank["plain|10"]["charge"], .01), ("TC-03", "s to release 10 mm with water", tank["plain|10"]["release"], .01),
               ("TC-03", "s to charge 20 mm with graphite", tank["graphite|20"]["charge"], .01), ("TC-03", "s to release 10 mm with air", tank["air|10"]["release"], .01),
               ("TC-01", "s to charge when the reaction is ten times slower", res["TC-01"]["slow"]["0.1"]["t"], .01), ("TC-01", "share of hydrogen that stays", mix["0.5|20"]["stay"], 1e-7),
               ("TC-04", "cooling per work, TiFe", res["TC-04"]["15|35"]["TiFe"]["cop"], 1e-6)]
        for (s, what, reference, tol), x in zip(ref, v):
            add(s, name, what, x, reference, tol)
    else:
        skip("MATLAB or Octave", "not installed")
    # finer grid and energy balance
    a = m.bed("charge", 10, 20, .01, n=80); add("TC-03", "Python, finer grid", "s to charge 10 mm", a["t"], tank["plain|10"]["charge"], .01)
    L, n = .01, 80
    stored = m.RHO*L*(m.W*m.DH/m.M*a["y"][n:2*n].mean() - m.CP*(a["y"][:n].mean() - 20))
    add("TC-03", "Python, energy balance", "J/m2 through the wall", -a["q"], stored, 1e-4)
    c = m.compress(16, 100)
    add("TC-02", "Python, energy balance", "heat in kWh per kg, wall against bed", c["heat"], c["balance"], 1e-3)
    try:
        from CoolProp.CoolProp import PropsSI
        add("TC-02", "CoolProp", "density of hydrogen at 16 bar and 100 C, ideal gas", PropsSI("D", "P", 16e5, "T", 373.15, "Hydrogen"), 16e5*m.M/(m.R*373.15), .02)
        add("TC-04", "CoolProp", "adiabatic work TiFe in J/mol, ideal gas", *work(PropsSI), .02)
    except ImportError:
        skip("CoolProp", "not installed")
    skip("COMSOL", "no licence on this computer, see models/comsol")
    (HERE/"data"/"checks.json").write_text(json.dumps(rows, indent=1) + "\n")
    for r in rows:
        print(f'{r["result"]:5}{r["study"]:7}{r["program"]:24}{r["what"]:55}{r.get("value", "")} {r.get("python", "")}')
    n = {k: sum(r["result"] == k for r in rows) for k in ("PASS", "FAIL", "SKIP")}
    print(n)
    return n["FAIL"]


def work(PropsSI):
    """Adiabatic compression of real hydrogen and of the ideal gas in the model, both without losses."""
    d, g, t = m.cooling("TiFe", 15, 35), 1.405, 283.15
    s = PropsSI("S", "P", d["p1"]*1e5, "T", t, "Hydrogen")
    real = (PropsSI("H", "P", d["p2"]*1e5, "S", s, "Hydrogen") - PropsSI("H", "P", d["p1"]*1e5, "T", t, "Hydrogen"))*m.M
    return real, g/(g - 1)*m.R*t*((d["p2"]/d["p1"])**((g - 1)/g) - 1)


if __name__ == "__main__":
    sys.exit(bool(main()))
