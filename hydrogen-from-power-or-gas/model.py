"""Electrolysis, pyrolysis or reforming: which way to hydrogen has the lowest energy cost?

Compares energy and CO2 of three ways, and finds the cheapest mix if the CO2 per kg is limited. Linear program, solved with HiGHS.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --power 50 --gas 30 --co2 120
"""
import argparse
import csv
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

HERE = Path(__file__).resolve().parent


def column(name, key):
    with (HERE / "data" / name).open(encoding="utf-8") as f:
        return np.array([float(r[key]) for r in csv.DictReader(f)])


PRICE = column("prices_2025.csv", "price_eur_mwh")       # EUR/MWh, Bundesnetzagentur, SMARD.de
CO2_GAS = 56.1 * 3.6 / 1000                              # t of CO2 per MWh of natural gas, IPCC
GAS, CO2 = 35.0, 80.0                                    # BOUND: EUR per MWh of natural gas, EUR per t of CO2
ELECTROLYSIS = 54.0                                      # kWh of power per kg of hydrogen: 54 MW for 1 t per hour, public
PYROLYSIS = ELECTROLYSIS / 5                             # kWh of power per kg: one fifth, public statement of a developer
PLASMA = 39.0                                            # kWh of power per kg: upper value for plasma, Argonne National Laboratory
PYRO_GAS = 16.043 / (4 * 1.008) * 50.03 / 3.6 / 0.9      # kWh of gas per kg: CH4 gives C and 2 H2, 50.03 MJ per kg of methane. BOUND: 90 % yield
CARBON = 12.011 / (4 * 1.008)                            # kg of solid carbon per kg of hydrogen
REFORMING = 44.5                                         # BOUND: kWh of gas per kg, an efficiency of 75 %
GRID = 0.344                                             # kg of CO2 per kWh, German power in 2025, Umweltbundesamt


def ways(power, gas=GAS, co2=CO2, grid=GRID):
    """EUR per kg for energy and CO2, and kg of CO2 per kg. The power price already holds the CO2 cost of the power plants."""
    return {"electrolysis": {"eur_kg": ELECTROLYSIS * power / 1000, "co2_kg": ELECTROLYSIS * grid},
            "pyrolysis": {"eur_kg": (PYROLYSIS * power + PYRO_GAS * gas) / 1000, "co2_kg": PYROLYSIS * grid},
            "reforming": {"eur_kg": REFORMING * (gas + CO2_GAS * co2) / 1000, "co2_kg": REFORMING * CO2_GAS}}


def equal_price(gas=GAS, carbon=0.0, pyrolysis=PYROLYSIS):
    """EUR per MWh of power below which electrolysis costs less than pyrolysis. carbon: EUR per t that the solid carbon brings."""
    return (PYRO_GAS * gas - CARBON * carbon) / (ELECTROLYSIS - pyrolysis)


def mix(limit, grid, power=80.0):
    """Cheapest mix for 3 t per hour with at most limit kg of CO2 per kg. BOUND: electrolysis and pyrolysis can make 1 t per hour each."""
    w = list(ways(power, grid=grid).values())
    r = linprog([x["eur_kg"] for x in w], A_eq=[[1, 1, 1]], b_eq=[3], A_ub=[[x["co2_kg"] for x in w]], b_ub=[3 * limit], bounds=[(0, 1), (0, 1), (0, 3)], method="highs")
    return {"t_h": r.x.tolist(), "eur_kg": float(r.fun / 3)} if r.success else None


def results():
    even = equal_price()
    return {"at_80": ways(80.0), "pyro_gas_kwh": PYRO_GAS, "carbon_kg": CARBON, "equal": even, "hours": int((PRICE < even).sum()), "equal_by_gas": {str(g): equal_price(g) for g in (25, 50)}, "equal_plasma": equal_price(pyrolysis=PLASMA),
            "equal_by_carbon": {str(c): equal_price(carbon=c) for c in (200, 400)}, "grid_equal_g": 1000 * REFORMING * CO2_GAS / ELECTROLYSIS, "mix": {f"{k}|{g}": mix(k, g) for g in (GRID, 0.05) for k in (9, 8, 7, 5, 4)}}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Energy cost and CO2 of three ways to make hydrogen")
    a.add_argument("--power", type=float, help="EUR per MWh of power")
    a.add_argument("--gas", type=float, default=GAS, help="EUR per MWh of natural gas")
    a.add_argument("--co2", type=float, default=CO2, help="EUR per t of CO2")
    a = a.parse_args()
    if a.power is None:
        out = results()
        (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    else:
        if a.gas < 0 or a.co2 < 0:
            raise SystemExit("gas and co2 must be 0 or more")
        out = ways(a.power, a.gas, a.co2)
    print(json.dumps(out, indent=1))
