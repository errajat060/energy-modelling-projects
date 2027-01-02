"""How much does a store lower the peak load of a hydrogen station for forklifts, and how much CO2 does the power cause?

Linear programs for all 8,760 hours of 2025, solved with HiGHS. The CO2 of every hour comes from the measured German power generation.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --store 150 --vehicles 100
"""
import argparse
import csv
import json
from pathlib import Path

import numpy as np
from scipy.optimize import brentq, linprog
from scipy.sparse import diags_array, eye_array, hstack

HERE = Path(__file__).resolve().parent


def column(name, key):
    with (HERE / "data" / name).open(encoding="utf-8") as f:
        return np.array([float(r[key]) for r in csv.DictReader(f)])


PRICE = column("prices_2025.csv", "price_eur_mwh")       # EUR/MWh, Bundesnetzagentur, SMARD.de
GEN = {k: column("generation_2025.csv", f"{k}_mwh") for k in ("lignite", "hard_coal", "gas", "other_fossil", "other")}   # MWh per hour in Germany, SMARD.de
CO2 = {"lignite": 1119.0, "hard_coal": 860.0, "gas": 394.0, "other_fossil": 860.0}   # g per kWh, Umweltbundesamt 2026. BOUND: other fossil fuels like hard coal
GRID = sum(GEN[k] * f for k, f in CO2.items()) / sum(GEN.values())                   # g of CO2 per kWh in every hour, without imports
VEHICLES, KG = 230, 25 / 17                              # number of vehicles (public). BOUND: kg per vehicle and working day, 17 trucks of another fleet use 25 kg
KWH = 57.1                                               # kWh of power per kg: 54 for the electrolyzer and 3.1 for the compressor
GREY = 44.5 * 56.1 * 3.6 / 1000                          # kg of CO2 per kg of hydrogen from natural gas, BOUND: 44.5 kWh of gas per kg


def fills(vehicles=VEHICLES):
    """kg per hour. BOUND: two shifts on working days from 6 to 22 h, three times as many fills when a shift starts or ends. Hour 0 is midnight on Wednesday, 1 January 2025."""
    h = np.arange(8760)
    clock = h % 24
    weight = ((clock >= 6) & (clock < 22)) + 2.0 * np.isin(clock, (6, 13, 14, 21))
    return vehicles * KG * np.where((h // 24 + 2) % 7 < 5, weight, 0) / 24   # the weights of one day add up to 24


def week(vehicles=VEHICLES):
    return fills(vehicles)[120:288]                      # Monday to Sunday


def store_for(rate, use):
    """kg in the store that are needed if the plant can make rate kg per hour and the week repeats."""
    short = top = 0.0
    for u in np.r_[use, use]:
        short = max(0.0, short + u - rate)
        top = max(top, short)
    return top


def peak(store, vehicles=VEHICLES):
    """Smallest plant in MW for a store in kg."""
    use = week(vehicles)
    if store == 0:
        return float(use.max() * KWH / 1000)
    if store_for(use.mean() * (1 + 1e-9), use) <= store:
        return float(use.mean() * KWH / 1000)
    return float(brentq(lambda r: store_for(r, use) - store, use.mean() * (1 + 1e-9), use.max()) * KWH / 1000)


def plan(goal, store, mw, use):
    """kg per hour with the lowest sum of goal. The store starts and ends half full."""
    n = len(use)
    rhs = -use
    rhs[0] += store / 2
    r = linprog(np.r_[goal, np.zeros(n)], A_eq=hstack([-eye_array(n), diags_array([np.ones(n), -np.ones(n - 1)], offsets=[0, -1])]).tocsr(), b_eq=rhs,
                bounds=[(0, mw * 1000 / KWH)] * n + [(0, store)] * (n - 1) + [(store / 2, store / 2)], method="highs")
    if not r.success:
        raise RuntimeError(r.message)
    return r.x[:n]


def results():
    use, store = fills(), 300.0                          # BOUND: a store for 300 kg and a plant twice as large as the mean need
    mw = float(2 * week().mean() * KWH / 1000)
    runs = {"when it is used": use, "in the cheapest hours": plan(PRICE + 1e-3 * GRID, store, mw, use), "in the cleanest hours": plan(GRID + 1e-3 * PRICE, store, mw, use)}
    two = plan(PRICE[:336], store, mw, use[:336])
    return {"kg_day": VEHICLES * KG, "mean_mw": float(week().mean() * KWH / 1000), "peak": {str(s): peak(s) for s in (0, 50, 100, 200, 400)}, "mw": mw, "grey": GREY,
            "grid_mean": float(sum(GEN[k].sum() * f for k, f in CO2.items()) / sum(v.sum() for v in GEN.values())), "grid_low": float(np.percentile(GRID, 5)), "grid_high": float(np.percentile(GRID, 95)),
            "run": {k: {"co2": float(x @ GRID / x.sum() * KWH / 1000), "power_eur_kg": float(x @ PRICE / x.sum() * KWH / 1000)} for k, x in runs.items()}, "two_weeks": float(two @ PRICE[:336] * KWH / 1000)}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Smallest plant of a hydrogen station for forklifts")
    a.add_argument("--store", type=float, help="kg of hydrogen in the store")
    a.add_argument("--vehicles", type=int, default=VEHICLES, help="number of vehicles")
    a = a.parse_args()
    if a.store is None:
        out = results()
        (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    else:
        if a.store < 0 or a.vehicles <= 0:
            raise SystemExit("store must be 0 or more, vehicles positive")
        out = {"kg_per_working_day": a.vehicles * KG, "plant_mw": peak(a.store, a.vehicles), "mean_mw": float(week(a.vehicles).mean() * KWH / 1000)}
    print(json.dumps(out, indent=1))
