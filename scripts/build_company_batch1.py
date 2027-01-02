"""Calculates the studies C01 to C05, compares them with other programs and writes the figure, the catalog and the README.

Run: python scripts/build_company_batch1.py
It needs NumPy, SciPy and Matplotlib. GAMS, MATLAB or Octave and CoolProp are used if they are installed; a missing program is SKIP, never PASS.
Ends with an error if one comparison fails.
"""
import importlib
import json
import subprocess
import sys
from pathlib import Path

import badges

ROOT = Path(__file__).parent.parent
REFS = {"C01": ("RWE, Lingen", "DE", "Python, HiGHS, GAMS"), "C02": ("Siemens Energy, 280 MW for Emden", "DE", "Python, Octave"), "C03": ("thyssenkrupp Steel, Duisburg", "DE", "Python, GAMS, Octave"),
        "C04": ("Snam, hydrogen network in Italy", "IT", "Python, GAMS, Octave, CoolProp"), "C05": ("Enel and De Nora, two separate examples", "IT", "Python, Octave")}


LICENCE = "MIT for code and text, CC BY 4.0 for the SMARD.de power prices"


def build(folder, module, refs, catalog, script, licence=LICENCE):
    STUDY = ROOT / "studies" / folder
    subprocess.run([sys.executable, "-B", "models.py"], cwd=STUDY, check=True, stdout=subprocess.DEVNULL)
    failed = subprocess.run([sys.executable, "-B", "check.py"], cwd=STUDY).returncode
    subprocess.run([sys.executable, "-B", "figure.py"], cwd=STUDY, check=True)
    write(folder, module, refs, catalog, script, licence)
    return failed


def write(folder, module, refs, catalog, script, licence=LICENCE):
    """Writes the catalog and the README from the saved results."""
    STUDY, REFS = ROOT / "studies" / folder, refs
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(ROOT / "site"))
    c = getattr(importlib.import_module(module), module)
    CHECKS, IDS, SOURCES, t = c.CHECKS, c.IDS, c.SOURCES, c.T["en"]
    say = lambda s: c.say(s, "en")
    rows = [{"id": i, "title": t[i][0], "company_ref": REFS[i][0], "country": REFS[i][1], "tool": REFS[i][2], "affiliation": "Independent academic model, no affiliation or endorsement",
             "status": t["ev"]["w"], "license": licence, "question": say(t[i][1]), "result": say(t[i][2]), "limits": say(t[i][4]),
             "checks": {k: sum(r["study"] == i and r["result"] == k for r in CHECKS) for k in ("PASS", "FAIL")}} for i in IDS]
    (ROOT / "data" / "companies").mkdir(parents=True, exist_ok=True)
    (ROOT / "data" / "companies" / catalog).write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    tally = "\n".join(f"| {p} | {n} | {ok} |" for p, n, ok in c.tally())
    bullet = lambda k: "\n".join(f"- **{i} {t[i][0]}.** {say(t[i][k])}" for i in IDS)
    octave = ", it also runs in GNU Octave" if "GNU Octave" in (STUDY / "models" / "checks.m").read_text(encoding="utf-8") else ""
    sources = "\n".join(f"- [{s}]({u})" for s, u in zip(t["s"], SOURCES))
    (STUDY / "README.md").write_text(f"""# {t["title"]}

{badges.row(STUDY)}

No affiliation or endorsement. Working paper, not peer reviewed. {t["intro"]} [Read it on the website](https://errajat060.github.io/energy-modelling-projects/{c.SLUG}/) in English, German, Italian or Punjabi.

![Results of the five studies](../../docs/figures/{c.figure})

## Results

{bullet(2)}

## What is assumed

{bullet(4)}

Every assumed value is marked with BOUND in [models.py](models.py).

## Run it

```bash
python scripts/{script}
```

Start it in the main folder of the repository. It needs Python with NumPy, SciPy and Matplotlib. GAMS, MATLAB or Octave and CoolProp are used if they are installed. A missing program is reported as SKIP, never as PASS.

| Program | Comparisons | Passed |
|---|---|---|
{tally}

{t["chkM"][(STUDY / "data" / "matlab.json").exists()]} The MATLAB file is [checks.m](models/checks.m){octave}. To run it in MATLAB, open [scripts/matlab_checks.m](../../scripts/matlab_checks.m) and press Run.

## Sources and licence

{sources}

{t["licT"]}
""", encoding="utf-8")


if __name__ == "__main__":
    sys.exit(build("c01-c05", "companies", REFS, "batch1_c01_c05.json", "build_company_batch1.py"))
