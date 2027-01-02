"""Is it worth running an electrolyzer slowly?

At part load a PEM electrolyzer needs less power per kg, but its stack wears out while it makes less hydrogen. Uses all 8,760 hours of 2025.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --load 0.6 --price 50 --stack 300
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
SIZE = 280.0                                             # MW of power at full load
V_FULL, WEAR_MV, END = 1.9, 4.8, 0.10                    # volt per cell, millivolt of wear in 1,000 hours, share of the voltage after which the stack is old: US Department of Energy
V_ZERO = 1.5                                             # BOUND: volt at which the line of the cell begins
KG_V = 26.59                                             # kWh per kg and volt: two electrons per molecule, 2 F / M
AUX_FIX, AUX_VAR = 2.0, 2.0                              # BOUND: kWh per kg for pumps and other machines at full load. One half is always on
STACK = 500.0                                            # BOUND: EUR per kW for a new stack
LEAST = 0.1                                              # BOUND: smallest load


def power(load):
    """MWh of power per hour for each t per hour that the plant could make at full load."""
    return load * (KG_V * (V_ZERO + (V_FULL - V_ZERO) * load) + AUX_VAR) + AUX_FIX * (load > 0)


FULL = SIZE / power(1.0)                                 # t per hour at full load
LIFE = END * V_FULL * 1e6 / WEAR_MV                      # running hours of a stack


def steady(load, price=60.0, stack=STACK):
    """One load and one power price for the whole life of the stack. EUR per kg for power and for the stack."""
    return {"kwh_kg": float(power(load) / load), "power": float(price * power(load) / load / 1000), "stack": float(stack * SIZE / LIFE / FULL / load)}


def best_load(price=60.0, stack=STACK):
    """Load with the lowest cost of power and stack. The slope of the cost is zero there."""
    fixed = price * AUX_FIX + stack * 1000 * SIZE / LIFE / FULL
    return float(np.clip(np.sqrt(fixed / (price * KG_V * (V_FULL - V_ZERO))), LEAST, 1))


def year(value, part=True, stack=STACK):
    """Best load in every hour if hydrogen brings value in EUR per kg. part: False allows only full load or off."""
    wear = stack * 1000 * SIZE / LIFE                    # EUR per running hour
    line, curve = KG_V * V_ZERO + AUX_VAR, KG_V * (V_FULL - V_ZERO)
    with np.errstate(divide="ignore", invalid="ignore"):
        load = np.where(PRICE > 0, (1000 * value - PRICE * line) / (2 * PRICE * curve), 1.0)
    load = np.clip(load, LEAST, 1) if part else np.ones(len(PRICE))
    gain = FULL * (1000 * value * load - PRICE * power(load)) - wear
    load = np.where(gain > 0, load, 0)
    return {"earned_eur": float(gain[gain > 0].sum()), "hours": int((load > 0).sum()), "part_hours": int(((load > 0) & (load < 1)).sum()), "tonnes": float(FULL * load.sum())}


def results():
    loads = (0.3, 0.5, 0.75, 1.0)
    return {"life_hours": LIFE, "full_t_h": FULL, "steady": {str(x): steady(x) for x in loads}, "least_power_load": best_load(1.0, 0.0), "best_load": {str(s): best_load(stack=s) for s in (100.0, 250.0, 500.0)},
            "curve": [[x, *list(steady(x).values())[1:]] for x in np.linspace(0.2, 1, 41).tolist()], "value": {str(v): {"part": year(v), "full": year(v, False)} for v in (3, 4, 5, 6)}}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Cost of hydrogen at part load with the wear of the stack")
    a.add_argument("--load", type=float, help="load of the plant, from 0.1 to 1")
    a.add_argument("--price", type=float, default=60.0, help="EUR per MWh of power")
    a.add_argument("--stack", type=float, default=STACK, help="EUR per kW for a new stack")
    a = a.parse_args()
    if a.load is None:
        out = results()
        (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    else:
        if not LEAST <= a.load <= 1 or a.price <= 0 or a.stack < 0:
            raise SystemExit("load must be between 0.1 and 1, price positive, stack 0 or more")
        out = steady(a.load, a.price, a.stack) | {"best_load": best_load(a.price, a.stack)}
    print(json.dumps(out, indent=1))
