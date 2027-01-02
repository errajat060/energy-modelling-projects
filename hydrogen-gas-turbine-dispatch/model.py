"""How often does a gas power plant run if it burns hydrogen?

Every start costs money, and the plant cannot run at a very small load. Exact plan for all 8,760 hours of 2025 with dynamic programming.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --volume 0.3 --hydrogen 3 --co2 120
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
CO2_MWH = 56.1 * 3.6 / 1000                              # t of CO2 per MWh of natural gas, IPCC
GAS, CO2 = 35.0, 80.0                                    # BOUND: EUR per MWh of gas, EUR per t of CO2
POWER, ETA, LEAST = 800.0, 0.626, 0.30                   # BOUND: MW, smallest load. Efficiency with a steam turbine from the maker (public)
HALF = 0.9                                               # efficiency at half load over the one at full load, UK Energy Research Centre
START, OM = 60.0, 3.0                                    # BOUND: EUR per MW for one start, EUR per MWh of power for upkeep
H2_M3, GAS_M3, H2_KG = 10.8 / 3.6, 35.9 / 3.6, 33.33     # lower heating value: kWh per cubic metre of hydrogen and methane, kWh per kg of hydrogen
TWO_WEEKS = slice(0, 336)


def share(volume):
    """Share of the energy that comes from hydrogen if this share of the volume is hydrogen."""
    return volume * H2_M3 / (volume * H2_M3 + (1 - volume) * GAS_M3)


def fuel(load):
    """MWh of fuel in one hour at a load between 0.3 and 1. A line through the points at half and full load."""
    half = 0.5 / HALF
    return POWER / ETA * (2 * half - 1 + 2 * (1 - half) * load)


def fuel_price(volume, hydrogen, co2=CO2):
    """EUR per MWh of the mix, with CO2. hydrogen in EUR per kg."""
    s = share(volume)
    return s * hydrogen * 1000 / H2_KG + (1 - s) * (GAS + CO2_MWH * co2)


def dispatch(price, cost):
    """Load in every hour and EUR earned. The plant starts cold. Costs grow in a line, so the best load is always the smallest or the full one."""
    loads = np.array([LEAST, 1.0])
    gain = np.array([POWER * x * (price - OM) - fuel(x) * cost for x in loads])
    best, pick = gain.max(0), loads[gain.argmax(0)]
    off, on, back = 0.0, -np.inf, np.zeros((2, len(price)), int)
    for t, g in enumerate(best):
        start = off - START * POWER
        back[1, t], back[0, t] = on >= start, on > off
        off, on = max(off, on), max(on, start) + g
    state, load = int(on > off), np.zeros(len(price))
    for t in range(len(price) - 1, -1, -1):
        if state:
            load[t] = pick[t]
        state = int(back[state, t])
    return load, float(max(on, off))


def year(volume, hydrogen=0.0, co2=CO2):
    load, earned = dispatch(PRICE, fuel_price(volume, hydrogen, co2))
    on = load > 0
    burnt = float(fuel(load[on]).sum())
    return {"hours": int(on.sum()), "starts": int((np.diff(np.r_[0, on]) == 1).sum()), "gwh": float(POWER * load.sum() / 1000), "earned_eur": earned, "hydrogen_t": burnt * share(volume) / H2_KG, "co2_t": burnt * (1 - share(volume)) * CO2_MWH}


def results():
    flow = fuel(1.0) * share(0.5) * 1000 / H2_KG
    return {"energy": {str(v): share(v) for v in (0.3, 0.5, 0.7, 1.0)}, "curve": [[v, share(v)] for v in np.linspace(0, 1, 21).tolist()], "hydrogen_kg_h": flow, "electrolyzers_mw": flow * 54 / 1000, "even_eur_kg": (GAS + CO2_MWH * CO2) * H2_KG / 1000, "gas": year(0.0),
            "price": {str(h): year(0.5, h) for h in (2.0, 3.0, 4.0, 5.5)}, "volume": {str(v): year(v, 4.0) for v in (0.3, 0.5, 0.7, 1.0)}, "eur_per_t_co2": (4.0 * 1000 / H2_KG - GAS) / CO2_MWH,
            "two_weeks": {"gas": dispatch(PRICE[TWO_WEEKS], fuel_price(0.0, 0.0))[1], "mix": dispatch(PRICE[TWO_WEEKS], fuel_price(0.5, 4.0))[1]}}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Hours and profit of a gas power plant with hydrogen")
    a.add_argument("--volume", type=float, help="share of hydrogen by volume")
    a.add_argument("--hydrogen", type=float, default=4.0, help="EUR per kg of hydrogen")
    a.add_argument("--co2", type=float, default=CO2, help="EUR per t of CO2")
    a = a.parse_args()
    if a.volume is None:
        out = results()
        (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    else:
        if not 0 <= a.volume <= 1 or a.hydrogen < 0 or a.co2 < 0:
            raise SystemExit("volume must be between 0 and 1, prices 0 or more")
        out = year(a.volume, a.hydrogen, a.co2)
    print(json.dumps(out, indent=1))
