"""Calculates the studies C36 to C40, compares them with other programs and writes the figure, the catalog and the README.

Run: python scripts/build_company_batch8.py
The steps are the same as for C01 to C05, see build_company_batch1.py. Ends with an error if one comparison fails.
"""
import sys

from build_company_batch1 import build

REFS = {"C36": ("EWE, Emden", "DE", "Python, GAMS, GNU Octave"), "C37": ("Shell, Rheinland, REFHYNE II", "DE", "Python, GAMS, GNU Octave"), "C38": ("bp, Lingen", "DE", "Python, GAMS, GNU Octave"),
        "C39": ("Linde, Leuna", "DE", "Python, GAMS, GNU Octave, CoolProp"), "C40": ("Air Liquide, Oberhausen", "DE", "Python, GAMS, GNU Octave")}
LICENCE = "MIT for code and text, CC BY 4.0 for the SMARD.de prices and for the ERA5 weather data from Open-Meteo.com"

if __name__ == "__main__":
    sys.exit(build("c36-c40", "companies8", REFS, "batch8_c36_c40.json", "build_company_batch8.py", LICENCE))
