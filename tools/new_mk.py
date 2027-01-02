"""Scratch: writes the shared files of the six new repositories."""
import json, shutil, textwrap
from pathlib import Path
N=Path('/home/user/new'); WEB='https://errajat060.github.io/energy-modelling-projects/'; GH='https://github.com/errajat060/'
TAIL='''fprintf('%.10g ', v); fprintf('\\n');
if ~exist('OCTAVE_VERSION', 'builtin')   % MATLAB saves the numbers, and check.py compares them
  id = fopen(fullfile(fileparts(fileparts(mfilename('fullpath'))), 'results', 'matlab.json'), 'w');
  fprintf(id, '{"version": "%s", "values": [%s]}\\n', version, strjoin(arrayfun(@(x) sprintf('%.10g', x), v, 'UniformOutput', false), ', ')); fclose(id);
end
'''
CHECK='''"""Calculates the main numbers a second time with other programs and compares them. Writes results/checks.json.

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


@DATA@


def gams(solver, *extra):
    """Numbers from gams/model.gms, or SKIP if this solver is not part of the installation."""
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "data.gms").write_text(gams_data(), encoding="utf-8")
        out = Path(d) / "out.txt"
        r = subprocess.run([GAMS, str(HERE / "gams" / "model.gms"), "lo=3", f"@KIND@={solver}", f"idir={d}", f"--out={out}", *extra], cwd=d, capture_output=True, text=True, timeout=100)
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

    for solver in @SOLVERS@:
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
@MORE@    if "--dry" not in sys.argv:
        (HERE / "results" / "checks.json").write_text(json.dumps(rows, indent=1) + "\\n", encoding="utf-8")
    for r in rows:
        print(f'{r["result"]:5}{r["program"]:13}{r["what"]:62}{r.get("value", "")} {r.get("python", "")}')
    n = {k: sum(r["result"] == k for r in rows) for k in ("PASS", "FAIL", "SKIP")}
    print(n)
    return n["FAIL"]


if __name__ == "__main__":
    sys.exit(bool(main()))
'''
SERIES='''def series(name, values):
    return f"Parameter {name}(t) /\\n" + "\\n".join(f"  t{k + 1:03d} {float(x)!r}" for k, x in enumerate(values)) + "\\n/;\\n"


def gams_data():
    return @X@'''
def s(x): return SERIES.replace('@X@',x)
REPO={}
REPO['electrolyzer-blocks-wind-following']=dict(kind='mip',solvers=('CPLEX','HIGHS'),data=s('series("wind", m.WIND[m.TWO_WEEKS])')+'''


GAMS_JOBS = [((), [(f"MWh used in two weeks, {n} block(s)", RES["two_weeks"][n], 1e-6) for n in ("1", "8")])]
OTHER = [(f"t per year, {n} block(s)", RES["blocks"][n]["t"], 1e-8) for n in ("1", "2", "4", "8")] + [(f"hours without hydrogen, {n} block(s)", RES["blocks"][n]["stopped"], 1e-9) for n in ("1", "2", "4", "8")]''',more='')
REPO['electrolyzer-grid-reserve-cost']=dict(kind='lp',solvers=('CPLEX','HIGHS'),data=s('series("price", m.PRICE[m.TWO_WEEKS])')+'''


GAMS_JOBS = [((), [("EUR lost by 1 MW of reserve in two weeks", RES["two_weeks"], 1e-6)])]
OTHER = [(f"{text}, hydrogen at {h} EUR/kg", RES["hydrogen"][h][k], 1e-8) for h in ("4.0", "5.0", "6.0")
         for k, text in (("less", "EUR per MW and hour, always less"), ("more", "EUR per MW and hour, always more"), ("best", "EUR per MW and hour, free choice"), ("free", "share of blocks without a loss"))]''',more='')
REPO['green-hydrogen-hourly-matching']=dict(kind='lp',solvers=('CPLEX','HIGHS'),data=s('series("price", m.PRICE[m.TWO_WEEKS]) + series("wind", m.WIND[m.TWO_WEEKS])')+'''


GAMS_JOBS = [((), [(f"EUR for power in two weeks, matched by the {k}", RES["two_weeks"][k], 1e-6) for k in ("month", "hour")])]
OTHER = [(f"MW of wind for {t:,} t, matched by the {k}", RES["tonnes"][str(t)][k], 1e-7) for t in (7000, 11000) for k in ("month", "hour")] + [("t per year by the hour with the contract for the month", RES["same"], 1e-7)]''',more='')
REPO['hydrogen-cavern-storage-value']=dict(kind='lp',solvers=('CPLEX','HIGHS'),data=s('series("price", m.PRICE[m.TWO_WEEKS])')+'''


GAMS_JOBS = [((), [("EUR for power in two weeks with a store for 500 t", RES["two_weeks"], 1e-7)])]
OTHER = [("EUR for power in two weeks with a store for 500 t", RES["two_weeks"], 1e-7), ("EUR/kg for power without a store", RES["no_store_eur_kg"], 1e-8),
         ("EUR per year for 250 MW more", RES["plant_eur"], 1e-8), ("EUR per kg and year for a cavern", RES["salt_eur_kg"], 1e-8)]''',more='')
REPO['town-heat-from-cheap-power']=dict(kind='lp',solvers=('CPLEX','HIGHS'),data=s('series("price", m.PRICE[m.TWO_WEEKS]) + series("heat", m.town()[m.TWO_WEEKS])')+'''


GAMS_JOBS = [((), [("EUR for heat in two weeks, store for 600 MWh", RES["two_weeks"], 1e-7)])]
OTHER = [("MWh of heat in 2025", RES["heat_mwh"], 1e-8), ("EUR for heat in 2025 without a store", RES["store"]["0"]["eur"], 1e-7), ("the same with 30 EUR/MWh of fees", RES["fee_30"]["0"]["eur"], 1e-7),
         ("EUR for heat in two weeks, store for 600 MWh", RES["two_weeks"], 1e-7)]''',more='')
REPO['hydrogen-pipeline-repurposing']=dict(kind='nlp',solvers=('CONOPT','IPOPT'),data='''def gams_data():
    return ""   # this model needs no series


NAMES = {"new": "new", "used": "repurposed", "rough": "rough"}
GAMS_JOBS = [((f"--pipe={k}",), [(f"kg/s of hydrogen, {v} pipe", RES["hydrogen"][v]["kg_s"], 1e-4)]) for k, v in NAMES.items()]
OTHER = [(f"kg/s of hydrogen, {v} pipe", RES["hydrogen"][v]["kg_s"], 1e-6) for v in NAMES.values()]''',more='''    try:
        import numpy as np
        from CoolProp.CoolProp import PropsSI
        for gas in m.GASES:
            real = np.vectorize(lambda p, g=gas: PropsSI("D", "T", m.T, "P", p, g))
            add("CoolProp", f"kg/s of {gas}, repurposed pipe, with the density of CoolProp", m.capacity(gas, rho=real)["kg_s"], RES[gas]["repurposed"]["kg_s"], 0.01)
            add("CoolProp", f"viscosity of {gas} at 70 bar in Pa s", PropsSI("V", "T", m.T, "P", 70e5, gas), m.GASES[gas]["mu"], 0.06)
    except ImportError:
        skip("CoolProp", "not installed")
''')
if __name__=='__main__':
    for r,d in REPO.items():
        p=N/r
        (p/'check.py').write_text(CHECK.replace('@DATA@',d['data']).replace('@KIND@',d['kind']).replace('@SOLVERS@',repr(d['solvers']).replace("'",'"')).replace('@MORE@',d['more']))
        f=p/'matlab/check.m'; t=f.read_text()
        if TAIL not in t: f.write_text(t+TAIL)
    f=N/'hydrogen-cavern-storage-value/model.py'; f.write_text(f.read_text().replace('(about one minute)','(less than a minute)'))
