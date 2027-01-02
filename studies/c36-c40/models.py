"""C36 to C40: five questions behind green hydrogen for industry, answered with small independent models.

The companies are named only to say where a question comes from. No affiliation, no endorsement, no company data beyond public facts.
Prices: Bundesnetzagentur, SMARD.de, CC BY 4.0. Wind over the North Sea (54.0 N, 6.5 E) and near Papenburg: ERA5 from Open-Meteo.com, CC BY 4.0.
All series cover the 8,760 hours of 2025. Every value marked BOUND is an assumption.
Run: python models.py (writes data/results.json) or python models.py --check
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def column(name, key):
    with (HERE / name).open(encoding="utf-8") as f:
        return np.array([float(r[key]) for r in csv.DictReader(f)])


PRICE = column("../prices_2025.csv", "price_eur_mwh")
LAND = column("../c11-c15/data/weather_2025.csv", "papenburg_wind_ms")   # m/s at 100 m
SEA = column("data/weather_2025_north_sea.csv", "wind_ms")
KWH = 54.0                                       # kWh of power per kg of hydrogen, as in C21
YEAR = 0.07 / (1 - 1.07**-20)                    # BOUND: 7 % interest, 20 years
PLANT = 2000.0 * (YEAR + 0.03)                   # BOUND: EUR per kW and year: 2,000 EUR per kW of electrolyzers, 3 % upkeep, as in C16
MONTH = np.repeat(np.arange(12), np.array([31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]) * 24)


def turbine(speed, hub, rated):
    """Output per MW. BOUND: simple power curve from 3 m/s to the rated speed, off above 25 m/s, height exponent 0.14, 12 % losses, as in C13."""
    v = speed * (hub / 100) ** 0.14
    return 0.88 * np.where((v < 3) | (v > 25), 0, np.minimum((v**3 - 27) / (rated**3 - 27), 1))


# C36 One large block or many small ones -------------------------------------------------------------------------------------------
SIZE, WIND_MW = 320.0, 500.0                     # MW of the plant (public); BOUND: MW of the wind farm
LOWEST = 0.25                                    # BOUND: smallest load of one block
WEST = WIND_MW * turbine(LAND, 120, 11)          # MW from wind farms near the coast


def blocks(n, supply=WEST, size=SIZE):
    """MW used in every hour if n equal blocks follow the wind and each block runs between its lowest and full load."""
    unit = size / n
    on = np.minimum(np.floor(supply / (LOWEST * unit) + 1e-9), n)
    return np.minimum(supply, on * unit)


def c36():
    could = float(np.minimum(WEST, SIZE).sum())
    out = {"wind_gwh": float(WEST.sum() / 1000), "blocks": {}}
    for n in (1, 2, 4, 8):
        x = blocks(n)
        run = x > 0
        out["blocks"][str(n)] = {"t": float(x.sum() / KWH), "stopped": int((~run).sum()), "stops": int((run[:-1] & ~run[1:]).sum()), "missed": float(1 - x.sum() / could)}
    out["repair"] = {str(n): float(1 - blocks(n - 1, size=SIZE * (n - 1) / n).sum() / blocks(n).sum()) if n > 1 else 1.0 for n in (1, 2, 4, 8)}   # lost share while one block is broken
    out["two_weeks"] = {str(n): float(blocks(n)[:336].sum()) for n in (1, 8)}
    return out


# C37 What the grid must pay for a reserve ------------------------------------------------------------------------------------------
HYDROGEN = 5.0                                   # BOUND: EUR per kg that the refinery pays
BLOCK = 4                                        # hours: reserve is sold in blocks of four hours (public)


def reserve(h2=HYDROGEN, price=PRICE):
    """EUR lost per MW and block if the plant must run (so that it can stop) or must stand still (so that it can start)."""
    worth = h2 * 1000 / KWH                      # EUR per MWh of power at which making hydrogen pays nothing
    gain = (worth - price).reshape(-1, BLOCK)
    return np.maximum(-gain, 0).sum(1), np.maximum(gain, 0).sum(1)


def c37():
    out = {}
    for h in (4.0, 5.0, 6.0):
        down, up = reserve(h)                    # can use less, can use more
        best = np.minimum(down, up)
        out[str(h)] = {"less": float(down.sum() / 8760), "more": float(up.sum() / 8760), "best": float(best.sum() / 8760), "free": float((best == 0).mean()), "worth": h * 1000 / KWH,
                       "hours": int((PRICE < h * 1000 / KWH).sum())}
    return {**out, "two_weeks": float(np.minimum(*reserve())[:84].sum()), "kwh_kg": 100 * 24000 / 44000}


# C38 Green by the month or by the hour -----------------------------------------------------------------------------------------------
ELY, TONNES = 100.0, 11000.0                     # MW and t per year (public)
NEED = TONNES * KWH                              # MWh of power per year
OFFSHORE = turbine(SEA, 110, 12.5)               # BOUND: hub and rated speed of an offshore turbine


def most(contract, rule):
    """MWh per year that count as green with a contract over so many MW of offshore wind."""
    w = contract * OFFSHORE
    if rule == "hour":
        return float(np.minimum(w, ELY).sum())
    return float(sum(min(w[MONTH == m].sum(), ELY * (MONTH == m).sum()) for m in range(12)))


def contract(rule, need=NEED):
    """MW of wind in the contract that are needed for the hydrogen of one year."""
    lo, hi = 0.0, 5000.0
    if most(hi, rule) < need:
        return None
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if most(mid, rule) < need else (lo, mid)
    return hi


def c38():
    month, hour = contract("month"), contract("hour")
    w = 200 * OFFSHORE[:336]
    order = np.sort(PRICE[:336])
    lim = np.minimum(w, ELY)
    k = np.argsort(PRICE[:336], kind="stable")
    take = np.diff(np.r_[0, np.minimum(np.cumsum(lim[k]), 15000.0)])
    return {"month": month, "hour": hour, "full": float(OFFSHORE.sum()), "need_gwh": NEED / 1000, "calm": int((OFFSHORE == 0).sum()),
            "t_same": most(month, "hour") / KWH, "sizes": list(range(0, 401, 25)), "by_hour": [most(float(c), "hour") / KWH for c in range(0, 401, 25)], "by_month": [most(float(c), "month") / KWH for c in range(0, 401, 25)],
            "most_hour": float((OFFSHORE > 0).sum() * ELY / KWH), "two_weeks": {"month": float(order[:150].sum() * ELY), "hour": float((take * PRICE[:336][k]).sum())}}


# C39 Liquid or compressed on the road ------------------------------------------------------------------------------------------------
LIQUID = 11.0                                    # kWh per kg to make hydrogen liquid. BOUND within 10 to 13, US Department of Energy
GAS_KWH = None                                   # kWh per kg to compress from 30 to 500 bar, see squeeze()
LOAD = {"liquid": 3500.0, "new": 1000.0, "old": 350.0}   # BOUND: kg per truck: liquid, compressed at 500 bar, compressed at 200 bar
ROAD = 2.5                                       # BOUND: EUR per km of truck with driver, paid there and back
DAY = 10000.0                                    # kg per day of the electrolyzer in Leuna (public)


def squeeze(low=30.0, high=500.0, stages=3, t=303.15):
    """kWh of power per kg of hydrogen. Three stages with cooling to 30 C. BOUND: 75 % efficiency, 95 % motor.

    Real gas through the density p = rho R T (1 + b p): b from tables of hydrogen at 30 C.
    """
    b, r, k = 5.7e-4, 4.1242, 1.41               # 1/bar, kJ/(kg K), ratio of the heat capacities
    total, p = 0.0, low
    ratio = (high / low) ** (1 / stages)
    for _ in range(stages):
        q = p * ratio
        ideal = k / (k - 1) * r * t * (ratio ** ((k - 1) / k) - 1)
        total += (ideal + b * r * t * (q - p)) / 0.75 / 0.95
        p = q
    return total / 3600


def liquefier(day):
    """Million of a liquefaction plant. 30 for 6,000 and 490 for 200,000 kg per day, for the liquefier alone (US Department of Energy, record 19001), a power law between. BOUND: 1 EUR for 1 USD."""
    return 30 * (day / 6000) ** (np.log(49 / 3) / np.log(200 / 6))


def c39():
    mean = float(PRICE.mean()) / 1000
    gas = squeeze()
    plant = {str(int(d)): float(liquefier(d) * 1e6 * (YEAR + 0.03) / (d * 365)) for d in (DAY, 50000.0)}
    press = 0.35                                 # BOUND: EUR per kg for the compressor and its upkeep
    out = {"gas_kwh": gas, "liquid_eur": {k: LIQUID * mean + v for k, v in plant.items()}, "gas_eur": gas * mean + press, "plant": plant, "share": LIQUID / 33.33, "power_eur": LIQUID * mean}

    def far(day, kind):
        return (out["liquid_eur"][day] - out["gas_eur"]) / (2 * ROAD * (1 / LOAD[kind] - 1 / LOAD["liquid"]))
    out["km"] = {"new": far("10000", "new"), "old": far("10000", "old"), "big_new": far("50000", "new"), "big_old": far("50000", "old")}
    out["way"] = list(range(0, 1001, 50))
    out["eur"] = {"liquid": [out["liquid_eur"]["10000"] + 2 * ROAD * x / LOAD["liquid"] for x in out["way"]], **{k: [out["gas_eur"] + 2 * ROAD * x / LOAD[k] for x in out["way"]] for k in ("new", "old")}}
    out["trucks"] = {k: DAY / v for k, v in LOAD.items()}
    return out


# C40 Oxygen or a larger plant ----------------------------------------------------------------------------------------------------------
NOW, LATER, YEARLY = 20.0, 30.0, 2900.0          # MW, MW in the plan, t of hydrogen per year (public)
OXYGEN = 31.998 / 2 / 2.016                      # kg per kg of hydrogen
AIR = 0.25                                       # BOUND: kWh per kg of oxygen from air, a typical value of large plants


def cheapest(mw, price=PRICE, need=YEARLY * KWH):
    """Mean price in EUR/MWh if the plant makes its hydrogen in the cheapest hours."""
    p = np.sort(price)
    use = np.diff(np.r_[0, np.minimum(np.cumsum(np.full(len(p), mw)), need)])
    return float((use * p).sum() / need)


def c40():
    a, b = cheapest(NOW), cheapest(LATER)
    return {"oxygen": OXYGEN, "oxygen_t": OXYGEN * YEARLY, "saved_kwh": OXYGEN * AIR, "price_now": a, "price_later": b, "power_now": a * KWH / 1000, "oxygen_eur": OXYGEN * AIR * a / 1000, "cheaper": (a - b) * KWH / 1000,
            "extra": (LATER - NOW) * 1000 * PLANT / (YEARLY * 1000), "hours_now": YEARLY * KWH / NOW, "hours_later": YEARLY * KWH / LATER, "ten": a * KWH / 1000 * 0.1 / OXYGEN * 1000,
            "fair": (a - b) * KWH / 1000 * YEARLY / (LATER - NOW) / (YEAR + 0.03), "two_weeks": float(np.sort(PRICE[:336])[:200].sum() * LATER * (1 - OXYGEN * AIR / KWH))}


def main(save=True):
    out = json.loads(json.dumps({f.__name__.upper(): f() for f in (c36, c37, c38, c39, c40)}, default=float))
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
