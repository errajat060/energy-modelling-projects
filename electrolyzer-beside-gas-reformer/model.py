"""How much cheap power can an electrolyzer use if the gas reformer next to it changes slowly?

Together they must make the same amount of hydrogen in every hour. Linear program for all 8,760 hours of 2025, solved with HiGHS.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --ramp 0.03 --gas 45 --co2 100
"""
import argparse
import csv
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import diags_array, vstack

HERE = Path(__file__).resolve().parent


def column(name, key):
    with (HERE / "data" / name).open(encoding="utf-8") as f:
        return np.array([float(r[key]) for r in csv.DictReader(f)])


PRICE = column("prices_2025.csv", "price_eur_mwh")       # EUR/MWh, Bundesnetzagentur, SMARD.de
GAS_ALL = 35.0 + 56.1 * 3.6 / 1000 * 80.0                # EUR per MWh of natural gas with its CO2. BOUND: gas 35 EUR/MWh, CO2 80 EUR/t. 56.1 kg of CO2 per GJ: IPCC
KWH = 54.0                                               # kWh of power per kg of hydrogen, and MW for 1 t per hour
GAS_KWH = 44.5                                           # BOUND: kWh of gas per kg of hydrogen from the reformer
NEED, REFORMER, CELLS = 3.0, 3.0, 1.0                    # BOUND: t per hour: need of the site, size of the reformer, size of the electrolyzer
RAMPS = (1.0, 0.1, 0.05, 0.02, 0.01)                     # BOUND: share of its size by which the reformer can change per hour
TWO_WEEKS = slice(2904, 3240)                            # May


def plan(ramp, gas=GAS_ALL, hours=slice(None)):
    """t per hour from the electrolyzer with the lowest cost, and EUR saved against the reformer alone. The reformer makes the rest."""
    price = PRICE[hours]
    n = len(price)
    step = diags_array([-np.ones(n - 1), np.ones(n - 1)], offsets=[0, 1], shape=(n - 1, n))
    r = linprog(KWH * price - GAS_KWH * gas, A_ub=vstack([step, -step]).tocsr(), b_ub=np.full(2 * (n - 1), ramp * REFORMER), bounds=(0, CELLS), method="highs")
    if not r.success:
        raise RuntimeError(r.message)
    return r.x, -float(r.fun)


def numbers(ramp, gas=GAS_ALL):
    made, saved = plan(ramp, gas)
    return {"tonnes": float(made.sum()), "saved_eur": saved, "co2_t": float(made.sum() * GAS_KWH * 56.1 * 3.6 / 1000), "two_weeks": plan(ramp, gas, TWO_WEEKS)[1]}


def results():
    k = slice(TWO_WEEKS.start, TWO_WEEKS.start + 96)
    return {"limit_eur_mwh": GAS_KWH * GAS_ALL / KWH, "gas_eur_kg": GAS_KWH * GAS_ALL / 1000, "cheap_hours": int((KWH * PRICE < GAS_KWH * GAS_ALL).sum()), "ramp": {str(r): numbers(r) for r in RAMPS},
            "four_days": {"price": PRICE[k].tolist(), **{str(r): plan(r)[0][k].tolist() for r in (1.0, 0.02)}}}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Savings of an electrolyzer next to a slow reformer")
    a.add_argument("--ramp", type=float, help="share of its size by which the reformer can change per hour")
    a.add_argument("--gas", type=float, default=35.0, help="EUR per MWh of natural gas")
    a.add_argument("--co2", type=float, default=80.0, help="EUR per t of CO2")
    a = a.parse_args()
    if a.ramp is None:
        out = results()
        (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    else:
        if not 0 <= a.ramp <= 1 or a.gas < 0 or a.co2 < 0:
            raise SystemExit("ramp must be between 0 and 1, gas and co2 0 or more")
        out = numbers(a.ramp, a.gas + 56.1 * 3.6 / 1000 * a.co2)
    print(json.dumps(out, indent=1))
