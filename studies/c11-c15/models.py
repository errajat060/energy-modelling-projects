"""C11 to C15: five questions behind public projects of car makers, a grid operator and an energy company, answered with small independent models.

The companies are named only to say where the question comes from. No affiliation, no endorsement, no company data beyond public facts.
Prices and generation: Bundesnetzagentur, SMARD.de, CC BY 4.0. Weather: ERA5 (Copernicus, ECMWF) through Open-Meteo.com, CC BY 4.0. All for the 8,760 hours of 2025.
Everything marked BOUND is an assumption. Run: python models.py   Compare with the saved results: python models.py --check
"""

import csv
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from scipy.optimize import brentq, linprog, minimize_scalar
from scipy.sparse import diags, eye, hstack

HERE = Path(__file__).parent


def table(path):
    rows = list(csv.DictReader(path.open()))
    return {
        k: np.array([float(r[k]) for r in rows]) for k in rows[0] if k != "time_utc"
    }


PRICE = table(HERE.parent / "prices_2025.csv")["price_eur_mwh"]
SKY, GEN = (
    table(HERE / "data" / "weather_2025.csv"),
    table(HERE / "data" / "generation_2025.csv"),
)
KWH = 54.0  # kWh per kg of hydrogen, as in C07: 54 MW for 1 t per hour (public)
CO2_MWH = 56.1 * 3.6 / 1000  # t CO2 per MWh of natural gas, IPCC
GREY = 44.5 * CO2_MWH  # kg CO2 per kg of hydrogen from natural gas, as in C07
RATE, LIFE, UPKEEP = (
    0.07,
    20,
    0.03,
)  # BOUND: interest, years and upkeep per year, as in C05
PLANT, BOILER, PV = (
    2000.0,
    150.0,
    700.0,
)  # EUR per kW: electrolyzer as in C05 (IEA); BOUND: electric boiler and solar field
LOAD_DAY = 0.15  # BOUND: demand in the south of Italy is 15 % higher from 8 to 20 h and 15 % lower at night


def yearly(eur, upkeep=UPKEEP):
    """EUR per year for one EUR spent, times eur."""
    return eur * (RATE / (1 - (1 + RATE) ** -LIFE) + upkeep)


def wind(speed, hub, rated):
    """Output per MW. BOUND: simple power curve from 3 m/s to the rated speed, off above 25 m/s, height exponent 0.14, 12 % losses."""
    v = speed * (hub / 100) ** 0.14
    return 0.88 * np.where(
        (v < 3) | (v > 25), 0, np.minimum((v**3 - 27) / (rated**3 - 27), 1)
    )


def solar(sun, temp):
    """Output per MW of panels, 30 degrees to the south. BOUND: 14 % losses, 0.4 % less per degree above 25 C."""
    return np.maximum(0.86 * sun / 1000 * (1 - 0.004 * (temp + 0.03 * sun - 25)), 0)


# C11 Heat or hydrogen ----------------------------------------------------------------------------------------------------
GAS, CO2 = (
    35.0,
    80.0,
)  # BOUND: EUR per MWh of gas and EUR per t of CO2, as in C06 and C07
E_HEAT, G_HEAT = 0.99, 0.92  # BOUND: efficiency of the electric and of the gas boiler


def heat_value(gas=GAS, co2=CO2):
    """EUR that 1 MWh of power is worth as heat: gas and CO2 that a gas boiler no longer needs."""
    return E_HEAT / G_HEAT * (gas + CO2_MWH * co2)


def earn(value, fee, price=PRICE):
    """EUR per MW and year if the machine runs whenever the power is worth more than it costs."""
    return float(np.maximum(value - price - fee, 0).sum())


def h2_needed(fee, gas=GAS, co2=CO2):
    """EUR per kg of hydrogen at which 1 MW of electrolyzers earns as much as 1 MW of electric boiler, with the plants paid."""
    boiler = earn(heat_value(gas, co2), fee) - yearly(BOILER * 1000)
    return float(
        brentq(
            lambda h: earn(h * 1000 / KWH, fee) - yearly(PLANT * 1000) - boiler, 0.1, 60
        )
    )


def site(h2, line, boiler, plant, price, fee=0.0):
    """EUR for a site that shares line MW between an electric boiler and electrolyzers. The better use goes first in every hour."""
    uses = sorted([(heat_value(), boiler), (h2 * 1000 / KWH, plant)], reverse=True)
    total = 0.0
    for p in price + fee:
        left = line
        for value, size in uses:
            x = min(left, size) if value > p else 0.0
            total += x * (value - p)
            left -= x
    return total


def c11():
    v = heat_value()
    return {
        "heat_value": v,
        "same_running": v * KWH / 1000,
        "hours": {str(f): int((PRICE + f < v).sum()) for f in (0, 20, 40)},
        "h2_needed": {str(f): h2_needed(f) for f in (0, 20, 40)},
        "boiler_profit": {
            str(f): earn(v, f) - yearly(BOILER * 1000) for f in (0, 20, 40)
        },
        "gas": {str(g): h2_needed(20, g) for g in (25, 50)},
        "co2_heat": E_HEAT / G_HEAT * CO2_MWH * 1000,
        "co2_h2": GREY * 1000 / KWH,
    }


# C12 A buffer for forklifts ------------------------------------------------------------------------------------------------
FLEET, KG_DAY = (
    230,
    25 / 17,
)  # vehicles (public, BMW); kg per vehicle and day: 17 trucks use 25 kg (trade press)
STATION = (
    KWH + 3.1
)  # kWh per kg with compression, average of test stations, US Department of Energy
FACTOR = {
    "lignite_mwh": 1119.0,
    "hard_coal_mwh": 860.0,
    "gas_mwh": 394.0,
    "other_fossil_mwh": 860.0,
}  # g per kWh, Umweltbundesamt 2026; BOUND: other fossil fuels like hard coal
GRID = sum(GEN[k] * f for k, f in FACTOR.items()) / sum(
    GEN.values()
)  # g CO2 per kWh in every hour, without imports


def fills(hours=8760):
    """kg per hour. BOUND: two shifts on working days from 6 to 22 h, three times as many fills when a shift starts or ends. Hour 0 is midnight in Germany, 1 January 2025 was a Wednesday."""
    h = np.arange(hours)
    day = (h // 24 + 2) % 7
    clock = h % 24
    weight = np.where((clock >= 6) & (clock < 22), 1.0, 0) + 2.0 * np.isin(
        clock, (6, 13, 14, 21)
    )
    return (
        FLEET * KG_DAY * np.where(day < 5, weight, 0) / 24.0
    )  # the weights of one day add up to 24


def buffer(rate, use):
    """Smallest store in kg for a plant that can make rate kg per hour, if the week repeats."""
    short = top = 0.0
    for u in np.r_[use, use]:
        short = max(0.0, short + u - rate)
        top = max(top, short)
    return top


WEEK = fills()[120:288]  # Monday to Sunday


def peak(store):
    """Smallest plant in MW for a store in kg."""
    if store == 0:
        return float(WEEK.max() * STATION / 1000)
    return float(
        brentq(lambda r: buffer(r, WEEK) - store, WEEK.mean() * (1 + 1e-9), WEEK.max())
        * STATION
        / 1000
    )


def plan(goal, store, mw, use):
    """Cheapest or cleanest hours for the plant. Start and end with a half full store. Returns kg per hour."""
    n = len(use)
    step = diags(
        [np.ones(n), -np.ones(n - 1)], [0, -1]
    )  # store(t) - store(t-1) = made - used
    rhs = -use.copy()
    rhs[0] += store / 2
    bounds = (
        [(0, mw * 1000 / STATION)] * n
        + [(0, store)] * (n - 1)
        + [(store / 2, store / 2)]
    )
    r = linprog(
        np.r_[goal, np.zeros(n)],
        A_eq=hstack([-eye(n), step]).tocsr(),
        b_eq=rhs,
        bounds=bounds,
        method="highs",
    )
    assert r.success, r.message
    return r.x[:n]


def c12():
    use = fills()
    mean = WEEK.mean()
    mw, store = (
        2 * mean * STATION / 1000,
        300.0,
    )  # BOUND: plant twice as large as the mean demand, store for 300 kg
    out = {
        "kg_day": FLEET * KG_DAY,
        "mean_mw": mean * STATION / 1000,
        "peak": {str(s): peak(s) for s in (0, 50, 100, 200, 400)},
        "grid_mean": float(
            sum(GEN[k] @ np.full(8760, f) for k, f in FACTOR.items())
            / sum(x.sum() for x in GEN.values())
        ),
        "grid_low": float(np.percentile(GRID, 5)),
        "grid_high": float(np.percentile(GRID, 95)),
        "mw": mw,
        "grey": GREY,
    }
    runs = {
        "fixed": use,
        "cheap": plan(PRICE + 1e-3 * GRID, store, mw, use),
        "clean": plan(GRID + 1e-3 * PRICE, store, mw, use),
    }
    out["run"] = {
        k: {
            "co2": float(x @ GRID / x.sum() * STATION / 1000),
            "power": float(x @ PRICE / x.sum() * STATION / 1000),
        }
        for k, x in runs.items()
    }
    out["by_mean"] = out["grid_mean"] * STATION / 1000
    return out


# C13 Wind power hour by hour ------------------------------------------------------------------------------------------------
FARM, HUB = 140.0, 164.0  # MW and metres, public
ROUND, LONG = (
    0.88,
    4,
)  # BOUND: share of the power that a battery gives back; hours to fill or empty it
CELL = 110.0  # BOUND: EUR per kWh, 125 US dollars in October 2025 after Ember


def battery(power, load, size):
    """Battery on the surplus only. size in MWh. Returns MWh taken from the battery in every hour and its level. Filling early is never worse here."""
    level, out, levels = 0.0, np.zeros(len(power)), np.zeros(len(power))
    for t, gap in enumerate(power - load):
        if gap > 0:
            level += min(gap, size / LONG, (size - level) / ROUND) * ROUND
        else:
            out[t] = min(-gap, size / LONG, level)
            level -= out[t]
        levels[t] = level
    return out, levels


def c13():
    w = FARM * wind(SKY["papenburg_wind_ms"], HUB, 11.0)
    load = w.mean()
    direct = np.minimum(w, load).sum()
    need = load * 8760
    extra = w > load
    sold = float(((w - load) * PRICE)[extra].sum() / (w - load)[extra].sum())
    out = {
        "load": float(load),
        "hours": float(w.sum() / FARM),
        "direct": float(direct / need),
        "sold": sold,
        "surplus_gwh": float((w - load)[extra].sum() / 1000),
        "size": {},
    }
    for h in (2, 4, 8, 12, 24, 48):
        got = battery(w, load, h * load)[0].sum()
        cost = yearly(CELL * 1000 * h * load, 0.015)
        out["size"][str(h)] = {
            "mwh": float(h * load),
            "match": float((direct + got) / need),
            "cycles": float(got / (h * load)),
            "lost": float(cost / got),
            "selling": float(cost / got + sold / ROUND),
        }
    out["half_cost"] = float(
        yearly(CELL * 500 * 4 * load, 0.015) / battery(w, load, 4 * load)[0].sum()
    )
    return out


# C14 Electrolyzers on the right side of a full line ------------------------------------------------------------------------------
WIND_S, SUN_S = (
    3106.6 + 1496.3 + 406.9,
    3312.7 + 503.6 + 206.0,
)  # MW in Puglia, Basilicata and Molise at the end of 2023, Terna
NEED_S = (17809 + 3107 + 1411) / 8.76  # MW on average in the three regions, Terna
# full hours of wind and solar power in the three regions in 2023: GWh by GW, Terna
HOURS_S = (6463.7 + 3239.1 + 769.8) * 1000 / WIND_S
SUN_HOURS_S = (4193.3 + 573.0 + 232.9) * 1000 / SUN_S
OLD = 12.0  # BOUND: m/s at which the mostly older turbines reach full power
LINE, MORE = (
    4000.0,
    600.0,
)  # MW from the zone South to Centre-South for 2028; planned increase with a new link, Terna


def site_factor():
    """Wind farms stand on windier hills than the grid point of the weather data. Factor on the speed that gives the real full hours."""
    return float(
        brentq(
            lambda k: wind(k * SKY["foggia_wind_ms"], 100, OLD).sum() - HOURS_S, 1, 2
        )
    )


SITE = site_factor()
ROOFS = SUN_HOURS_S / solar(SKY["foggia_sun_wm2"], SKY["foggia_temp_c"]).sum()  # many panels are on roofs and face other directions


def south(growth):
    """MW of wind and solar power in every hour, and the demand."""
    day = np.arange(8760) % 24
    need = NEED_S * np.where((day >= 8) & (day < 20), 1 + LOAD_DAY, 1 - LOAD_DAY)
    return growth * (
        WIND_S * wind(SITE * SKY["foggia_wind_ms"], 100, OLD)
        + ROOFS * SUN_S * solar(SKY["foggia_sun_wm2"], SKY["foggia_temp_c"])
    ), need


def stuck(growth, line=LINE, scale=1.0):
    """MW that neither the region nor the line can take."""
    made, need = south(growth)
    return np.maximum(made - scale * need - line, 0)


def c14():
    out = {"wind": WIND_S, "sun": SUN_S, "need": NEED_S, "growth": {}}
    for g in (1.0, 2.0, 2.5, 3.0, 4.0):
        s = stuck(g)
        hours = float(np.minimum(s, 500).sum() / 500)
        out["growth"][str(g)] = {
            "gw": g * (WIND_S + SUN_S) / 1000,
            "twh": float(s.sum() / 1e6),
            "hours_lost": int((s > 0).sum()),
            "hours": hours,
            "line_twh": float(stuck(g, LINE + MORE).sum() / 1e6),
            "eur_kg": yearly(PLANT) * KWH / hours if hours > 200 else None,
        }
    s = stuck(3.0)
    out["size"] = {
        str(mw): float(np.minimum(s, mw).sum() / mw) for mw in (250, 500, 1000, 2000)
    }
    out["demand"] = {
        str(x): float(np.minimum(stuck(3.0, scale=x), 500).sum() / 500)
        for x in (0.8, 1.2)
    }
    out["for_2000"] = float(
        brentq(lambda g: np.minimum(stuck(g), 500).sum() / 500 - 2000, 1, 12)
    )
    return out


# C15 Full hours against plant costs --------------------------------------------------------------------------------------------
DENSITY = 0.08988  # kg per normal cubic metre
PLAN_MW, PLAN_M3, PLAN_PV = (
    160.0,
    260e6,
    380 / 220,
)  # MW and m3 per year, public, Brindisi and Taranto; MW of solar per MW of electrolyzers in the first plan for three sites, public
GRID_POWER = (
    80.0  # BOUND: EUR per MWh of renewable power from the grid with all fees, as in C05
)


def sun_plant(ratio, full=0.0):
    """ratio: MW of panels per MW of electrolyzers. full: full hours per year reached with bought power, 0 for none. Returns hours and EUR per kg."""
    own = float(
        np.minimum(
            ratio * solar(SKY["brindisi_sun_wm2"], SKY["brindisi_temp_c"]), 1
        ).sum()
    )
    hours = max(own, full)
    return {
        "own": own,
        "hours": hours,
        "eur_kg": (
            yearly(PLANT * 1000)
            + yearly(PV * 1000 * ratio, 0.015)
            + (hours - own) * GRID_POWER
        )
        * KWH
        / 1000
        / hours,
    }


def c15():
    need = (
        PLAN_M3 * DENSITY * KWH / 1000 / PLAN_MW
    )  # full hours that the published amount needs
    best = minimize_scalar(
        lambda r: sun_plant(r)["eur_kg"],
        bounds=(1, 6),
        method="bounded",
        options={"xatol": 1e-9},
    ).x
    return {
        "target_t": PLAN_M3 * DENSITY / 1000,
        "need_hours": need,
        "sun_hours": float(
            solar(SKY["brindisi_sun_wm2"], SKY["brindisi_temp_c"]).sum()
        ),
        "plan_ratio": PLAN_PV,
        "best": float(best),
        "ratio": {
            k: sun_plant(r)
            for k, r in (("1", 1.0), ("plan", PLAN_PV), ("best", best), ("4", 4.0))
        },
        "bought": sun_plant(PLAN_PV, need),
        "only_bought": (yearly(PLANT * 1000) + need * GRID_POWER) * KWH / 1000 / need,
        "capex": {
            str(c): c
            / PLANT
            * yearly(PLANT * 1000)
            * KWH
            / 1000
            / sun_plant(PLAN_PV)["own"]
            + yearly(PV * 1000 * PLAN_PV, 0.015)
            * KWH
            / 1000
            / sun_plant(PLAN_PV)["own"]
            for c in (1000.0, 1500.0)
        },
    }


def main(save=True):
    with ProcessPoolExecutor(3) as ex:
        jobs = {f.__name__.upper(): ex.submit(f) for f in (c11, c12, c13, c14, c15)}
        out = {k: f.result() for k, f in jobs.items()}
    out = json.loads(json.dumps(out, default=float))
    if save:
        (HERE / "data" / "results.json").write_text(json.dumps(out, indent=1) + "\n")
    return out


def numbers(x, path=""):
    for k, v in x.items() if isinstance(x, dict) else enumerate(x):
        if isinstance(v, (dict, list)):
            yield from numbers(v, f"{path}/{k}")
        elif isinstance(v, (int, float)):
            yield f"{path}/{k}", v


if __name__ == "__main__":
    if "--check" in sys.argv:
        old, new = (
            dict(numbers(json.loads((HERE / "data" / "results.json").read_text()))),
            dict(numbers(main(save=False))),
        )
        bad = [k for k in old if abs(new[k] - old[k]) > 1e-5 * max(1, abs(old[k]))]
        print(f"{len(old)} numbers compared, {len(bad)} differ", *bad)
        sys.exit(bool(bad) or old.keys() != new.keys())
    json.dump(main(), sys.stdout, indent=1)
