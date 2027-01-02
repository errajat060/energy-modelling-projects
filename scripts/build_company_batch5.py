"""Calculates the studies C21 to C25, compares them with other programs and writes the figure, the catalog and the README.

Run: python scripts/build_company_batch5.py
The steps are the same as for C01 to C05, see build_company_batch1.py. Ends with an error if one comparison fails.
"""
import sys

from build_company_batch1 import build

REFS = {"C21": ("BASF, Ludwigshafen", "DE", "Python, HiGHS, GAMS"), "C22": ("E.ON, heat and power plant in Neuss", "DE", "Python, MATLAB"), "C23": ("Uniper and thyssenkrupp Uhde, Gelsenkirchen", "DE", "Python, GAMS, MATLAB"),
        "C24": ("Eni, biorefinery in Livorno", "IT", "Python, MATLAB"), "C25": ("Saipem, hydrogen pipelines", "IT", "Python, MATLAB")}
LICENCE = "MIT for code and text, CC BY 4.0 for the SMARD.de prices and for the ERA5 weather data from Open-Meteo.com"

if __name__ == "__main__":
    sys.exit(build("c21-c25", "companies5", REFS, "batch5_c21_c25.json", "build_company_batch5.py", LICENCE))
