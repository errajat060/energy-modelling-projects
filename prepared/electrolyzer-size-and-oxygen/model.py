"""Does a larger electrolyzer pay off, and what is the oxygen worth?

A plant with 30 instead of 20 MW can make the same hydrogen in cheaper hours. Uses the prices of all 8,760 hours of 2025.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --mw 25 --tonnes 2500 --invest 1500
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
KWH = 54.0                                               # kWh of power per kg of hydrogen
YEAR = 0.07 / (1 - 1.07**-20) + 0.03                     # BOUND: 7 % interest, 20 years, 3 % upkeep per year
INVEST = 2000.0                                          # BOUND: EUR per kW of electrolyzers
NOW, LATER, TONNES = 20.0, 30.0, 2900.0                  # MW, MW of a larger plant, t of hydrogen per year (public)
OXYGEN = 31.998 / 2 / 2.016                              # kg of oxygen per kg of hydrogen
AIR = 0.25                                               # BOUND: kWh per kg of oxygen from air, a typical value of large plants
TWO_WEEKS = slice(0, 336)


def mean_price(mw, tonnes=TONNES, price=PRICE):
    """Mean price in EUR/MWh if the plant makes its hydrogen in the cheapest hours."""
    need = tonnes * KWH
    if mw * len(price) < need:
        raise ValueError("the plant is too small for this much hydrogen")
    p = np.sort(price)
    use = np.diff(np.r_[0, np.minimum(mw * np.arange(1, len(p) + 1), need)])
    return float((use * p).sum() / need)


def compare(mw, tonnes=TONNES, invest=INVEST):
    """EUR per kg for power and plant."""
    price = mean_price(mw, tonnes)
    power, plant = price * KWH / 1000, mw * 1000 * invest * YEAR / (tonnes * 1000)
    return {"mw": mw, "full_hours": tonnes * KWH / mw, "price_eur_mwh": price, "power_eur_kg": power, "plant_eur_kg": plant, "total_eur_kg": power + plant}


def results():
    small, large = compare(NOW), compare(LATER)
    saved = small["power_eur_kg"] - large["power_eur_kg"]
    oxygen = OXYGEN * AIR * small["price_eur_mwh"] / 1000
    hours = np.sort(PRICE[TWO_WEEKS])[:200]
    return {"size": {str(mw): compare(float(mw)) for mw in (20, 22, 25, 30, 35, 40)}, "saved_by_size": saved, "cost_of_size": large["plant_eur_kg"] - small["plant_eur_kg"],
            "limit_eur_kw": saved * TONNES / (LATER - NOW) / YEAR, "oxygen_kg": OXYGEN, "oxygen_t": OXYGEN * TONNES, "oxygen_kwh": OXYGEN * AIR, "oxygen_eur_kg": oxygen,
            "oxygen_eur_t_for_10_percent": small["power_eur_kg"] * 0.1 / OXYGEN * 1000, "two_weeks": float(hours.sum() * LATER * (1 - OXYGEN * AIR / KWH))}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Cost of hydrogen from a larger electrolyzer in cheaper hours")
    a.add_argument("--mw", type=float, help="MW of the electrolyzer")
    a.add_argument("--tonnes", type=float, default=TONNES, help="t of hydrogen per year")
    a.add_argument("--invest", type=float, default=INVEST, help="EUR per kW of electrolyzers")
    a = a.parse_args()
    if a.mw is None:
        out = results()
        (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    else:
        if min(a.mw, a.tonnes, a.invest) <= 0 or a.mw * 8760 < a.tonnes * KWH:
            raise SystemExit("all values must be positive, and the plant must be large enough for the hydrogen")
        out = compare(a.mw, a.tonnes, a.invest)
    print(json.dumps(out, indent=1))
