"""From which distance is liquid hydrogen cheaper on the road than compressed hydrogen?

Liquid hydrogen needs more energy and a dear plant, but one truck carries much more. Prices of all 8,760 hours of 2025 give the mean price of power.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --day 30000 --truck 900 --road 2.2
"""
import argparse
import csv
import json
from pathlib import Path

import numpy as np
HERE = Path(__file__).resolve().parent


def column(name, key):
    with (HERE / "data" / name).open(encoding="utf-8") as f:
        return np.array([float(r[key]) for r in csv.DictReader(f)])


PRICE = column("prices_2025.csv", "price_eur_mwh")       # EUR/MWh, Bundesnetzagentur, SMARD.de
YEAR = 0.07 / (1 - 1.07**-20) + 0.03                     # BOUND: 7 % interest, 20 years, 3 % upkeep per year
LIQUID_KWH = 11.0                                        # kWh per kg to make hydrogen liquid. BOUND within 10 to 13, US Department of Energy
LOAD = {"liquid": 3500.0, "new": 1000.0, "old": 350.0}   # BOUND: kg per truck: liquid, compressed at 500 bar, compressed at 200 bar
ROAD = 2.5                                               # BOUND: EUR per km of truck with driver, paid there and back
PRESS = 0.35                                             # BOUND: EUR per kg for the compressor and its upkeep
DAY = 10000.0                                            # kg of hydrogen per day


def squeeze(low=30.0, high=500.0, stages=3, t=303.15):
    """kWh of power per kg of hydrogen, from low to high pressure in bar. Cooling to 30 C after each stage. BOUND: 75 % efficiency, 95 % motor.

    Real gas through the density p = rho R T (1 + b p), b from tables of hydrogen at 30 C.
    """
    b, r, k = 5.7e-4, 4.1242, 1.41                       # 1/bar, kJ/(kg K), ratio of the heat capacities
    ratio = (high / low) ** (1 / stages)
    total, p = 0.0, low
    for _ in range(stages):
        q = p * ratio
        total += (k / (k - 1) * r * t * (ratio ** ((k - 1) / k) - 1) + b * r * t * (q - p)) / 0.75 / 0.95
        p = q
    return total / 3600


def liquefier(day):
    """Million EUR for a plant that makes this many kg per day liquid. 50 for 6,000 and 800 for 200,000 kg (US Department of Energy), a power law between. BOUND: 1 EUR for 1 USD."""
    return 50 * (day / 6000) ** (np.log(16) / np.log(200 / 6))


def before(day):
    """EUR per kg before the first km: liquid, compressed."""
    power = float(PRICE.mean()) / 1000
    return float(LIQUID_KWH * power + liquefier(day) * 1e6 * YEAR / (day * 365)), float(squeeze() * power + PRESS)


def distance(day, truck, road=ROAD):
    """km from which liquid hydrogen is cheaper than compressed hydrogen in trucks with this many kg."""
    liquid, gas = before(day)
    return float((liquid - gas) / (2 * road * (1 / truck - 1 / LOAD["liquid"])))


def results():
    liquid, gas = before(DAY)
    km = list(range(0, 1001, 50))
    return {"compression_kwh": squeeze(), "liquid_eur": {str(int(d)): before(d)[0] for d in (DAY, 50000.0)}, "gas_eur": gas, "power_eur": LIQUID_KWH * float(PRICE.mean()) / 1000, "share": LIQUID_KWH / 33.33,
            "km": {str(int(d)): {k: distance(d, LOAD[k]) for k in ("new", "old")} for d in (DAY, 50000.0)}, "trucks": {k: DAY / v for k, v in LOAD.items()},
            "road": {str(r): {k: distance(DAY, LOAD[k], r) for k in ("new", "old")} for r in (2.0, 2.5, 3.0)},
            "way": km, "cost": {k: [(liquid if k == "liquid" else gas) + 2 * ROAD * x / v for x in km] for k, v in LOAD.items()}}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Distance from which liquid hydrogen is cheaper by truck")
    a.add_argument("--day", type=float, help="kg of hydrogen per day")
    a.add_argument("--truck", type=float, default=LOAD["new"], help="kg per truck with compressed hydrogen")
    a.add_argument("--road", type=float, default=ROAD, help="EUR per km of truck with driver")
    a = a.parse_args()
    if a.day is None:
        out = results()
        (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    else:
        if a.day <= 0 or not 0 < a.truck < LOAD["liquid"] or a.road <= 0:
            raise SystemExit("day and road must be positive, truck between 0 and 3,500 kg")
        liquid, gas = before(a.day)
        out = {"liquid_eur_kg": liquid, "compressed_eur_kg": gas, "liquid_is_cheaper_from_km": distance(a.day, a.truck, a.road)}
    print(json.dumps(out, indent=1))
