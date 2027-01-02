"""How much wind power does a steady user get in the same hour, and does a battery pay off?

The user needs as much power per year as the wind farm makes. The model follows a battery through all 8,760 hours of 2025.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --hours 6 --cell 80 --farm 200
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
SPEED = column("wind_2025.csv", "wind_ms")               # m/s at 100 m in Papenburg, ERA5
FARM, HUB = 140.0, 164.0                                 # MW and height in m of a real wind farm (public)
ROUND, LONG = 0.88, 4.0                                  # BOUND: share of the power that the battery gives back, hours to fill or empty it
CELL = 110.0                                             # BOUND: EUR per kWh, 125 US dollars in October 2025 after Ember
YEAR = 0.07 / (1 - 1.07**-20) + 0.015                    # BOUND: 7 % interest, 20 years, 1.5 % upkeep per year
TWO_WEEKS = slice(0, 336)


def wind():
    """Output per MW. BOUND: simple curve from 3 to 11 m/s, off above 25 m/s, height exponent 0.14, 12 % losses."""
    v = SPEED * (HUB / 100) ** 0.14
    return 0.88 * np.where((v < 3) | (v > 25), 0, np.minimum((v**3 - 27) / (11.0**3 - 27), 1))


def battery(power, load, size):
    """MWh from the battery in every hour, and its level. It takes only surplus wind power. size in MWh."""
    level, out, levels = 0.0, np.zeros(len(power)), np.zeros(len(power))
    for t, gap in enumerate(power - load):
        if gap > 0:
            level += min(gap, size / LONG, (size - level) / ROUND) * ROUND
        else:
            out[t] = min(-gap, size / LONG, level)
            level -= out[t]
        levels[t] = level
    return out, levels


def user(hours, farm=FARM, cell=CELL):
    """hours: size of the battery in hours of the need."""
    power = farm * wind()
    load = power.mean()
    extra = np.maximum(power - load, 0)
    sold, size = float((extra * PRICE).sum() / extra.sum()), hours * load
    got = float(battery(power, load, size)[0].sum()) if size > 0 else 0.0
    cost = cell * 1000 * size * YEAR
    return {"load_mw": float(load), "battery_mwh": float(size), "covered": float((np.minimum(power, load).sum() + got) / (load * 8760)), "full_cycles": got / size if size else 0.0,
            "eur_mwh_lost": cost / got if got else None, "eur_mwh_sold": cost / got + sold / ROUND if got else None}


def results():
    power = FARM * wind()
    load, extra = power.mean(), np.maximum(power - power.mean(), 0)
    k = slice(0, 240)
    return {"full_hours": float(power.sum() / FARM), "load_mw": float(load), "surplus_gwh": float(extra.sum() / 1000), "surplus_eur_mwh": float((extra * PRICE).sum() / extra.sum()), "mean_price": float(PRICE.mean()),
            "battery": {str(h): user(h) for h in (0, 2, 4, 8, 12, 24, 48)}, "half_price": user(4, cell=CELL / 2)["eur_mwh_lost"], "two_weeks": float(battery(power[TWO_WEEKS], load, 4 * load)[0].sum()), "ten_days": power[k].tolist()}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Wind power for a steady user, with a battery")
    a.add_argument("--hours", type=float, help="size of the battery in hours of the need")
    a.add_argument("--cell", type=float, default=CELL, help="EUR per kWh of battery")
    a.add_argument("--farm", type=float, default=FARM, help="MW of the wind farm")
    a = a.parse_args()
    if a.hours is None:
        out = results()
        (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    else:
        if a.hours < 0 or a.cell < 0 or a.farm <= 0:
            raise SystemExit("hours and cell must be 0 or more, farm positive")
        out = user(a.hours, a.farm, a.cell)
    print(json.dumps(out, indent=1))
