"""How much heat of a town can come from cheap power, and how much does a hot water store help?

An electric boiler runs when power is cheaper than gas. Linear program for all 8,760 hours of 2025, solved with HiGHS. The town is made up.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --store 400 --boiler 80 --fee 20
"""
import argparse
import csv
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import block_array, csr_array, eye_array

HERE = Path(__file__).resolve().parent


def column(name, key):
    with (HERE / "data" / name).open(encoding="utf-8") as f:
        return np.array([float(r[key]) for r in csv.DictReader(f)])


PRICE = column("prices_2025.csv", "price_eur_mwh")       # EUR/MWh, Bundesnetzagentur, SMARD.de
TEMP = column("temperature_2025.csv", "temp_c")          # degrees Celsius in Cottbus, ERA5
PEAK, WATER = 190.0, 20.0                                # BOUND: MW of heat on the coldest day, MW for hot water all year
BOILER, ETA = 120.0, 0.99                                # BOUND: MW of the electric boiler, share of the power that becomes heat
GAS = (35.0 + 56.1 * 3.6 / 1000 * 80.0) / 0.92           # EUR per MWh of heat. BOUND: gas 35 EUR/MWh, CO2 80 EUR/t, gas boiler 92 %
FLOW, LOSS = 50.0, 0.001                                 # BOUND: MW into and out of the store, share of the level lost per hour
TWO_WEEKS = slice(960, 1296)                             # February


def town():
    """MW of heat in every hour. It follows the mean temperature of the day. Below 15 C the houses are heated."""
    cold = np.maximum(15 - TEMP.reshape(-1, 24).mean(axis=1), 0)
    return np.repeat(WATER + (PEAK - WATER) * cold / cold.max(), 24)


def plan(store, fee=0.0, boiler=BOILER, hours=slice(None)):
    """Lowest cost. Variables: power for the boiler, gas heat, into the store, out of it, level. The last hour is followed by the first one."""
    q, p = town()[hours], PRICE[hours] + fee
    n = len(q)
    one, zero = eye_array(n), csr_array((n, n))
    before = csr_array((np.ones(n), (np.arange(n), (np.arange(n) - 1) % n)), shape=(n, n))
    r = linprog(np.r_[p, np.full(n, GAS), np.zeros(3 * n)], A_eq=block_array([[ETA * one, one, -one, one, zero], [zero, zero, -one, one, one - (1 - LOSS) * before]]), b_eq=np.r_[q, np.zeros(n)],
                bounds=[(0, boiler)] * n + [(0, None)] * n + [(0, FLOW)] * (2 * n) + [(0, store)] * n, method="highs")
    if not r.success:
        raise RuntimeError(r.message)
    power, gas, into, out, level = r.x.reshape(5, n)
    return {"eur": float(r.fun), "eur_mwh": float(r.fun / q.sum()), "share": float(1 - gas.sum() / q.sum()), "power_mwh": float(power.sum()), "gas_mwh": float(gas.sum())}, (power, gas, into, out, level)


def results():
    return {"heat_mwh": float(town().sum()), "gas_only": GAS, "limit": GAS * ETA, "store": {str(s): plan(s)[0] for s in (0, 300, 600, 1200)}, "fee_30": {str(s): plan(s, 30.0)[0] for s in (0, 300, 600, 1200)},
            "boiler": {str(b): plan(600, boiler=float(b))[0] for b in (40, 80, 160)}, "two_weeks": plan(600, hours=TWO_WEEKS)[0]["eur"]}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Share and cost of heat from cheap power")
    a.add_argument("--store", type=float, help="MWh of the hot water store")
    a.add_argument("--boiler", type=float, default=BOILER, help="MW of the electric boiler")
    a.add_argument("--fee", type=float, default=0.0, help="EUR/MWh on top of the market price")
    a = a.parse_args()
    if a.store is None:
        out = results()
        (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    else:
        if a.store < 0 or a.boiler < 0:
            raise SystemExit("store and boiler must be 0 or more")
        out = plan(a.store, a.fee, a.boiler)[0]
    print(json.dumps(out, indent=1))
