"""Badges for the README files of the studies. A program gets a badge only if data/checks.json has a passed comparison with it.

Run: python scripts/badges.py (writes the row of badges into studies/*/README.md)
"""
import json
import re
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
LOOK = {"Python": "3776AB?logo=python&logoColor=white", "NumPy": "013243?logo=numpy&logoColor=white", "SciPy": "8CAAE6?logo=scipy&logoColor=white", "Matplotlib": "11557C", "GAMS": "1f5fa8",
        "CPLEX solver": "052FAD", "HiGHS solver": "2e7d32", "CBC solver": "455A64", "SoPlex solver": "5D4037", "CONOPT solver": "6A1B9A", "IPOPT solver": "AD1457", "GNU Octave": "0790C0?logo=octave&logoColor=white",
        "MATLAB": "e16737", "CoolProp": "00695C"}
SOLVER = {"CPLEX": "CPLEX solver", "HIGHS": "HiGHS solver", "CBC": "CBC solver", "SOPLEX": "SoPlex solver", "CONOPT": "CONOPT solver", "IPOPT": "IPOPT solver"}


def badge(name, link):
    return f"[![{name}](https://img.shields.io/badge/{quote(name)}-{LOOK[name]})]({link})"


def row(study):
    """One line of badges. Every badge opens the file in which the program is used."""
    source = "".join(p.read_text(encoding="utf-8") for p in study.glob("*.py"))
    out = [("Python", "models.py")] + [(n, f) for n, f, word in (("NumPy", "models.py", "numpy"), ("SciPy", "models.py", "scipy"), ("Matplotlib", "figure.py", "matplotlib"))
                                       if (study / f).exists() and re.search(rf"^\s*(import|from) {word}", (study / f).read_text(encoding="utf-8"), re.M)]
    passed = {r["program"] for r in json.loads((study / "data" / "checks.json").read_text(encoding="utf-8")) if r["result"] == "PASS"}
    solvers = [v for k, v in SOLVER.items() if f"GAMS {k}" in passed]
    out += ([("GAMS", "models")] if solvers else []) + [(s, "check.py") for s in solvers]
    out += [(n, f) for n, f in (("GNU Octave", "models/checks.m"), ("MATLAB", "models/checks.m"), ("CoolProp", "check.py")) if n in passed]
    assert "CoolProp" not in passed or "CoolProp" in source
    return " ".join(badge(*x) for x in out)


def main():
    for checks in sorted(ROOT.glob("studies/*/data/checks.json")):
        study = checks.parents[1]
        readme = study / "README.md"
        lines = [x for x in readme.read_text(encoding="utf-8").split("\n") if not x.startswith("[![Python](https://img.shields.io")]
        if lines[1:3] == ["", ""]:
            del lines[1]
        readme.write_text("\n".join([lines[0], "", row(study), *lines[1:]]), encoding="utf-8")
        print(study.name, row(study).count("[!["))


if __name__ == "__main__":
    main()
