"""Calculates the studies C26 to C30, compares them with other programs and writes the figure, the catalog and the README.

Run: python scripts/build_company_batch6.py
The steps are the same as for C01 to C05, see build_company_batch1.py. Ends with an error if one comparison fails.
"""
import sys

from build_company_batch1 import build

REFS = {"C26": ("LEAG, gas power plants that are ready for hydrogen", "DE", "Python, HiGHS, GAMS, MATLAB"), "C27": ("Cottbus, district heating", "DE", "Python, HiGHS, GAMS, MATLAB"), "C28": ("Hydrogen network in Lusatia", "DE", "Python, GAMS, MATLAB"),
        "C29": ("LEAG, battery in Boxberg", "DE", "Python, GAMS, MATLAB"), "C30": ("Funds for the land after mining, Brandenburg and Saxony", "DE", "Python, GAMS, MATLAB")}
LICENCE = "MIT for code and text, CC BY 4.0 for the SMARD.de prices and for the ERA5 weather data from Open-Meteo.com"

if __name__ == "__main__":
    sys.exit(build("c26-c30", "companies6", REFS, "batch6_c26_c30.json", "build_company_batch6.py", LICENCE))
