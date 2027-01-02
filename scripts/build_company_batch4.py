"""Calculates the studies C16 to C20, compares them with other programs and writes the figure, the catalog and the README.

Run: python scripts/build_company_batch4.py
The steps are the same as for C01 to C05, see build_company_batch1.py. Ends with an error if one comparison fails.
"""
import sys

from build_company_batch1 import build

REFS = {"C16": ("Uniper, storage in Krummhoern", "DE", "Python, HiGHS, GAMS, GNU Octave, MATLAB"), "C17": ("GASCADE, German hydrogen core network", "DE", "Python, GAMS, GNU Octave, MATLAB"), "C18": ("Covestro, contract for offshore wind power", "DE", "Python, GAMS, GNU Octave, MATLAB"),
        "C19": ("Italgas, Sestu", "IT", "Python, GAMS, GNU Octave, MATLAB"), "C20": ("Ansaldo Energia, Genoa", "IT", "Python, GAMS, GNU Octave, MATLAB")}
LICENCE = "MIT for code and text, CC BY 4.0 for the SMARD.de prices and for the ERA5 weather data from Open-Meteo.com"

if __name__ == "__main__":
    sys.exit(build("c16-c20", "companies4", REFS, "batch4_c16_c20.json", "build_company_batch4.py", LICENCE))
