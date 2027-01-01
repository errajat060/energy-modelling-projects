"""C06 to C10: five more questions behind public projects, answered with small independent models.

The companies are named only to say where the question comes from. No affiliation, no endorsement, no company data beyond public facts.
Prices: Bundesnetzagentur, SMARD.de, CC BY 4.0 (file ../prices_2025.csv, 8,760 hours).
Everything marked BOUND is an assumption. Run: python models.py   Compare with the saved results: python models.py --check
"""
import csv
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from scipy.optimize import linprog


HERE = Path(__file__).parent
PRICE = np.array([float(r["price_eur_mwh"]) for r in csv.DictReader((HERE.parent / "prices_2025.csv").open())])
LHV = 33.33                                     # kWh per kg of hydrogen
CO2_MWH = 56.1 * 3.6 / 1000                     # t CO2 per MWh of natural gas, IPCC
GAS, CO2 = 35.0, 80.0                           # BOUND: EUR per MWh of gas and EUR per t of CO2, varied


def annuity(rate, years):
    return rate / (1 - (1 + rate) ** -years)


# C06 Heat and power for a factory --------------------------------------------------------------------------------
EL, HEAT = 22.0, 59.0                           # MW of power and heat, as reported for the plant in Neuss
TOTAL, BOILER = .91, .92                       # BOUND: share of the fuel that the plant turns into power and heat, and efficiency of a gas boiler
LOW, START = .5, 5000.0                         # BOUND: lowest load; EUR per start
FUEL = (EL + HEAT) / TOTAL                      # MW of gas at full load


def fuel_price(gas=GAS, co2=CO2):
    return gas + CO2_MWH * co2


def switch_price(gas=GAS, co2=CO2):
    """Power price at which the plant and a gas boiler cost the same for the same heat, without starts."""
    return fuel_price(gas, co2) * (FUEL - HEAT / BOILER) / EL


def chp(price=PRICE, gas=GAS, co2=CO2, start=START, low=LOW):
    """Best running plan over the year against a boiler that is always ready. Exact: two states, hour by hour."""
    g = EL * (price - switch_price(gas, co2)); on = np.where(g > 0, g, low * g)      # EUR per hour while running: full load if it pays, lowest load if not
    n = len(g); best_off, best_on = 0.0, -start + on[0]; came = np.zeros((n, 2), bool)
    for t in range(1, n):
        came[t] = best_on > best_off, best_on >= best_off - start
        best_off, best_on = max(best_off, best_on), max(best_on, best_off - start) + on[t]
    state = np.zeros(n, bool); s = best_on > best_off
    for t in range(n - 1, -1, -1):
        state[t] = s
        s = came[t][int(s)]
    return {"gain": float(max(best_off, best_on)), "hours": int(state.sum()), "starts": int((np.diff(np.r_[0, state.astype(int)]) == 1).sum()), "low_hours": int((state & (g <= 0)).sum())}


def blend_energy(vol):
    """Share of the energy, and so of the saved CO2, when hydrogen is mixed into natural gas by volume."""
    h, m = 10.79, 35.88                         # MJ per m3 at 0 C, methane for natural gas
    return vol * h / (vol * h + (1 - vol) * m)


def c06():
    return {"fuel_mw": FUEL, "switch": {f"{g}|{c}": switch_price(g, c) for g in (25, 35, 50) for c in (50, 80, 120)}, "base": chp(), "gas": {str(g): chp(gas=g) for g in (25, 35, 50)}, "start": {str(s): chp(start=s) for s in (0.0, 5000.0, 20000.0)},
            "co2_saved": {str(v): blend_energy(v) for v in (.1, .3, .5, .8, 1.0)}, "h2_equal": {str(c): fuel_price(GAS, c) * LHV / 1000 for c in (80, 120, 200, 300)}}


# C07 Three ways to make hydrogen for a chemical site ----------------------------------------------------------------
PEM = 54.0                                      # kWh per kg: 54 MW for 1 t per hour (public)
PYRO_E = PEM / 5                                # one fifth of the electricity (public statement of BASF); 32 to 39 kWh/kg for plasma, Argonne
PYRO_GAS = 16.043 / (4 * 1.008) * 50.03 / 3.6 / .9  # kWh of gas per kg: CH4 = C + 2 H2, heating value 50.03 MJ/kg; BOUND: 90 % yield
CARBON = 12.011 / (4 * 1.008)                   # kg of solid carbon per kg of hydrogen
SMR_GAS = 44.5                                  # kWh of gas per kg, steam reforming with 75 % efficiency; the IEA uses 76 %


GRID = .344                                     # kg CO2 per kWh, German power in 2025, Umweltbundesamt


def routes(power, gas=GAS, co2=CO2, grid=GRID, carbon=0.0, pyro_e=PYRO_E):
    """EUR per kg for energy and CO2 only, and the kg of CO2 per kg. CO2 of the power plants is already in the power price."""
    return {"electrolysis": (PEM * power / 1000, PEM * grid), "pyrolysis": (pyro_e * power / 1000 + PYRO_GAS * gas / 1000 - CARBON * carbon / 1000, pyro_e * grid), "reforming": (SMR_GAS * fuel_price(gas, co2) / 1000, SMR_GAS * CO2_MWH)}


def equal_power(gas=GAS, carbon=0.0, pyro_e=PYRO_E):
    """Power price below which electrolysis has lower energy costs than pyrolysis."""
    return (PYRO_GAS * gas - CARBON * carbon) / (PEM - pyro_e)


def mix(limit, grid, power=80.0):
    """Cheapest mix for 3 t per hour. Electrolysis and pyrolysis can make 1 t each (the second one is a BOUND). limit: kg CO2 per kg on average."""
    r = list(routes(power, grid=grid).values())
    s = linprog([x[0] for x in r], A_eq=[[1, 1, 1]], b_eq=[3], A_ub=[[x[1] for x in r]], b_ub=[3 * limit], bounds=[(0, 1), (0, 1), (0, 3)], method="highs")
    return {"t_h": [float(x) for x in s.x], "eur_kg": float(s.fun / 3)} if s.success else None


def allocation():
    """The small test from the first script, example numbers only."""
    r = linprog([80, 55], A_ub=[[-1, -1]], b_ub=[-100], bounds=[(0, 54), (0, 80)], method="highs")
    return {"pem": r.x[0], "pyrolysis": r.x[1], "cost": r.fun}


def c07():
    eq = equal_power()
    return {"pyro_gas": PYRO_GAS, "carbon": CARBON, "routes_80": {k: v[0] for k, v in routes(80.0).items()}, "co2_grid": {k: v[1] for k, v in routes(80.0).items()}, "equal_power": {str(g): equal_power(g) for g in (25, 35, 50)},
            "equal_plasma": equal_power(pyro_e=39.0), "equal_carbon": {str(c): equal_power(carbon=c) for c in (0, 200, 400)}, "hours_2025": int((PRICE < eq).sum()), "grid_equal": SMR_GAS * CO2_MWH / PEM,
            "mix": {f"{lim}|{g}": mix(lim, g) for lim in (9, 8, 7, 5, 4) for g in (GRID, .05)}, "allocation": allocation()}


# C08 A hydrogen loop for tests ---------------------------------------------------------------------------------------
STACK_KG, STACK_MW = 22.9, 1.25                 # kg per hour and MW of one stack, two stacks (public)
VOLUME, TEMP, P_LOW, P_HIGH = 100.0, 288.15, 10e5, 50e5   # BOUND: m3 (the tank is 21 m high, its volume is not public), 15 C, empty at 10 bar; 50 bar is public
FC = .5                                         # BOUND: efficiency of the fuel cell
M, B, RG = 2.016e-3, 14.5e-6, 8.314462618


def density(p):
    return M * 2 * p / (RG * TEMP) / (1 + np.sqrt(1 + 4 * B * p / (RG * TEMP)))


def tank_kg(volume=VOLUME):
    return volume * (density(P_HIGH) - density(P_LOW))


def tests(hours):
    """BOUND: the test stand takes as much hydrogen as one stack makes, on working days from 8 to 16 h. 1 January 2025 was a Wednesday."""
    h = np.arange(hours); day = (h // 24 + 2) % 7
    return ((day < 5) & (h % 24 >= 8) & (h % 24 < 16)).astype(int)


def loop(cap, start, price=PRICE):
    """Best plan for 0, 1 or 2 stacks per hour. cap: tank in hours of one stack. start: EUR per stack start. The tank is half full at both ends."""
    n, use = len(price), tests(len(price)); S = cap + 1; level = np.arange(S); inf = 1e15
    cost = np.full((S, 3), inf); cost[cap // 2, 0] = 0; back = np.zeros((n, S, 3, 2), np.int16)
    for t in range(n):
        new = np.full((S, 3), inf)
        for k in range(3):                                       # stacks that run in this hour
            reach = cost + start * np.maximum(k - np.arange(3), 0)
            j = reach.argmin(1); c = reach[level, j] + k * STACK_MW * price[t]
            to = level + k - use[t]; ok = (to >= 0) & (to < S)
            new[to[ok], k] = c[ok]; back[t, to[ok], k, 0] = level[ok]; back[t, to[ok], k, 1] = j[ok]
        cost = new
    k = int(cost[cap // 2].argmin()); s, total = cap // 2, float(cost[cap // 2, k]); plan = np.zeros(n, int)
    for t in range(n - 1, -1, -1):
        plan[t] = k
        s, k = back[t, s, k]
    starts = int(np.maximum(np.diff(np.r_[0, plan]), 0).sum())
    return {"total": total, "power": float((plan * STACK_MW * price).sum()), "starts": starts, "hours": int((plan > 0).sum()), "mwh": float(plan.sum() * STACK_MW)}


def c08():
    kg = tank_kg(); cap = int(kg // STACK_KG)
    out = {"tank_kg": kg, "tank_hours": kg / (2 * STACK_KG), "cap": cap, "kwh_kg": STACK_MW * 1000 / STACK_KG, "back": STACK_KG * LHV * FC / (STACK_MW * 1000), "tests_h": int(tests(8760).sum())}
    out["tank"] = {str(c): loop(c, 25.0) for c in (2, 4, 8, cap, 2 * cap)}
    out["start"] = {str(s): loop(cap, s) for s in (0.0, 25.0, 100.0)}
    return out


# C09 Hydrogen for a biorefinery ----------------------------------------------------------------------------------------
FEED = 500.0                                    # thousand t per year, public size of the plant in Livorno
NEED = {"easy": 25.0, "middle": 31.5, "hard": 38.0}   # kg of hydrogen per t of feed: 2.5 to 3.8 %, data sheet of the Ecofining process
EXTRA = {"easy": 40.0, "middle": 15.0, "hard": 0.0}   # BOUND: EUR per t that feed with a lower need costs more
SHARE = {"easy": .3, "middle": .5, "hard": 1.0}       # BOUND: largest share of the feed
GREEN, GREY = 5.5, SMR_GAS * GAS / 1000         # BOUND: EUR per kg from electrolysis with renewable power; from gas without CO2 costs
CO2_KG = SMR_GAS * CO2_MWH                      # kg of CO2 per kg of hydrogen from gas


def feed(cap, green=GREEN):
    """Cheapest feed and hydrogen source for a CO2 limit in kt per year. Variables: kt of each feed, kt of hydrogen from gas and from electrolysis."""
    n = list(NEED.values())
    r = linprog([*(v / 1000 for v in EXTRA.values()), GREY, green], A_eq=[[1, 1, 1, 0, 0], [*(x / 1000 for x in n), -1, -1]], b_eq=[FEED, 0], A_ub=[[0, 0, 0, CO2_KG, 0]], b_ub=[cap],
                bounds=[*((0, s * FEED) for s in SHARE.values()), (0, None), (0, None)], method="highs")
    return {"meur": float(r.fun), "feed": [float(x) for x in r.x[:3]], "gas_kt": float(r.x[3]), "green_kt": float(r.x[4]), "co2_price": float(-r.ineqlin.marginals[0] * 1000)}


def c09():
    top = feed(1e6); full = top["gas_kt"] * CO2_KG
    out = {"full_co2_kt": full, "h2_kt": [FEED * NEED[k] / 1000 for k in ("easy", "hard")], "first": feed(full * .99)["co2_price"], "second": feed(full * .9)["co2_price"], "caps": {str(s): feed(full * s / 100) for s in (100, 90, 80, 60, 40, 20, 0)}}
    for v in out["caps"].values():
        v["extra_eur_t"] = (v["meur"] - top["meur"]) * 1000 / FEED
    out["mw"] = out["caps"]["0"]["green_kt"] * 1e6 * PEM / 5000 / 1000            # electrolyzers that run 5,000 full hours
    out["green"] = {str(g): (g - GREY) / CO2_KG * 1000 for g in (4.0, 5.5, 7.0)}
    return out


# C10 Delays and higher costs in a pipeline project -----------------------------------------------------------------------
CAPEX = 1900 * (.7 * .6 + .3 * 3.4) + 3.4 * 64 + 15 * 7   # million EUR: study C04 at 2 million t per year
RATE, BUILD, LIFE, OM = .06, 5, 40, .01         # BOUND: interest, years of building, years of use, upkeep per year
RAMP = 10                                       # BOUND: years until the pipe is full, starting at 20 %
FLOW = 2000.0                                   # million kg per year
OVER = (.18, .29)                               # mean and spread of cost overruns of about 200 public oil and gas projects, Rui et al. 2017
LATE = (0.0, 1.0, 4.0)                          # BOUND: years of delay: lowest, most likely, highest


def tariff(over=0.0, delay=0.0, rate=RATE, ramp=RAMP):
    """EUR per kg that pays back building and upkeep. The money is spent as planned, the delay moves the start of use."""
    now = lambda t: (1 + rate) ** -np.asarray(t, float)
    y = np.arange(LIFE); use = FLOW * np.minimum(1, .2 + .8 * y / ramp) if ramp else np.full(LIFE, FLOW)
    at = now(BUILD + delay + y + .5); cost = CAPEX * (1 + over)
    return float((cost / BUILD * now(np.arange(BUILD) + .5).sum() + OM * cost * at.sum()) / (use * at).sum())


def c10():
    g = np.random.default_rng(2027); n = 200000; base = tariff()
    s2 = np.log(1 + (OVER[1] / (1 + OVER[0])) ** 2); over = np.exp(g.normal(np.log(1 + OVER[0]) - s2 / 2, np.sqrt(s2), n)) - 1
    late = g.triangular(*LATE, n)
    a = tariff(0, 0); b = tariff(0, 1); up = OM_SHARE()
    t = a * (1 + over) * ((1 - up) * (1 + RATE) ** late + up)       # the tariff splits into a part for building, which waits, and a part for upkeep
    q = lambda x: dict(zip(("p10", "p50", "p90"), map(float, np.percentile(x, (10, 50, 90)))))
    return {"capex_meur": CAPEX, "base": base, "over": {str(x): tariff(x / 100) for x in (10, 20, 30, 50)}, "delay": {str(x): tariff(0, x) for x in (1, 2, 3, 4)}, "year_equals_over": b / a - 1,
            "no_ramp": tariff(ramp=0), "rate": {str(r): {"base": tariff(rate=r), "delay1": tariff(0, 1, r)} for r in (.04, .06, .08)}, "monte_carlo": {**q(t), "mean": float(t.mean()), "above_base": float((t > base).mean())},
            "only_over": q(a * (1 + over)), "only_late": q(a * ((1 - up) * (1 + RATE) ** late + up))}


def OM_SHARE():
    """Share of the tariff that pays the upkeep. It does not depend on the delay."""
    at = (1 + RATE) ** -(np.arange(LIFE) + .5); use = FLOW * np.minimum(1, .2 + .8 * np.arange(LIFE) / RAMP)
    return OM * CAPEX * at.sum() / (use * at).sum() / tariff()


def main(save=True):
    with ProcessPoolExecutor(3) as ex:
        jobs = {f.__name__.upper(): ex.submit(f) for f in (c06, c07, c08, c09, c10)}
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
        old, new = dict(numbers(json.loads((HERE / "data" / "results.json").read_text()))), dict(numbers(main(save=False)))
        bad = [k for k in old if abs(new[k] - old[k]) > 1e-5 * max(1, abs(old[k]))]
        print(f"{len(old)} numbers compared, {len(bad)} differ", *bad)
        sys.exit(bool(bad) or old.keys() != new.keys())
    json.dump(main(), sys.stdout, indent=1)
