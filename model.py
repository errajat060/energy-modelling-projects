"""How many hours ahead must a small hydrogen plant look?

A solar plant, a battery, an electrolyzer and a hydrogen tank serve a customer who takes the same
amount of hydrogen every hour. Each hour the plant plans the next H hours, carries out only the
first hour and plans again (rolling horizon). All energies are in kWh, hydrogen in kg, money in EUR.
"""
import csv
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

HERE = Path(__file__).resolve().parent


@dataclass(frozen=True)
class Plant:
    solar_kw: float = 800          # own assumption
    electrolyzer_kw: float = 500   # own assumption
    kwh_per_kg: float = 52         # own assumption, whole system
    demand_kg_h: float = 5         # own assumption
    tank_kg: float = 120           # own assumption, one day of demand
    battery_kwh: float = 500       # own assumption
    battery_kw: float = 250        # own assumption
    efficiency: float = 0.95       # own assumption, each way
    fee_eur_mwh: float = 60        # own assumption, grid fees and taxes on bought power
    start_share: float = 0.5       # own assumption, battery and tank half full at the start


NAMES = ("buy", "sell", "electrolyzer", "charge", "discharge", "battery", "solar", "tank")


def read_data(path=HERE / "data" / "smard_2025_hourly.csv"):
    """Hourly price in EUR/MWh and solar output as a share of the highest hour of the year."""
    with open(path, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    price = np.array([float(r["price_eur_mwh"]) for r in rows])
    solar = np.array([float(r["solar_mwh"]) for r in rows])
    return price, solar / solar.max()


def matrices(plant, n):
    """Rows for the battery, the tank and the power balance, and the limits of every variable, for n hours.

    Only solar power can stay unused. Without this rule the model would buy power without limit
    in hours with a price below minus the fee and throw it away.
    """
    t = np.arange(n)
    col = {name: k * n + t for k, name in enumerate(NAMES)}
    e = plant.efficiency
    eq = [(t, col["battery"], 1), (t[1:], col["battery"][:-1], -1), (t, col["charge"], -e), (t, col["discharge"], 1 / e),
          (n + t, col["tank"], 1), (n + t[1:], col["tank"][:-1], -1), (n + t, col["electrolyzer"], -1 / plant.kwh_per_kg),
          (2 * n + t, col["buy"], 1), (2 * n + t, col["solar"], 1), (2 * n + t, col["discharge"], 1),
          (2 * n + t, col["electrolyzer"], -1), (2 * n + t, col["charge"], -1), (2 * n + t, col["sell"], -1)]
    r = np.concatenate([p[0] for p in eq])
    c = np.concatenate([p[1] for p in eq])
    v = np.concatenate([np.full(len(p[0]), float(p[2])) for p in eq])
    top = [np.inf, np.inf, plant.electrolyzer_kw, plant.battery_kw, plant.battery_kw, plant.battery_kwh, plant.solar_kw, plant.tank_kg]
    bounds = np.column_stack([np.zeros(len(NAMES) * n), np.repeat(top, n)])
    return coo_matrix((v, (r, c)), shape=(3 * n, len(NAMES) * n)).tocsr(), bounds


def plan(plant, price, solar, battery, tank, value_eur_kg=0.0, prepared=None):
    """Cheapest plan for the given hours. Hydrogen left at the end is worth value_eur_kg."""
    n = len(price)
    a_eq, bounds = prepared or matrices(plant, n)
    bounds = bounds.copy()
    s = NAMES.index("solar") * n
    bounds[s:s + n, 1] = solar * plant.solar_kw
    b_eq = np.zeros(3 * n)
    b_eq[0] = battery
    b_eq[n:2 * n] = -plant.demand_kg_h
    b_eq[n] += tank
    cost = np.zeros(len(NAMES) * n)
    cost[:n] = (price + plant.fee_eur_mwh) / 1000
    cost[n:2 * n] = -price / 1000
    cost[-1] = -value_eur_kg
    r = linprog(cost, A_eq=a_eq, b_eq=b_eq, bounds=bounds, method="highs")
    if r.status != 0:
        raise RuntimeError(r.message)
    return dict(zip(NAMES, r.x.reshape(len(NAMES), n)))


def money(plant, price, result):
    """Cost of bought power minus income from sold power, for every hour."""
    return result["buy"] * (price + plant.fee_eur_mwh) / 1000 - result["sell"] * price / 1000


def perfect(plant, price, solar, value_eur_kg=0.0):
    """The whole period planned at once. No real plant can do this; it is the lower limit."""
    return plan(plant, price, solar, plant.start_share * plant.battery_kwh, plant.start_share * plant.tank_kg, value_eur_kg)


def rolling(plant, price, solar, horizon, value_eur_kg=0.0):
    """Plan `horizon` hours, keep the first one, move on by one hour."""
    n = len(price)
    battery, tank = plant.start_share * plant.battery_kwh, plant.start_share * plant.tank_kg
    out = {name: np.zeros(n) for name in NAMES}
    prepared = matrices(plant, horizon)
    for t in range(n):
        h = min(horizon, n - t)
        p = plan(plant, price[t:t + h], solar[t:t + h], battery, tank, value_eur_kg, prepared if h == horizon else None)
        for name in NAMES:
            out[name][t] = p[name][0]
        battery, tank = max(0.0, out["battery"][t]), max(0.0, out["tank"][t])
    return out
