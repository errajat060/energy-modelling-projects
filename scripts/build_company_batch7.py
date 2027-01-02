"""Calculates the studies C31 to C35, compares them with other programs and writes the figure, the catalog and the README.

Run: python scripts/build_company_batch7.py
The steps are the same as for C01 to C05, see build_company_batch1.py. Ends with an error if one comparison fails.
"""
import sys

from build_company_batch1 import build

REFS = {"C31": ("German network agency, connection fees by region", "DE", "Python, GAMS, GNU Octave"), "C32": ("TotalEnergies, Sunfire and Fraunhofer, Leuna", "DE", "Python, GAMS, GNU Octave, CoolProp"),
        "C33": ("MB Energy, ammonia terminal in Hamburg", "DE", "Python, GAMS, GNU Octave"), "C34": ("EU rules for hydrogen at gas borders", "EU", "Python, GAMS, GNU Octave"),
        "C35": ("Autostrada del Brennero, hydrogen stations", "IT", "Python, GAMS, GNU Octave")}
LICENCE = "MIT for code and text, CC BY 4.0 for the SMARD.de prices and for the ERA5 weather data from Open-Meteo.com"

if __name__ == "__main__":
    sys.exit(build("c31-c35", "companies7", REFS, "batch7_c31_c35.json", "build_company_batch7.py", LICENCE))
