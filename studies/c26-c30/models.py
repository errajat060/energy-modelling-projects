"""C26 to C30: five questions about the energy change in Lusatia, answered with small independent models.

The companies are named only to say where a question comes from. No affiliation, no endorsement, no company data.
Prices: Bundesnetzagentur, SMARD.de, CC BY 4.0. Weather of Cottbus: ERA5 from Open-Meteo.com, CC BY 4.0.
Every value marked BOUND is an assumption. Run: python models.py (writes data/results.json) or python models.py --check
"""

import csv
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import block_array, csr_array, eye_array

HERE = Path(__file__).resolve().parent


def column(name, key):
    with (HERE / name).open(encoding="utf-8") as f:
        return np.array([float(r[key]) for r in csv.DictReader(f)])


def wind(speed, hub=120.0, rated=11.0):
    """Output per MW. BOUND: simple power curve, height exponent 0.14, 12 % losses, as in C24."""
    v = speed * (hub / 100) ** 0.14
    return 0.88 * np.where((v < 3) | (v > 25), 0, np.minimum((v**3 - 27) / (rated**3 - 27), 1))


def solar(sun, temp):
    """Output per MW of panels. BOUND: 14 % losses, 0.4 % less per degree above 25 C, as in C24."""
    return np.maximum(0.86 * sun / 1000 * (1 - 0.004 * (temp + 0.03 * sun - 25)), 0)


PRICE = column("../prices_2025.csv", "price_eur_mwh")
LHV = 33.33  # kWh per kg of hydrogen
KWH = 54.0  # kWh of power per kg of hydrogen, as in C21
CO2_MWH = 56.1 * 3.6 / 1000  # t CO2 per MWh of natural gas, IPCC
GAS_ALL = 35.0 + CO2_MWH * 80.0  # EUR per MWh of gas with its CO2. BOUND: gas 35 EUR/MWh, CO2 80 EUR/t, as in C21

WIND, TEMP, SUN = (
    column("data/weather_2025_cottbus.csv", k) for k in ("wind_ms", "temp_c", "sun_wm2")
)
AIR, LIGHT = wind(WIND), solar(SUN, TEMP)  # output per MW
H = len(PRICE)
EFF = 0.90  # BOUND: a battery gives back 90 % of what it takes


def before(n):
    """Matrix that picks the hour before. The first hour follows the last one, so no energy comes for free."""
    return csr_array((np.ones(n), (np.arange(n), (np.arange(n) - 1) % n)), shape=(n, n))


def solve(cost, **rest):
    r = linprog(cost, method="highs", **rest)
    assert r.success, r.message
    return r


# C26 How much backup does a steady need take on wind and sun? --------------------------------------------------------
NEED, BAT_H = (
    100.0,
    4.0,
)  # BOUND: MW needed in every hour, battery with 100 MW for 4 hours
TURBINE = 0.58  # BOUND: share of the fuel that a combined cycle plant turns into power


def made(times):
    """MW from wind and sun, half of the energy each. times: energy per year over the need per year."""
    return times * NEED * (0.5 * AIR / AIR.mean() + 0.5 * LIGHT / LIGHT.mean())


def smallest_backup(supply, battery=BAT_H):
    """Smallest backup plant in MW that never leaves the need open, if the weather is known in advance."""
    n = len(supply)
    eye, zero = eye_array(n), csr_array((n, n))
    one = csr_array(np.ones((n, 1)))
    # charge, discharge, level, backup size
    balance = block_array([[eye, -eye, zero, -one]])
    level = block_array([[-EFF * eye, eye, eye - before(n), csr_array((n, 1))]])
    cost = np.r_[np.zeros(3 * n), 1.0]
    bounds = [(0, NEED)] * (2 * n) + [(0, battery * NEED)] * n + [(0, None)]
    return float(
        solve(
            cost,
            A_ub=balance,
            b_ub=supply - NEED,
            A_eq=level,
            b_eq=np.zeros(n),
            bounds=bounds,
        ).fun
    )


def backup_energy(supply):
    """MWh from the backup plant. The battery takes every surplus and gives it back as early as possible."""
    level = BAT_H * NEED / 2
    for _ in range(2):  # the second year starts with what the first one left
        total = 0.0
        for s in supply:
            gap = NEED - s
            if gap < 0:
                level += EFF * min(-gap, NEED, (BAT_H * NEED - level) / EFF)
            else:
                out = min(gap, NEED, level)
                level -= out
                total += gap - out
    return total


def hardest(n=336):
    """First hour of the two weeks with the least wind and sun."""
    total = np.r_[0, np.cumsum(made(1.0))]
    return int(np.argmin(total[n:] - total[:-n]))


def c26():
    out = {"hardest_hour": hardest(), "times": {}}
    for t in (1.0, 1.5, 2.0):
        supply = made(t)
        size, energy = smallest_backup(supply), backup_energy(supply)
        out["times"][str(t)] = {
            "mw": size,
            "mwh": energy,
            "full_hours": energy / size,
            "share": energy / (NEED * H),
            "h2_t": energy / TURBINE / LHV,
        }
    out["wind_mw"] = 0.5 * NEED / AIR.mean()
    out["sun_mw"] = 0.5 * NEED / LIGHT.mean()
    i = hardest()
    out["two_weeks"] = smallest_backup(made(1.0)[i : i + 336])
    return out


# C27 Heat for a town from power, with a store ---------------------------------------------------------------------------
PEAK, WATER = (
    190.0,
    20.0,
)  # BOUND: MW of heat on the coldest day, MW for hot water all year
E_BOILER, E_ETA = 120.0, 0.99  # BOUND: MW of power, share that becomes heat
GAS_HEAT = GAS_ALL / 0.92  # EUR per MWh of heat from a gas boiler, BOUND: 92 %
STORE_MW, STORE_LOSS = (
    50.0,
    0.001,
)  # BOUND: MW in and out, share of the level lost per hour
FEBRUARY = slice(960, 1296)  # two weeks that fit into a small GAMS licence


def town():
    """MW of heat. Follows the mean temperature of the day, below 15 C the houses are heated."""
    day = TEMP[: H // 24 * 24].reshape(-1, 24).mean(axis=1)
    cold = np.maximum(15 - day, 0)
    return np.repeat(WATER + (PEAK - WATER) * cold / cold.max(), 24)


def heat_plan(store, fee=0.0, hours=slice(None)):
    """Lowest cost in EUR. Variables: power for heat, gas heat, into the store, out of it, level."""
    q, p = town()[hours], PRICE[hours] + fee
    n = len(q)
    eye, zero = eye_array(n), csr_array((n, n))
    balance = block_array([[E_ETA * eye, eye, -eye, eye, zero]])
    level = block_array([[zero, zero, -eye, eye, eye - (1 - STORE_LOSS) * before(n)]])
    r = solve(
        np.r_[p, np.full(n, GAS_HEAT), np.zeros(3 * n)],
        A_eq=block_array([[balance], [level]]),
        b_eq=np.r_[q, np.zeros(n)],
        bounds=[(0, E_BOILER)] * n
        + [(0, None)] * n
        + [(0, STORE_MW)] * (2 * n)
        + [(0, store)] * n,
    )
    power, gas, into, out, _ = r.x.reshape(5, n)
    return {
        "eur": float(r.fun),
        "gas_mwh": float(gas.sum()),
        "power_mwh": float(power.sum()),
    }, r.x


def c27():
    q = town()
    stores = {str(s): heat_plan(s)[0] for s in (0, 300, 600, 1200)}
    with_fee = {str(s): heat_plan(s, 30.0)[0] for s in (0, 600)}
    for d in (*stores.values(), *with_fee.values()):
        d["eur_mwh"] = d["eur"] / q.sum()
        d["share_power"] = 1 - d["gas_mwh"] / q.sum()
    return {
        "heat_mwh": float(q.sum()),
        "gas_only_eur_mwh": GAS_HEAT,
        "limit": GAS_HEAT * E_ETA,
        "stores": stores,
        "fee_30": with_fee,
        "two_weeks": heat_plan(600, hours=FEBRUARY)[0]["eur"],
    }


# C28 Waiting for a hydrogen pipeline --------------------------------------------------------------------------------------
TONNES = 1000.0  # BOUND: t per year, steady
CAPEX, KEEP = 2000.0, 0.03  # BOUND: EUR per kW, share of it per year for repairs
RATE = np.log(1.07)  # BOUND: 7 % interest per year
TRAILER, PIPE = 9.0, 5.0  # BOUND: EUR per kg by road and by pipeline
YEARS = 8  # from the start of 2026 to the start of 2034, the earliest date that the chamber names
LIFE = 20  # BOUND: years that are compared


def own_plant():
    """Building cost in EUR per kg and year, and running cost in EUR per kg, for an electrolyzer that always runs."""
    kw = TONNES * 1000 * KWH / H
    build = kw * CAPEX / (TONNES * 1000)
    return build, KWH * PRICE.mean() / 1000 + KEEP * build


def worth(years):
    """EUR today for 1 EUR per year over this time."""
    return (1 - np.exp(-RATE * years)) / RATE


def break_even(trailer=TRAILER, pipe=PIPE):
    """Years of waiting from which the own plant is cheaper than trailers. None: never within its life."""
    build, run = own_plant()
    later = max(
        pipe - run, 0.0
    )  # with a pipeline, the plant only keeps running if it is cheaper
    # build = (trailer - run) * worth(t) + later * (worth(LIFE) - worth(t))
    need = (build - later * worth(LIFE)) / (trailer - run - later)
    if need <= 0:
        return 0.0
    if need >= worth(LIFE):
        return None
    return float(-np.log(1 - RATE * need) / RATE)


def cost_of_waiting(years, own):
    """EUR per kg and year of use, all years together and in the money of today."""
    build, run = own_plant()
    rest = worth(LIFE) - worth(years)
    if own:
        return build + run * worth(years) + min(run, PIPE) * rest
    return TRAILER * worth(years) + PIPE * rest


def c28():
    build, run = own_plant()
    return {
        "mw": TONNES * 1000 * KWH / H / 1000,
        "build_million": build * TONNES / 1000,
        "run_eur_kg": run,
        "break_even": {str(t): break_even(t) for t in (7.0, 8.0, 9.0, 11.0)},
        "pipe_4": break_even(pipe=4.0),
        "trailers_million": cost_of_waiting(YEARS, False) * TONNES / 1000,
        "own_million": cost_of_waiting(YEARS, True) * TONNES / 1000,
    }


# C29 Wind, sun and a battery behind one grid connection --------------------------------------------------------------------
LINE, W_MW, S_MW = (
    1000.0,
    1000.0,
    1500.0,
)  # BOUND: MW of the connection, of wind and of solar plants
B_MW, B_MWH = 400.0, 1600.0  # battery as described by LEAG for Boxberg
ELY = 100.0  # BOUND: MW of electrolyzers that only use what is left
SUMMER = slice(3960, 4296)  # two weeks that fit into a small GAMS licence


def park(size=1.0):
    return size * (W_MW * AIR + S_MW * LIGHT)


def behind(supply, battery=True):
    """Power that no line, battery or electrolyzer can take, in MWh, and what the electrolyzers use."""
    level = lost = used = sent = 0.0
    for s in supply:
        over = s - LINE
        if over > 0:
            into = min(over, B_MW, (B_MWH - level) / EFF) if battery else 0.0
            level += EFF * into
            over -= into
            ely = min(over, ELY)
            used += ely
            lost += over - ely
            sent += LINE
        else:
            out = min(-over, B_MW, level)
            level -= out
            sent += s + out
    return {"over": lost + used, "ely_mwh": used, "lost": lost, "sent": sent}


def c29():
    out = {"sizes": {}}
    for size in (1.0, 1.5, 2.0):
        supply = park(size)
        none, bat = behind(supply, False), behind(supply)
        out["sizes"][str(size)] = {
            "made": float(supply.sum()),
            "no_battery": none["over"] / supply.sum(),
            "battery": bat["over"] / supply.sum(),
            "saved_mwh": none["over"] - bat["over"],
            "both": bat["lost"] / supply.sum(),
            "ely_hours": bat["ely_mwh"] / ELY,
            "h2_t": bat["ely_mwh"] / KWH,
        }
    out["two_weeks_sent"] = behind(park(2.0)[SUMMER])["sent"]
    return out


# C30 Saving for the land after the mines --------------------------------------------------------------------------------------
WORK = 1000.0  # million EUR in the money of today. A unit, not an estimate for any real mine
START, LAST, END = (
    2026,
    2038,
    2068,
)  # BOUND: first payment, last payment, last year of work


def yearly(back, last=LAST):
    """Payment per year in million EUR of today, so that the fund pays for all work. back: return above inflation."""
    first = last + 1
    each = WORK / (END - first + 1)
    need = sum(each * (1 + back) ** -(y - START) for y in range(first, END + 1))
    have = sum((1 + back) ** -(y - START) for y in range(START, last + 1))
    return need / have


def empty_in(pay, back, taken=0.0, year=2032):
    """First year in which the fund cannot pay all work, and the part of all work that stays open."""
    fund, open_work, first = 0.0, 0.0, None
    each = WORK / (END - LAST)
    for y in range(START, END + 1):
        fund = (
            fund * (1 + back)
            + (pay if y <= LAST else 0.0)
            - (taken if y == year else 0.0)
        )
        if y > LAST:
            paid = min(fund, each)
            fund -= paid
            if each - paid > 1e-6:
                open_work += each - paid
                first = first or y
    return first, open_work


def c30():
    pay = yearly(0.01)
    lower, lower_open = empty_in(yearly(0.02), 0.0)
    gone, gone_open = empty_in(pay, 0.01, 100.0)
    return {
        "pay": {str(b): yearly(b) for b in (0.0, 0.01, 0.02, 0.03)},
        "early": yearly(0.01, 2034),
        "hoped_2_got_0": {"year": lower, "open": lower_open},
        "taken_100": {"year": gone, "open": gone_open},
    }


def main(save=True):
    out = json.loads(json.dumps({f.__name__.upper(): f() for f in (c26, c27, c28, c29, c30)}, default=float))
    if save:
        (HERE / "data" / "results.json").write_text(json.dumps(out, indent=1) + "\n")
    return out


def numbers(x, path=""):
    for k, v in x.items():
        if isinstance(v, dict):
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
