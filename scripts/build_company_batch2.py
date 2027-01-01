"""Calculates the studies C06 to C10, compares them with other programs and writes the figure, the catalog and the README.

Run: python scripts/build_company_batch2.py
The steps are the same as for C01 to C05, see build_company_batch1.py. Ends with an error if one comparison fails.
"""
import sys

from build_company_batch1 import build

REFS = {"C06": ("E.ON, heat and power plant in Neuss", "DE", "Python, GAMS, Octave"), "C07": ("BASF, Ludwigshafen", "DE", "Python, HiGHS, GAMS, Octave"), "C08": ("Bosch, 2.5 MW in Bamberg", "DE", "Python, GAMS, Octave, CoolProp"),
        "C09": ("Eni, biorefinery in Livorno", "IT", "Python, HiGHS, GAMS, Octave"), "C10": ("Saipem, hydrogen pipelines", "IT", "Python, Octave")}

if __name__ == "__main__":
    sys.exit(build("c06-c10", "companies2", REFS, "batch2_c06_c10.json", "build_company_batch2.py"))
