"""C31 to C35: five questions about places where energy is handed over, answered with small independent models.

The companies are named only to say where a question comes from. No affiliation, no endorsement, no company data.
Prices: Bundesnetzagentur, SMARD.de, CC BY 4.0. Wind near Cottbus: ERA5 from Open-Meteo.com, CC BY 4.0. Both for the 8,760 hours of 2025.
Every value marked BOUND is an assumption. Run: python models.py (writes data/results.json) or python models.py --check
"""
import csv
import json
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def column(name, key):
    with (HERE / name).open(encoding="utf-8") as f:
        return np.array([float(r[key]) for r in csv.DictReader(f)])


PRICE = column("../prices_2025.csv", "price_eur_mwh")
WIND = column("../c26-c30/data/weather_2025_cottbus.csv", "wind_ms")   # m/s at 100 m
LOW, HIGH = 33.33, 39.4                          # kWh per kg of hydrogen, lower and upper heating value
KWH = 54.0                                       # kWh of power per kg of hydrogen, as in C21
CO2_MWH = 56.1 * 3.6 / 1000                      # t CO2 per MWh of natural gas, IPCC
GAS_ALL = 35.0 + CO2_MWH * 80.0                  # BOUND: EUR per MWh of gas with its CO2: gas 35 EUR/MWh, CO2 80 EUR/t, as in C21
YEAR = 0.07 / (1 - 1.07**-20)                    # BOUND: 7 % interest, 20 years
MACHINE, UPKEEP = 2000.0, 0.03                   # BOUND: EUR per kW of electrolyzers and upkeep per year, as in C16

# C31 A cheaper connection in the right place ------------------------------------------------------------------------------------
REBATE = (60e6 - 12e6) / 600e3                   # EUR per kW: 600 MW pay about 60 million EUR, or 12 million in the cheapest step (Bundesnetzagentur)
RUN = 4000                                       # BOUND: full hours per year that the customer needs
FEE = 25.0                                       # EUR per kWh/h and year at the entry and again at the exit of the hydrogen network (Bundesnetzagentur), as in C17


def power(free, run=RUN, price=PRICE, air=WIND):
    """EUR per MWh of power in the cheapest hours, if power costs nothing in the windiest hours. Negative prices stay as they are."""
    p = price.copy()
    windy = np.argsort(-air, kind="stable")[:free]
    p[windy] = np.minimum(p[windy], 0)
    return float(np.sort(p)[:run].mean())


def c31():
    none = power(0)
    gain = {str(h): (none - power(h)) * KWH / 1000 for h in (250, 500, 1000, 2000)}
    way = 2 * FEE * HIGH / RUN
    bonus = REBATE * YEAR * KWH / RUN
    enough = next((h for h in range(0, 8760, 5) if (none - power(h)) * KWH / 1000 + bonus >= way), None)
    windy = np.argsort(-WIND, kind="stable")[:500]
    return {"rebate": REBATE, "bonus": bonus, "way": way, "gain": gain, "enough": enough, "power": none, "windy_price": float(PRICE[windy].mean()), "mean_price": float(PRICE.mean()),
            "two_weeks": float(np.sort(PRICE[:336])[:150].sum())}


# C32 Steam from a methanol reactor ------------------------------------------------------------------------------------------------
H2, WATER, METHANOL = 2.016, 18.015, 32.042      # kg per kmol
HEAT = 49.5                                      # MJ per kmol of methanol from CO2 and hydrogen, released in the reactor (textbook value, gases)
STEAM = 2745.9 - 84.0                            # kJ per kg: saturated steam of 150 C from water of 20 C (steam tables)
HOT = 40.0                                       # BOUND: kWh of power per kg of hydrogen in a high-temperature electrolyzer that gets steam from outside
BOILER = 0.92                                    # BOUND: efficiency of a gas boiler


def c32():
    h2 = 3 * H2 / METHANOL                       # t per t of methanol
    need = h2 * WATER / H2 * STEAM / 3600        # MWh of heat per t of methanol
    heat = HEAT / METHANOL / 3.6                 # the same unit
    steam = GAS_ALL / BOILER

    def cost(p, kwh, bought):
        return h2 * kwh * p + bought * steam
    mean = float(PRICE.mean())
    out = {"h2": h2, "need": need, "heat": heat, "share": heat / need, "steam_price": steam, "power_cold": h2 * KWH, "power_hot": h2 * HOT,
           "cost": {"cold": cost(mean, KWH, 0), "hot": cost(mean, HOT, need), "both": cost(mean, HOT, need - heat)}}
    out["fee"] = {"cold": 20 * h2 * KWH, "hot": 20 * h2 * HOT}      # EUR per t for 20 EUR/MWh of fees
    out["even"] = (need - heat) * steam / (h2 * (KWH - HOT))         # EUR/MWh of power below which the steam costs more than the saved power
    return out


# C33 Late ships and one tank --------------------------------------------------------------------------------------------------------
FLOW = 600000 / 365                              # t of ammonia per day (public)
SHIP = 30000.0                                   # BOUND: t per ship
AMMONIA = 5.167                                  # MWh per t, lower heating value


def tank(late, ship=SHIP):
    """Smallest tank in t. Any ship can be up to late days behind its plan. Worst case: the stock lasts until a late ship, and the next ship is on time."""
    return ship + FLOW * late


def levels(late, ship=SHIP, which=3, days=100, step=0.25):
    """Level of the tank if only one ship is late. It starts with the reserve and the first ship."""
    gap = ship / FLOW
    times = np.arange(0, days + step / 2, step)
    come = np.array([k * gap + (late if k == which else 0) for k in range(int(days / gap) + 2)])
    return times, FLOW * late + ship * (times[:, None] >= come - 1e-9).sum(1) - FLOW * times


def c33():
    t7 = tank(7)
    times, v = levels(10)
    on_time = levels(10, which=-1)[1]                # the same reserve, but every ship is on time
    return {"flow": FLOW, "ships": 600000 / SHIP, "gap": SHIP / FLOW, "tank": {str(d): tank(d) for d in (0, 7, 14)}, "small": {str(d): tank(d, 15000.0) for d in (7, 14)},
            "gwh": t7 * AMMONIA / 1000, "lost": tank(SHIP / FLOW), "days": [float(x) for x in times[::2]], "late": [round(float(x), 1) for x in v[::2]], "plan": [round(float(x), 1) for x in on_time[::2]], "low10": float(v.min()), "high10": float(v.max())}


# C34 Two per cent of hydrogen at the border -----------------------------------------------------------------------------------------
BORDER = 5000.0                                  # BOUND: MW of natural gas through one border point, the same in every hour
H2_L, GAS_L = 10.8, 35.9                         # MJ per cubic metre, lower heating value of hydrogen and of methane
H2_H, GAS_H = 12.75, 39.82                       # upper heating value
H2_D, GAS_D = 0.0695, 0.5548                     # density compared with air


def share(v):
    """Share of the energy that comes from hydrogen if v of the volume is hydrogen."""
    return v * H2_L / (v * H2_L + (1 - v) * GAS_L)


def c34():
    v = 0.02
    h2 = BORDER * share(v)                       # MW of hydrogen, lower heating value
    size = h2 / LOW * KWH                        # MW of electrolyzers
    worth = GAS_ALL * LOW / KWH                  # EUR per MWh of power that hydrogen is worth if it only replaces gas and CO2
    gain = np.maximum(worth - PRICE, 0)
    fixed = MACHINE * (YEAR + UPKEEP)
    less = 1 - (v * H2_H + (1 - v) * GAS_H) / GAS_H
    index = ((v * H2_H + (1 - v) * GAS_H) / math.sqrt(v * H2_D + (1 - v) * GAS_D)) / (GAS_H / math.sqrt(GAS_D))
    return {"share": share(v), "h2_mw": h2, "size": size, "worth": worth, "kg": GAS_ALL * LOW / 1000, "hours": int((PRICE < worth).sum()), "earned": float(gain.sum() / 1000), "fixed": fixed,
            "t": float((PRICE < worth).sum() * size * 1000 / KWH / 1000), "less": less, "wobbe": 1 - index, "bill": BORDER * 8.76 * 35 / 1000, "wrong": BORDER * 8.76 * 35 / 1000 * less,
            "shares": {str(x): share(x) for x in (.02, .05, .1, .2)}, "need_price": float(max_worth(fixed))}


def max_worth(fixed):
    """EUR per kg of hydrogen at which the electrolyzer pays for itself, with the prices of 2025."""
    lo, hi = 0.0, 1000.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if np.maximum(mid - PRICE, 0).sum() / 1000 < fixed else (lo, mid)
    return hi * KWH / 1000


# C35 Trucks at a hydrogen station ------------------------------------------------------------------------------------------------------
DAY, FILL = 2000.0, 40.0                         # kg per day of one planned station on the A22 (public); BOUND: kg per truck
TIME = 20.0                                      # BOUND: minutes per truck at the dispenser, on average
SHAPE = np.array([1] * 6 + [12] * 3 + [2] * 7 + [12] * 3 + [2] * 3 + [1] * 2) / 100   # BOUND: share of the trucks in every hour, two rush times


def wait(per_hour, places):
    """Mean minutes in the queue and chance to wait (Erlang C). Trucks come at random, filling times vary at random."""
    a = per_hour * TIME / 60
    if a >= places:
        return None, 1.0
    b = a**places / math.factorial(places) * places / (places - a)
    p = b / (sum(a**k / math.factorial(k) for k in range(places)) + b)
    return p / (places * 60 / TIME - per_hour) * 60, p


def buffer(shape=SHAPE):
    """Smallest store in kg if hydrogen arrives evenly all day, and its level at the start of every hour."""
    level = np.r_[0, np.cumsum(DAY / 24 - DAY * shape)]
    return float(level.max() - level.min()), level - level.min()


def c35():
    trucks = DAY / FILL
    rush = trucks * SHAPE.max()
    size, level = buffer()
    even = buffer(np.r_[np.zeros(6), np.ones(12), np.zeros(6)] / 12)[0]
    w = {str(c): wait(rush, c) for c in (3, 4, 5)}
    two = wait(rush / 2, 2)
    return {"trucks": trucks, "rush": rush, "wait": {k: v[0] for k, v in w.items()}, "chance": {k: v[1] for k, v in w.items()}, "two": two[0], "two_chance": two[1], "buffer": size, "day_only": even,
            "level": [float(x) for x in level]}


def main(save=True):
    out = json.loads(json.dumps({f.__name__.upper(): f() for f in (c31, c32, c33, c34, c35)}, default=float))
    if save:
        (HERE / "data" / "results.json").write_text(json.dumps(out, indent=1) + "\n")
    return out


def numbers(x, path=""):
    for k, v in x.items() if isinstance(x, dict) else enumerate(x):
        if isinstance(v, (dict, list)):
            yield from numbers(v, f"{path}/{k}")
        else:
            yield f"{path}/{k}", v


if __name__ == "__main__":
    if "--check" in sys.argv:
        old, new = dict(numbers(json.loads((HERE / "data" / "results.json").read_text()))), dict(numbers(main(save=False)))
        bad = [k for k in old if k not in new or abs(new[k] - old[k]) > 1e-5 * max(1, abs(old[k]))]
        print(f"{len(old)} numbers compared, {len(bad)} differ", *bad)
        sys.exit(bool(bad) or old.keys() != new.keys())
    json.dump(main(), sys.stdout, indent=1)
