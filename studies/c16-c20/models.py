"""C16 to C20: five questions behind public projects of a storage, a pipeline, a chemical, a gas grid and a turbine company, answered with small independent models.

The companies are named only to say where the question comes from. No affiliation, no endorsement, no company data beyond public facts.
Prices: Bundesnetzagentur, SMARD.de, CC BY 4.0. Weather: ERA5 (Copernicus, ECMWF) through Open-Meteo.com, CC BY 4.0. Both for the 8,760 hours of 2025.
Everything marked BOUND is an assumption. Run: python models.py   Compare with the saved results: python models.py --check
"""
import csv
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from scipy.optimize import brentq, linprog
from scipy.sparse import diags, eye, hstack, vstack

HERE = Path(__file__).parent


def table(path):
    rows = list(csv.DictReader(path.open()))
    return {k: np.array([float(r[k]) for r in rows]) for k in rows[0] if k != "time_utc"}


PRICE = table(HERE.parent / "prices_2025.csv")["price_eur_mwh"]
KWH = 54.0                                     # kWh per kg of hydrogen, as in C07: 54 MW for 1 t per hour (public)
CO2_MWH = 56.1 * 3.6 / 1000                    # t CO2 per MWh of natural gas, IPCC
GAS, CO2 = 35.0, 80.0                          # BOUND: EUR per MWh of gas and EUR per t of CO2, as in C06, C07 and C11
RATE, LIFE, UPKEEP = 0.07, 20, 0.03            # BOUND: interest, years and upkeep per year, as in C05
LOW, HIGH = 33.33, 39.4                        # kWh per kg of hydrogen, lower and upper heating value


def yearly(eur, upkeep=UPKEEP):
    """EUR per year for a plant that costs eur."""
    return eur * (RATE / (1 - (1 + RATE) ** -LIFE) + upkeep)


# C16 What a cavern earns -----------------------------------------------------------------------------------------------------
PLANT = 500.0                                  # BOUND: MW of electrolyzers
NEED = PLANT / KWH / 2                         # BOUND: t per hour for a steady customer, half of what the plant can make
CAVERN = 230e6 / LOW / 1000                    # t, the 230 GWh planned in Krummhoern (public)
PUSH, LOSS = 1.5, 0.01                         # BOUND: kWh per kg into the cavern; share of the stored hydrogen that is lost
SALT = 3.66 * LOW                              # BOUND: EUR per kg of room in a cavern, 3.66 USD per kWh from a US study with 1 USD taken as 1 EUR
MACHINE = 2000.0                               # BOUND: EUR per kW of electrolyzers, as in C11


def run(price, store, start, end, need=NEED, top=PLANT / KWH):
    """Cheapest way to serve the customer. Returns t per hour made, put in and taken out. store, start and end in t."""
    n = len(price)
    step = diags([np.ones(n), -np.ones(n - 1)], [0, -1])               # level(t) - level(t-1) = (1-loss)*in - out
    rhs = np.zeros(n); rhs[0] = start
    zero = 0 * eye(n)
    rows = vstack([hstack([eye(n), -eye(n), eye(n), zero]), hstack([zero, -(1 - LOSS) * eye(n), eye(n), step])]).tocsr()
    goal = np.r_[KWH * price, PUSH * price + 1e-3, np.zeros(2 * n)]    # the small extra cost stops empty turns when power is free
    limits = [(0, top)] * n + [(0, top)] * n + [(0, need)] * n + [(0, store)] * (n - 1) + [(end, store)]
    r = linprog(goal, A_eq=rows, b_eq=np.r_[np.full(n, need), rhs], bounds=limits, method="highs")
    assert r.success, r.message
    return r.x[:n], r.x[n:2 * n], r.x[2 * n:3 * n]


def bill(made, into, price):
    return float(price @ (KWH * made + PUSH * into))


def day_ahead(store):
    """The same plant, but it only knows the prices until the end of the day. For the next six days it expects the mean of the last two weeks for every hour."""
    level, out = store / 2, [np.zeros(8760) for _ in range(3)]
    for d in range(365):
        now = PRICE[24 * d:24 * d + 24]
        past = PRICE[max(0, 24 * (d - 14)):24 * d].reshape(-1, 24).mean(0) if d else now
        days = min(7, 365 - d)
        x = run(np.r_[now, np.tile(past, days - 1)], store, level, store / 2)
        for a, b in zip(out, x):
            a[24 * d:24 * d + 24] = b[:24]
        level = min(store, max(0.0, level + (1 - LOSS) * x[1][:24].sum() - x[2][:24].sum()))
    return out


def c16_one(days):
    store = CAVERN if days == "cavern" else days * 24 * NEED
    made, into, taken = run(PRICE, store, store / 2, store / 2)
    none = bill(np.full(8760, NEED), np.zeros(8760), PRICE)
    saved = none - bill(made, into, PRICE)
    return {"t": store, "days": store / 24 / NEED, "turns": float(taken.sum() / store), "through": float(taken.sum()), "saved": saved, "per_kg": saved / float(taken.sum()) / 1000,
            "per_t_store": saved / store, "power": bill(made, into, PRICE) / NEED / 8760 / 1000}


def c16_blind(days):
    store = CAVERN if days == "cavern" else days * 24 * NEED
    made, into, taken = day_ahead(store)
    saved = bill(np.full(8760, NEED), np.zeros(8760), PRICE) - bill(made, into, PRICE)
    return {"saved": saved, "turns": float(taken.sum() / store), "per_kg": saved / float(taken.sum()) / 1000}


# C17 One fee for the whole network --------------------------------------------------------------------------------------------
NET, FIRST, DONE, END = 19e9, 2025, 2032, 2055 # EUR (public, rounded), first year, last year of building, year in which the account must be empty
WACC, LOAN, CARE = 0.05, 0.03, 0.015           # BOUND: interest on the network, interest of the account, upkeep as a share of the built network per year
FEE = 25.0                                     # EUR per kWh/h and year, paid at the entry and at the exit, Bundesnetzagentur


def network_costs(start=FIRST):
    """EUR per year. The network is built in equal parts until 2032 and paid off until 2055."""
    years = np.arange(FIRST, END + 1)
    built, rest, out = 0.0, 0.0, []
    for y in years:
        if y <= DONE:
            built += NET / (DONE - FIRST + 1)
            rest += NET / (DONE - FIRST + 1)
        off = rest / (END - y + 1)
        out.append(off + WACC * rest + CARE * built)
        rest -= off
    return years, np.array(out)


def booked(gw, full):
    """GW booked per year at entries and exits together, in equal steps from 2025 to the year full."""
    years = np.arange(FIRST, END + 1)
    return gw * np.minimum((years - FIRST) / (full - FIRST), 1)


def account(gw, full, fee=FEE):
    """EUR on the account at the end of every year."""
    years, costs = network_costs()
    level, out = 0.0, []
    for c, b in zip(costs, booked(gw, full)):
        level = level * (1 + LOAN) + fee * b * 1e6 - c
        out.append(level)
    return np.array(out)


def fee_kg(hours, fee=FEE):
    """EUR per kg for one entry and one exit that are used for so many full hours. Capacity counts with the upper heating value."""
    return 2 * fee * HIGH / hours


def c17():
    years, costs = network_costs()
    need = {str(y): float(brentq(lambda g: account(g, y)[-1], 1, 2000)) for y in (2035, 2040, 2045)}
    base = need["2040"]
    late = float(brentq(lambda f: account(base, 2045, f)[-1], 5, 200))
    less = float(brentq(lambda f: account(0.7 * base, 2040, f)[-1], 5, 200))
    low = account(base, 2040)
    return {"peak_cost": float(costs.max()), "need": need, "fee_late": late, "fee_less": less, "low": float(low.min()), "low_year": int(years[low.argmin()]),
            "hours": {str(h): fee_kg(h) for h in (8000, 6000, 4000, 3000, 2000)}, "twh": base / 2 * 6000 / 1000}


# C20 A gas turbine with hydrogen ------------------------------------------------------------------------------------------------
POWER, ETA, LEAST = 800.0, 0.626, 0.30         # BOUND: MW of one GT36 with a steam turbine; efficiency and smallest load from the maker (public)
HALF = 0.9                                     # efficiency at half load as a share of the full one, UK Energy Research Centre
START, OM = 60.0, 3.0                          # BOUND: EUR per MW for one start; EUR per MWh of power for upkeep
H2_M3, GAS_M3 = 10.8 / 3.6, 35.9 / 3.6         # kWh per cubic metre, lower heating value of hydrogen and of methane


def share(volume):
    """Share of the energy that comes from hydrogen if this share of the volume is hydrogen."""
    return volume * H2_M3 / (volume * H2_M3 + (1 - volume) * GAS_M3)


def fuel(load):
    """MWh of fuel for one hour at load (0 to 1) of full power. A line through the points at half and full load."""
    half = 0.5 / HALF
    return POWER / ETA * (2 * half - 1 + 2 * (1 - half) * load)


def fuel_price(volume, h2, co2=CO2):
    """EUR per MWh of the mix. h2 in EUR per kg."""
    s = share(volume)
    return s * h2 * 1000 / LOW + (1 - s) * (GAS + CO2_MWH * co2)


def dispatch(price, cost):
    """Best plan for a whole year, with starts. Exact: two states per hour. Returns the load of every hour and EUR of profit."""
    loads = np.array([LEAST, 1.0])                                     # costs grow in a line, so the best load is the smallest or the full one
    gain = np.array([POWER * x * (price - OM) - fuel(x) * cost for x in loads])
    best, pick = gain.max(0), loads[gain.argmax(0)]
    off, on, back = 0.0, -np.inf, np.zeros((2, len(price)), int)
    for t, g in enumerate(best):
        start = off - START * POWER
        back[1, t] = on >= start
        new = max(on, start) + g
        back[0, t] = on > off
        off, on = max(off, on), new
    state, load = int(on > off), np.zeros(len(price))
    total = max(on, off)
    for t in range(len(price) - 1, -1, -1):
        if state:
            load[t] = pick[t]
        state = int(back[1, t]) if state else int(back[0, t])
    return load, float(total)


def turbine(volume, h2, co2=CO2):
    load, profit = dispatch(PRICE, fuel_price(volume, h2, co2))
    on = load > 0
    burnt = float(fuel(load[on]).sum())
    made = float(POWER * load.sum())
    return {"on": int(on.sum()), "starts": int((np.diff(np.r_[0, on]) == 1).sum()), "gwh": made / 1000, "profit": profit, "least": int((load == LEAST).sum()),
            "t_h2": burnt * share(volume) / LOW, "co2": burnt * (1 - share(volume)) * CO2_MWH}


def c20():
    flow = fuel(1.0) * share(.5) * 1000 / LOW                          # kg per hour at full load
    even = (GAS + CO2_MWH * CO2) * LOW / 1000                          # EUR per kg at which hydrogen costs as much as gas and CO2
    gas = turbine(0, 0)
    out = {"share": {str(v): share(v) for v in (.3, .5, .7)}, "kg_h": flow, "electrolyzers": flow * KWH / 1000, "even": even, "gas": gas,
           "cost_gas": float(fuel(1) * fuel_price(0, 0) / POWER), "cost_h2": float(fuel(1) * fuel_price(.5, 4.0) / POWER),
           "mix": {str(h): turbine(.5, h) for h in (2.0, 3.0, 4.0, 5.5)}, "vol": {str(v): turbine(v, 4.0) for v in (.3, .7)}}
    out["abate"] = (4.0 * 1000 / LOW - GAS) / CO2_MWH                  # EUR per t of CO2 that the same power with hydrogen at 4 EUR/kg costs
    flat = np.maximum(POWER * (PRICE - OM) - fuel(1) * fuel_price(0, 0), 0)
    out["no_starts"] = {"on": int((flat > 0).sum()), "profit": float(flat.sum())}
    return out


# C18 Wind contract and steam ------------------------------------------------------------------------------------------------------
def wind(v, rated=12.0):
    """Output per MW. BOUND: simple power curve from 3 m/s to the rated speed, off above 25 m/s, 12 % losses."""
    return 0.88 * np.where((v < 3) | (v > 25), 0, np.minimum((v**3 - 27) / (rated**3 - 27), 1))


SKY = table(HERE / "data" / "weather_2025.csv")
LAND = table(HERE.parent / "c11-c15" / "data" / "weather_2025.csv")["papenburg_wind_ms"]   # m/s at 100 m, the nearest place to the wind farm in this repository
SEA_HOURS = 3700.0                              # BOUND: full hours per year at sea, 3.4 TWh from 913 MW after a trade article
FACTOR = float(brentq(lambda k: wind(k * LAND).sum() - SEA_HOURS, 1, 2))    # BOUND: the wind at sea follows the wind on land, only stronger
SEA = wind(FACTOR * LAND)
USE = 100.0                                     # BOUND: MW, steady demand of the site
BOILER, STEAM = 150.0, 0.99 / 0.92 * (GAS + CO2_MWH * CO2)   # BOUND: EUR per kW of electric boiler; EUR that 1 MWh of power is worth as steam, as in C11


def surplus(contract, boiler, price=PRICE):
    """EUR per year from the power that the site does not need. It goes to the market or into steam, whichever brings more, and is switched off when both lose money."""
    extra = np.maximum(contract * SEA[:len(price)] - USE, 0)
    steam = np.where(price < STEAM, np.minimum(extra, boiler), 0)
    return float(steam.sum() * STEAM + ((extra - steam) * np.maximum(price, 0)).sum()), steam, extra


def surplus_fee(contract, fee):
    """EUR per year that the best electric boiler earns if fees are due on its power, and the size of this boiler."""
    extra = np.maximum(contract * SEA - USE, 0)
    worth = np.maximum(STEAM - fee - np.maximum(PRICE, 0), 0)
    gain = [float((np.minimum(extra, b) * worth).sum()) - b * yearly(BOILER * 1000) for b in range(0, int(extra.max()) + 2)]
    return {"gain": max(gain), "boiler": int(np.argmax(gain))}


def c18():
    out = {"hours": float(SEA.sum()), "steam": STEAM, "fixed_boiler": yearly(BOILER * 1000), "factor": FACTOR, "contract": {}}
    for mw in (100, 150, 200, 300, 400):
        made = mw * SEA
        sold, _, extra = surplus(mw, 0)
        sizes = np.arange(0, max(extra.max(), 1) + 1, 1.0)
        gain = np.array([surplus(mw, b)[0] - sold - b * yearly(BOILER * 1000) for b in sizes])
        b = float(sizes[gain.argmax()])
        money, steam, _ = surplus(mw, b)
        out["contract"][str(mw)] = {"cover": float(np.minimum(made, USE).sum() / USE / 8760), "extra_gwh": float(extra.sum() / 1000), "extra_share": float(extra.sum() / made.sum()),
                                    "market": sold / extra.sum() if extra.sum() else None, "boiler": b, "with_steam": money / extra.sum() if extra.sum() else None, "gain": float(gain.max()),
                                    "steam_gwh": float(steam.sum() / 1000), "co2": float(steam.sum() * 0.99 / 0.92 * CO2_MWH)}
    x = surplus(200, 1e9)
    fee = surplus_fee(200, 20.0)
    out["fee20"] = fee
    out["mean"] = float(PRICE.mean())
    out["free"] = float(x[2][PRICE <= 0].sum() / x[2].sum())
    out["below"] = float(x[2][PRICE < STEAM].sum() / x[2].sum())
    return out


# C19 Hydrogen in a town gas network ---------------------------------------------------------------------------------------------------
PV, CELLS, TANK = 1.0, 0.5, 550.0   # MW of panels, MW of electrolyzers, kg of store in Sestu (public)
HOT, WARM = 250.0, 450.0                       # BOUND: cubic metres of gas per home and year for hot water and cooking, and for heating


def solar(sun, temp):
    """Output per MW of panels, 30 degrees to the south. BOUND: 14 % losses, 0.4 % less per degree above 25 C, as in C15."""
    return np.maximum(0.86 * sun / 1000 * (1 - 0.004 * (temp + 0.03 * sun - 25)), 0)


def home():
    """kWh of gas per home in every hour. BOUND: heating follows the degrees below 16 C of the day, from 6 to 22 h; hot water from 6 to 23 h."""
    h = np.arange(8760) % 24
    cold = np.repeat(np.maximum(16 - SKY["sestu_temp_c"].reshape(-1, 24).mean(1), 0), 24) * ((h >= 6) & (h < 22))
    hot = ((h >= 6) & (h < 23)).astype(float)
    return GAS_M3 * (HOT * hot / hot.sum() + WARM * cold / cold.sum())


def blend(homes, limit, tank=TANK, size=1.0):
    """kg of hydrogen that find no place in a year. The network takes as much as the limit allows, the rest waits in the tank. Two years in a row, the second one counts."""
    made = size * np.minimum(PV * solar(SKY["sestu_sun_wm2"], SKY["sestu_temp_c"]), CELLS) * 1000 / KWH
    room = homes * home() * share(limit) / LOW          # kg per hour if the energy stays the same
    level = lost = 0.0
    for year in range(2):
        lost = 0.0
        for a, b in zip(made, room):
            level = level + a
            level -= min(level, b)
            if level > tank:
                lost += level - tank
                level = tank
    return lost, float(made.sum())


def homes_needed(limit, tank=TANK, size=1.0):
    lo, hi = 1, 400000
    while hi - lo > 1:
        mid = (lo + hi) // 2
        lo, hi = (lo, mid) if blend(mid, limit, tank, size)[0] <= 1e-9 else (mid, hi)
    return hi


def c19():
    use = home()
    day = use.reshape(-1, 24).sum(1)
    made = blend(1, .2)[1]
    need = {str(v): homes_needed(v) for v in (.05, .1, .2)}
    yearly_mean = made / (use.sum() * share(.2) / LOW)      # homes if the demand were the same every day
    less = 1 - (.2 * 12.75 + .8 * 39.82) / 39.82            # energy per cubic metre, upper heating value in MJ, hydrogen and methane
    return {"kg": made, "hours": made * KWH / 1000 / CELLS, "need": need, "no_tank": homes_needed(.2, 0.0), "mean": float(yearly_mean), "summer": float(day[181:243].mean() / day.mean()),
            "winter": float(day[:59].mean() / day.mean()), "energy": {str(v): share(v) for v in (.05, .1, .2)}, "less": less, "plan_hours": 70000 * KWH / 1000 / CELLS,
            "half": blend(need["0.2"] // 2, .2)[0] / made, "co2": made * LOW / 1000 * CO2_MWH}


def c16():
    with ProcessPoolExecutor(3) as ex:
        sizes = (1, 3, 7, 30, "cavern")
        a = list(ex.map(c16_one, sizes))
        b = list(ex.map(c16_blind, (1, 7, "cavern")))
    plant = yearly(PLANT / 2 * 1000 * MACHINE)                          # the store only helps because the plant is twice as large as the need
    for x in a + b:
        x["left"] = x["saved"] - plant
        if "t" in x:
            x["left_kg"] = x["left"] / x["t"] / 1000
    return {"none": KWH * float(PRICE.mean()) / 1000, "plant": plant, "salt_kg": yearly(SALT), "store": {str(s): x for s, x in zip(sizes, a)}, "blind": {str(s): x for s, x in zip((1, 7, "cavern"), b)},
            "extra": (a[-1]["saved"] - a[2]["saved"]) / (a[-1]["t"] - a[2]["t"]) / 1000, "peaks": peaks()}


def peaks(hours=1000):
    """A customer with the same yearly amount, but only in the dearest hours of 2025. Smallest store in t, if the plant may run whenever it wants."""
    use = np.zeros(8760); use[np.argsort(-PRICE)[:hours]] = NEED * 8760 / hours
    n = 8760
    step = diags([np.ones(n), -np.ones(n - 1)], [0, -1]).tolil(); step[0, n - 1] = -1                # the year repeats
    a = hstack([-eye(n), step, np.zeros((n, 1))]).tocsr()
    cap = hstack([0 * eye(n), eye(n), -np.ones((n, 1))]).tocsr()
    r = linprog(np.r_[np.zeros(2 * n), 1], A_eq=a, b_eq=-use, A_ub=cap, b_ub=np.zeros(n), bounds=[(0, PLANT / KWH)] * n + [(0, None)] * (n + 1), method="highs")
    assert r.success, r.message
    return {"t": float(r.x[-1]), "t_h": NEED * 8760 / hours, "gwh": float(r.x[-1]) * LOW / 1000}


def curves():
    """Numbers for the three graphs: level of the store on every day, the account for every year, running hours by price of hydrogen."""
    level = {}
    for name, store in (("3", 3 * 24 * NEED), ("cavern", CAVERN)):
        _, into, taken = run(PRICE, store, store / 2, store / 2)
        x = store / 2 + np.cumsum((1 - LOSS) * into - taken)
        level[name] = [round(float(v) / store * 100, 2) for v in x[11::24]]
    base = c17()["need"]["2040"]
    money = {"years": list(range(FIRST, END + 1)), "plan": [round(float(v) / 1e9, 4) for v in account(base, 2040)], "late": [round(float(v) / 1e9, 4) for v in account(base, 2045)]}
    prices = [1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5, 5.0, 5.5, 6.0]
    hours = {str(v): [turbine(v, p)["on"] for p in prices] for v in (.3, .5, .7)}
    return {"level": level, "money": money, "turbine": {"prices": prices, "hours": hours}}


def main(save=True):
    out = json.loads(json.dumps({f.__name__.upper(): f() for f in (c16, c17, c18, c19, c20, curves)}, default=float))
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
        old, new = dict(numbers(json.loads((HERE / "data" / "results.json").read_text()))), dict(numbers(main(save=False)))
        bad = [k for k in old if abs(new[k] - old[k]) > 1e-5 * max(1, abs(old[k]))]
        print(f"{len(old)} numbers compared, {len(bad)} differ", *bad)
        sys.exit(bool(bad) or old.keys() != new.keys())
    json.dump(main(), sys.stdout, indent=1)
