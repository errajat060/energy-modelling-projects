"""What does a hydrogen cavern save at the power prices of 2025, and when is a large one needed?

Electrolyzers with 500 MW serve a steady customer who needs half of what they can make. A store lets them run in cheap hours.
Linear program for all 8,760 hours, solved with HiGHS. Values marked BOUND are assumptions.
Run: python model.py (less than a minute), or for one size of the store: python model.py --days 3
"""
import argparse
import csv
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import diags, eye, hstack, vstack

HERE = Path(__file__).resolve().parent
with (HERE / "data" / "prices_2025.csv").open(encoding="utf-8") as f:
    PRICE = np.array([float(r["price_eur_mwh"]) for r in csv.DictReader(f)])   # EUR/MWh, Bundesnetzagentur, SMARD.de
KWH, LOW = 54.0, 33.33                         # BOUND: kWh of power per kg of hydrogen; kWh of energy in one kg (lower heating value)
PLANT = 500.0                                  # BOUND: MW of electrolyzers
TOP = PLANT / KWH                              # t per hour at full power
NEED = TOP / 2                                 # BOUND: t per hour for the customer
CAVERN = 230e6 / LOW / 1000                    # t in a store for 230 GWh, from a public plan
PUSH, LOSS = 1.5, 0.01                         # BOUND: kWh per kg into the store; share of the stored hydrogen that is lost
SHARE = 0.07 / (1 - 1.07**-20) + 0.03          # BOUND: yearly share of the price: 7 % interest, 20 years, 3 % upkeep
MACHINE = PLANT / 2 * 1000 * 2000.0 * SHARE    # BOUND: EUR per year for the extra 250 MW of electrolyzers at 2,000 EUR per kW
SALT = 3.66 * LOW * SHARE                      # BOUND: EUR per kg and year for a cavern, from 3.66 USD per kWh in a US study, 1 USD taken as 1 EUR
TWO_WEEKS = slice(4200, 4536)                  # late June and early July


def plan(price, store, start, end):
    """Cheapest way to serve the customer. Returns t per hour made, put into the store and taken out. store, start and end in t."""
    n = len(price)
    step = diags([np.ones(n), -np.ones(n - 1)], [0, -1])               # level now minus level before = (1 - loss) * in - out
    zero, one = 0 * eye(n), eye(n)
    rows = vstack([hstack([one, -one, one, zero]), hstack([zero, -(1 - LOSS) * one, one, step])]).tocsr()
    rhs = np.zeros(2 * n); rhs[:n] = NEED; rhs[n] = start
    goal = np.r_[KWH * price, PUSH * price + 1e-3, np.zeros(2 * n)]    # the small extra cost stops empty turns when power is free
    limits = [(0, TOP)] * (2 * n) + [(0, NEED)] * n + [(0, store)] * (n - 1) + [(end, store)]
    r = linprog(goal, A_eq=rows, b_eq=rhs, bounds=limits, method="highs")
    if not r.success:
        raise RuntimeError(r.message)
    return r.x[:n], r.x[n:2 * n], r.x[2 * n:3 * n]


def bill(made, into, price):
    return float(price @ (KWH * made + PUSH * into))


def day_ahead(store):
    """The same plant, but it knows the prices only until the end of the day. For the next six days it expects the mean of the last two weeks."""
    level, out = store / 2, np.zeros((3, 8760))
    for d in range(365):
        now = PRICE[24 * d:24 * d + 24]
        past = PRICE[max(0, 24 * (d - 14)):24 * d].reshape(-1, 24).mean(0) if d else now
        x = plan(np.r_[now, np.tile(past, min(7, 365 - d) - 1)], store, level, store / 2)
        for a, b in zip(out, x):
            a[24 * d:24 * d + 24] = b[:24]
        level = min(store, max(0.0, level + (1 - LOSS) * x[1][:24].sum() - x[2][:24].sum()))
    return out


def size(days):
    return CAVERN if days == "cavern" else float(days) * 24 * NEED


def year(days, known=True):
    """EUR per year that the store saves. known: the plant knows all prices of the year, or only those of the day."""
    store = size(days)
    made, into, taken = plan(PRICE, store, store / 2, store / 2) if known else day_ahead(store)
    saved = bill(np.full(8760, NEED), np.zeros(8760), PRICE) - bill(made, into, PRICE)
    return {"t": store, "gwh": store * LOW / 1000, "turns": float(taken.sum() / store), "saved": saved, "left_per_kg": (saved - MACHINE) / store / 1000}


def dear_hours(hours=1000):
    """Smallest store for a customer with the same yearly amount, but only in the dearest hours of the year. The plant may run whenever it wants."""
    n = 8760
    use = np.zeros(n); use[np.argsort(-PRICE)[:hours]] = NEED * n / hours
    step = diags([np.ones(n), -np.ones(n - 1)], [0, -1]).tolil(); step[0, n - 1] = -1      # the year repeats
    r = linprog(np.r_[np.zeros(2 * n), 1], A_eq=hstack([-eye(n), step, np.zeros((n, 1))]).tocsr(), b_eq=-use, A_ub=hstack([0 * eye(n), eye(n), -np.ones((n, 1))]).tocsr(),
                b_ub=np.zeros(n), bounds=[(0, TOP)] * n + [(0, None)] * (n + 1), method="highs")
    if not r.success:
        raise RuntimeError(r.message)
    return {"t": float(r.x[-1]), "gwh": float(r.x[-1]) * LOW / 1000}


def two_weeks(store=500.0):
    p = PRICE[TWO_WEEKS]
    made, into, _ = plan(p, store, store / 2, store / 2)
    return bill(made, into, p) + 1e-3 * float(into.sum())


def results():
    sizes = (1, 3, 7, 30, "cavern")
    with ProcessPoolExecutor(4) as ex:
        dear = ex.submit(dear_hours)
        blind = {d: ex.submit(year, d, False) for d in sizes}
        known = {d: ex.submit(year, d) for d in sizes}
        return {"no_store_eur_kg": KWH * float(PRICE.mean()) / 1000, "plant_eur": MACHINE, "salt_eur_kg": SALT, "known": {str(d): f.result() for d, f in known.items()},
                "day_ahead": {str(d): f.result() for d, f in blind.items()}, "dear_hours": dear.result(), "two_weeks": two_weeks()}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Saving of a hydrogen store in EUR per year")
    a.add_argument("--days", type=float, help="size of the store in days of the steady need")
    a = a.parse_args()
    if a.days is None:
        out = results()
        (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    else:
        if a.days <= 0:
            raise SystemExit("days must be above 0")
        out = year(a.days)
    print(json.dumps(out, indent=1))
