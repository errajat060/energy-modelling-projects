"""Calculates the studies C11 to C15, compares them with other programs and writes the figure, the catalog and the README.

Run: python scripts/build_company_batch3.py
The steps are the same as for C01 to C05, see build_company_batch1.py. Ends with an error if one comparison fails.
"""
import sys

from build_company_batch1 import build

REFS = {"C11": ("Volkswagen, Wolfsburg", "DE", "Python, GAMS, MATLAB"), "C12": ("BMW, Leipzig", "DE", "Python, HiGHS, GAMS, MATLAB"), "C13": ("Mercedes-Benz, wind farm in Papenburg", "DE", "Python, HiGHS, GAMS, MATLAB"),
        "C14": ("Terna, lines from the south of Italy", "IT", "Python, GAMS, MATLAB"), "C15": ("Edison and Saipem, Brindisi and Taranto", "IT", "Python, GAMS, MATLAB")}
LICENCE = "MIT for code and text, CC BY 4.0 for the SMARD.de prices and generation and for the ERA5 weather data from Open-Meteo.com"

if __name__ == "__main__":
    sys.exit(build("c11-c15", "companies3", REFS, "batch3_c11_c15.json", "build_company_batch3.py", LICENCE))
