"""Can the heat of a methanol reactor make all the steam for a hot electrolyzer?

Methanol from CO2 and hydrogen gives off heat. A high-temperature electrolyzer needs steam and then less power. The model compares both per t of methanol.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --power 60 --gas 45 --hot 38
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
H2, WATER, METHANOL = 2.016, 18.015, 32.042              # kg per kmol
REACTION = 49.5                                          # MJ per kmol of methanol from CO2 and 3 H2, all as gases, textbook value
STEAM = 2745.9 - 84.0                                    # kJ per kg: saturated steam of 150 C from water of 20 C, steam tables
COLD, HOT = 54.0, 40.0                                   # kWh of power per kg of hydrogen: normal electrolyzer, and BOUND: hot electrolyzer with steam from outside
BOILER = 0.92                                            # BOUND: efficiency of a gas boiler
GAS, CO2 = 35.0, 80.0                                    # BOUND: EUR per MWh of natural gas, EUR per t of CO2. 56.1 kg of CO2 per GJ: IPCC
HYDROGEN = 3 * H2 / METHANOL                             # t of hydrogen per t of methanol
NEED = HYDROGEN * WATER / H2 * STEAM / 3600              # MWh of heat for the steam per t of methanol
HEAT = REACTION / METHANOL / 3.6                         # MWh of heat from the reactor per t of methanol


def steam_price(gas=GAS, co2=CO2):
    """EUR per MWh of steam from a gas boiler."""
    return (gas + 56.1 * 3.6 / 1000 * co2) / BOILER


def cost(power, gas=GAS, hot=HOT):
    """EUR for energy per t of methanol."""
    steam = steam_price(gas)
    return {"normal": HYDROGEN * COLD * power, "hot": HYDROGEN * hot * power + NEED * steam, "hot_with_reactor": HYDROGEN * hot * power + (NEED - HEAT) * steam}


def even(gas=GAS, hot=HOT):
    """EUR per MWh of power at which a plant with only hot electrolyzers and the heat of the reactor costs as much as the normal one."""
    return (NEED - HEAT) * steam_price(gas) / (HYDROGEN * (COLD - hot))


def steam_limit(gas=GAS, hot=HOT):
    """EUR per MWh of power below which it is not worth buying steam."""
    return NEED * steam_price(gas) / (HYDROGEN * (COLD - hot))


def best(power, gas=GAS, hot=HOT):
    """EUR for energy per t of methanol with the best mix. Below the limit, the hot electrolyzer makes only as much as the heat of the reactor allows."""
    free = HEAT / NEED
    return cost(power, gas, hot)["hot_with_reactor"] if power > steam_limit(gas, hot) else HYDROGEN * power * (COLD - free * (COLD - hot))


def results():
    mean = float(PRICE.mean())
    return {"hydrogen_t": HYDROGEN, "need_mwh": NEED, "heat_mwh": HEAT, "share": HEAT / NEED, "steam_eur_mwh": steam_price(), "mean_price": mean, "power_mwh": {"normal": HYDROGEN * COLD, "hot": HYDROGEN * HOT}, "cost": cost(mean),
            "fee_20": {"normal": 20 * HYDROGEN * COLD, "hot": 20 * HYDROGEN * HOT}, "even": even(), "steam_limit": steam_limit(), "hours_below": int((PRICE < steam_limit()).sum()), "by_power": {str(p): cost(p) | {"best": best(p)} for p in (0, 10, 20, 30, 40, 60, 80, 100, 120)}}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Energy cost of methanol with a normal or a hot electrolyzer")
    a.add_argument("--power", type=float, help="EUR per MWh of power")
    a.add_argument("--gas", type=float, default=GAS, help="EUR per MWh of natural gas")
    a.add_argument("--hot", type=float, default=HOT, help="kWh of power per kg of hydrogen in the hot electrolyzer")
    a = a.parse_args()
    if a.power is None:
        out = results()
        (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    else:
        if a.gas < 0 or not 0 < a.hot < COLD:
            raise SystemExit("gas must be 0 or more, hot between 0 and 54")
        out = cost(a.power, a.gas, a.hot) | {"best": best(a.power, a.gas, a.hot), "steam_limit": steam_limit(a.gas, a.hot)}
    print(json.dumps(out, indent=1))
