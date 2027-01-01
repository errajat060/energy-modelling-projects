"""C01 to C05: five questions behind public hydrogen projects, answered with small independent models.

The companies are named only to say where the question comes from. No affiliation, no endorsement, no company data beyond public facts.
Prices: Bundesnetzagentur, SMARD.de, CC BY 4.0 (file ../prices_2025.csv, 8,760 hours).
Everything marked BOUND is an assumption and is varied. Run: python models.py   Compare with the saved results: python models.py --check
"""
import csv
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from scipy.optimize import LinearConstraint, brentq, linprog, milp, minimize_scalar
from scipy.sparse import csr_matrix, eye, hstack
from scipy.special import gamma, ndtr

HERE = Path(__file__).parent
PRICE = np.array([float(r["price_eur_mwh"]) for r in csv.DictReader((HERE.parent / "prices_2025.csv").open())])
LHV = 33.33                                     # kWh per kg of hydrogen


def annuity(rate, years):
    return rate / (1 - (1 + rate) ** -years)


# C01 Wind and a store for a steady customer -----------------------------------------------------------------------
EL, KWH = 300.0, 53.6                           # MW (public size of the Lingen plant); kWh per kg, the value RWE's 5.6 t/h implies
WIND = dict(scale=11.2, shape=2.26)             # Weibull values measured at FINO1, 102 m, BSH
MEMORY = 0.97                                   # BOUND: how strongly the wind of one hour follows the hour before


def wind(seed=0, hours=8760, memory=MEMORY):
    """One made-up wind year as a share of full power: measured spread of the wind speed, random order with a memory."""
    g = np.random.default_rng([2027, seed]); x = np.empty(hours); x[0] = g.standard_normal(); e = g.standard_normal(hours) * np.sqrt(1 - memory ** 2)
    for t in range(1, hours):
        x[t] = memory * x[t - 1] + e[t]
    v = WIND["scale"] * (-np.log1p(-ndtr(x))) ** (1 / WIND["shape"])
    return np.where((v < 3) | (v > 25), 0, np.clip((v ** 3 - 27) / (12 ** 3 - 27), 0, 1))


def store(farm, demand, cf):
    """Smallest store in t of hydrogen that lets a 300 MW electrolyzer on wind power alone serve a steady demand in t/h. None if the wind is not enough."""
    n, top = len(cf), np.minimum(cf * farm, EL) / KWH            # t/h that the plant can make
    if top.mean() < demand:
        return None
    # the level starts where it ends; the store is the largest fall of the running balance over the repeated year
    net = np.tile(top - demand, 2); c, high, need = 0.0, 0.0, 0.0
    for d in net:
        c += d; high = max(high, c); need = max(need, high - c)
    return need


def store_lp(farm, demand, cf):
    """The same as a linear program, for the check: level, production and size are variables."""
    n = len(cf); prev = csr_matrix((np.ones(n), (np.arange(n), (np.arange(n) - 1) % n)), shape=(n, n))
    A = hstack([-eye(n), eye(n) - prev, csr_matrix((n, 1))]).tocsr()
    G = hstack([csr_matrix((n, n)), eye(n), csr_matrix(-np.ones((n, 1)))]).tocsr()
    r = linprog(np.r_[np.zeros(2 * n), 1], A_eq=A, b_eq=np.full(n, -demand), A_ub=G, b_ub=np.zeros(n),
                bounds=[(0, x) for x in np.minimum(cf * farm, EL) / KWH] + [(0, None)] * (n + 1), method="highs")
    return r.fun if r.success else None


def c01():
    demand, years = 2.0, 20
    farms = (300, 400, 500, 600, 800)
    cf = [wind(s) for s in range(years)]
    size = {str(f): [store(f, demand, c) for c in cf] for f in farms}
    out = {"demand_t_h": demand, "capacity_factor": float(np.mean(cf)), "years": years, "farms": {}}
    for f, s in size.items():
        ok = np.array([x for x in s if x is not None])
        out["farms"][f] = {"possible_years": len(ok), **({"median_t": float(np.median(ok)), "low_t": float(ok.min()), "high_t": float(ok.max()), "median_days": float(np.median(ok)) / demand / 24} if len(ok) else {})}
    out["direct"] = {str(f): float(np.mean([np.minimum(np.minimum(c * f, EL) / KWH / demand, 1).mean() for c in cf])) for f in farms}
    out["memory"] = {str(m): float(np.median([store(600, demand, wind(s, memory=m)) or np.nan for s in range(years)])) for m in (0.95, 0.97, 0.98)}
    return out


# C02 Part load or full load -----------------------------------------------------------------------------------------
# DOE technical targets for PEM, status 2022: 1.9 V per cell at full load, 4.8 mV loss per 1,000 h, end of life at 10 %
MW2, V1, WEAR_MV, EOL = 280.0, 1.9, 4.8, 0.10
V0 = 1.5                                        # BOUND: voltage line at zero load, varied 1.45 to 1.6
KG_V = 26.59                                    # kWh per kg and volt: 2F/M
BOP_FIX, BOP_VAR = 2.0, 2.0                     # BOUND: DOE gives 4 kWh/kg for the other machines at full load, half of it is always on
STACK = 500.0                                   # BOUND: EUR per kW, varied


def life_hours():
    return EOL * V1 * 1e6 / WEAR_MV


def load_curve(i, v0=V0):
    """Power and hydrogen at load i (share of the full hydrogen flow), both per t/h of full flow: MWh per t of full flow."""
    return i * (KG_V * (v0 + (V1 - v0) * i) + BOP_VAR) + BOP_FIX * (i > 0)


def full_flow(v0=V0):
    return MW2 / load_curve(1.0, v0)            # t/h at full load


def steady(i, price=60.0, stack=STACK):
    """EUR per kg at a constant load and a constant power price: electricity and stack wear. Price is a BOUND."""
    return price * load_curve(i) / i / 1000 + stack * 1000 * MW2 / life_hours() / (full_flow() * 1000 * i)


def run(value, mode, v0=V0, stack=STACK, by="hour", price=None, lowest=0.1):
    """Best load in every hour. mode 'flex': any load from 10 %; 'onoff': full load or off. Wear per running hour or per kg."""
    p = PRICE if price is None else price
    m, wear = full_flow(v0), stack * 1000 * MW2 / life_hours()      # t/h; EUR per hour for the whole stack
    a, b = KG_V * v0 + BOP_VAR, KG_V * (V1 - v0)                    # power = a i + b i^2 + fixed
    gain = lambda i: m * (1000 * value * i - p * (a * i + b * i * i + BOP_FIX)) - (wear if by == "hour" else wear * i)
    slope = m * (1000 * value - p * a) - (wear if by == "kg" else 0)
    with np.errstate(divide="ignore", invalid="ignore"):
        best = np.where(p > 0, slope / (2 * m * p * b), 1.0)
    i = np.ones_like(p) if mode == "onoff" else np.clip(np.nan_to_num(best, nan=1.0), lowest, 1)
    g = gain(i); on = g > 0
    i, power = np.where(on, i, 0), np.where(on, m * (a * i + b * i * i + BOP_FIX), 0)
    return {"margin": float(g[on].sum()), "hours": int(on.sum()), "part_hours": int(((i > 0) & (i < 1)).sum()), "t": float(m * i.sum()), "kwh_kg": float(power.sum() / (m * i.sum())), "life_years": float(life_hours() / on.sum())}


def c02():
    i = np.linspace(.1, 1, 91); k = load_curve(i) / i
    return {"life_hours": life_hours(), "flow_t_h": full_flow(), "curve": {str(x): float(load_curve(x) / x) for x in (.1, .2, .3, .5, .75, 1.0)}, "best_load": float(i[k.argmin()]),
            "steady": {str(x): {"power": 60 * float(load_curve(x) / x) / 1000, "total": float(steady(x))} for x in (.3, .5, .75, 1.0)}, "steady_best": {f"{p}|{s}": float(i[steady(i, p, s).argmin()]) for p in (40.0, 60.0, 100.0) for s in (100.0, 250.0, 500.0)},
            "value": {str(v): {"flex": run(v, "flex"), "onoff": run(v, "onoff")} for v in (3, 4, 5, 6)},
            "wear_by_kg_4": {"flex": run(4, "flex", by="kg"), "onoff": run(4, "onoff", by="kg")},
            "range_4": {f"{v0}|{s}": run(4, "flex", v0, s)["margin"] / run(4, "onoff", v0, s)["margin"] - 1 for v0 in (1.45, 1.5, 1.6) for s in (250.0, 500.0, 1000.0)}}


# C03 From natural gas to hydrogen in a direct reduction plant ------------------------------------------------------
IRON = 2.5                                      # million t per year (public capacity of the Duisburg plant)
GAS_T = 10.5 / 3.6                              # MWh per t of iron: 10.0 to 10.7 GJ/t from Midrex data
CO2_MWH = 56.1 * 3.6 / 1000                     # t CO2 per MWh of gas, IPCC
H2_T = 60.0                                     # BOUND: kg per t of iron, 54 for the reaction plus heat, varied 54 to 75


def gas_cost(gas, co2):
    return GAS_T * (gas + CO2_MWH * co2)        # EUR per t of iron


def breakeven_h2(gas, co2, h2=H2_T):
    """Highest hydrogen price in EUR/kg that is not more expensive than gas plus CO2."""
    return gas_cost(gas, co2) / h2


def breakeven_co2(gas, price, h2=H2_T):
    return (price * h2 / GAS_T - gas) / CO2_MWH


YEARS, LOT = np.arange(2029, 2044), 15.0        # start of the plant; one contract covers 15,000 t of hydrogen per year
TEN, INTEREST = 10, .06                         # BOUND: contract length in years, interest


def paths(co2_end, h2_start=6.0, h2_end=3.5, gas=35.0):
    """Straight price lines from 2029 to 2043. All four ends are BOUNDs."""
    s = (YEARS - YEARS[0]) / (YEARS[-1] - YEARS[0])
    return gas + 0 * s, 80 + (co2_end - 80) * s, h2_start + (h2_end - h2_start) * s


def contracts(co2_end, relax=False, **kw):
    """How many fixed 10-year contracts to sign, and when. The price of the signing year stays. At most two new ones per year.

    Every contract counts for all its ten years. After 2043 the prices of gas and CO2 stay as they are."""
    gas, co2, h2 = paths(co2_end, **kw); n, late = len(YEARS), len(YEARS) + TEN - 1
    gas, co2 = (np.r_[x, np.full(TEN - 1, x[-1])] for x in (gas, co2))
    live = np.array([[1.0 if s <= t < s + TEN else 0.0 for s in range(n)] for t in range(late)])
    saved, now = LOT * 1e6 / H2_T * gas_cost(gas, co2) / 1e6, (1 + INTEREST) ** -np.arange(late)   # million EUR per year and contract; worth today
    c = np.array([(live[:, s] * now * (LOT * h2[s] - saved)).sum() for s in range(n)])
    top = IRON * H2_T / LOT                                                # contracts that replace all gas
    r = milp(c, constraints=LinearConstraint(live, -np.inf, top), bounds=(0, 2), integrality=np.zeros(n) if relax else np.ones(n), options={"mip_rel_gap": 1e-9})
    x = r.x; share = live[:n] @ x / top
    return {"saving_meur": float(-r.fun), "signed": [int(round(v)) for v in x], "first": int(YEARS[x > .5][0]) if (x > .5).any() else 0, "share": [float(v) for v in share], "share_end": float(share[-1]), "top": top}


def blend():
    """The small test from the first script: 100 units of energy, gas limited by a CO2 cap. Example numbers only."""
    r = linprog([45, 95], A_ub=[[-1, -1], [.2, 0]], b_ub=[-100, 12], bounds=[(0, 100)] * 2, method="highs")
    return {"gas": r.x[0], "h2": r.x[1], "cost": r.fun}


def c03():
    return {"gas_mt_co2": GAS_T * CO2_MWH * IRON, "full_h2_kt": IRON * H2_T, "breakeven_h2": {f"{g}|{c}": breakeven_h2(g, c) for g in (25, 35, 50) for c in (80, 120, 200, 300)},
            "breakeven_co2": {str(p): breakeven_co2(35, p) for p in (2, 3, 4, 5, 6)}, "range_h2_120": [breakeven_h2(35, 120, k) for k in (75, 54)],
            "year_2031": {str(v): breakeven_co2(35, v) for v in (4.0, 5.0, 6.0)}, "contracts": {str(c): contracts(c) for c in (150, 250, 350, 450)}, "blend": blend()}


# C04 A long pipeline with compressors ------------------------------------------------------------------------------
LENGTH = 1900e3                                 # m, length of the Italian H2 Backbone in Snam's newer plan
D, ROUGH, TEMP, P1 = 1.18, 0.05e-3, 288.15, 80e5   # BOUND: inner diameter of a 48-inch pipe, roughness of a reused pipe, ground at 15 C, 80 bar
M, B, MU, RG, KAPPA = 2.016e-3, 14.5e-6, 8.75e-6, 8.314462618, 1.41
ETA = 0.80 * 0.95                               # BOUND: compressor and motor
CAPEX = {"old": .6, "new": 3.4, "station": 3.4}  # million EUR per km and per MW, European Hydrogen Backbone (cost ranges 0.2 to 0.6, 1.4 to 3.4 and 2.2 to 6.7)
FIX = 15.0                                      # BOUND: million EUR per station for ground, building and pipes, whatever its size; varied 5 to 40
REUSE, RATE, LIFE, OM = .70, .06, 40, .01       # share of reused pipes (public); BOUND: interest, years, upkeep per year
POWER = 100.0                                   # BOUND: EUR per MWh, varied


def density(p):
    return M * 2 * p / (RG * TEMP) / (1 + np.sqrt(1 + 4 * B * p / (RG * TEMP)))


def friction(Re):
    f = .01
    for _ in range(60):
        f = (-2 * np.log10(ROUGH / (3.71 * D) + 2.51 / (Re * np.sqrt(f)))) ** -2
    return f


def reach(flow, p2, p1=P1):
    """Metres until the pressure has fallen from p1 to p2."""
    z, w = np.polynomial.legendre.leggauss(20); ps = (p1 + p2) / 2 + (p1 - p2) / 2 * z
    A = np.pi * D * D / 4
    return (w * density(ps)).sum() * (p1 - p2) / 2 * 2 * D / (friction(4 * flow / (np.pi * D * MU)) * (flow / A) ** 2)


def compressor(flow, p2, p1=P1):
    """MW of electricity of one station that lifts the gas back to p1. Real gas through the mean compressibility."""
    z = (p2 / density(p2) + p1 / density(p1)) / 2 * M / (RG * TEMP)
    return flow / M * KAPPA / (KAPPA - 1) * z * RG * TEMP * ((p1 / p2) ** ((KAPPA - 1) / KAPPA) - 1) / ETA / 1e6


def transport(flow, p2, power=POWER, hours=8760, scale=1.0, fix=FIX):
    """Cost of moving the gas over the whole length in EUR/kg. The number of stations is not rounded, so it is an average."""
    n = LENGTH / reach(flow, p2); mw = n * compressor(flow, p2)
    a = annuity(RATE, LIFE) + OM
    pipe = a * scale * LENGTH / 1000 * (REUSE * CAPEX["old"] + (1 - REUSE) * CAPEX["new"]) * 1e6
    kg = flow * 3600 * hours
    station = a * (CAPEX["station"] * mw + fix * n) * 1e6
    return {"stations": n, "km": LENGTH / 1000 / n, "mw": mw, "GW": flow * LHV * 3.6 / 1000, "p2_bar": p2 / 1e5, "pipe": pipe / kg, "machines": station / kg, "power": power * mw * hours / kg,
            "total": (pipe + station + power * mw * hours) / kg, "loss": mw / (flow * LHV * 3.6)}


def best(flow, **kw):
    """Cheapest pressure at which a new compressor station should stand."""
    r = minimize_scalar(lambda x: transport(flow, x * 1e5, **kw)["total"], bounds=(20, 79), method="bounded", options={"xatol": 1e-9})
    return transport(flow, r.x * 1e5, **kw)


def c04():
    mt = lambda q: q * 1e9 / (8760 * 3600)
    out = {"flows": {str(q): best(mt(q)) for q in (1, 2, 3, 4)}}
    out["power_price"] = {str(p): best(mt(4), power=p)["total"] for p in (60, 100, 150)}
    out["fix"] = {str(x): best(mt(4), fix=x) for x in (5.0, 15.0, 40.0)}
    out["hours_5000"] = best(mt(4), hours=5000)["total"]            # the pipe is full for only 5,000 hours per year
    out["mw_per_1000_km_13gw"] = (lambda v: v["mw"] / (LENGTH / 1e6))(best(13e3 / LHV / 3.6))    # published: 190 to 330
    out["per_1000_km"] = {q: v["total"] / (LENGTH / 1e6) for q, v in out["flows"].items()}
    return out


# C05 Surplus power for hydrogen ------------------------------------------------------------------------------------
SURPLUS = {"2025": .9, "2030": 7.6, "2035": 10.1}   # TWh per year in Italy, first national flexibility study of Terna, as reported
HOURS = 1500.0                                  # BOUND: hours per year with surplus, varied 1,000 to 2,500
PLANT, UP = 2000.0, .03                         # BOUND: EUR per kW installed, varied 1,000 to 2,600; the IEA gives 1,900 to 2,500 USD outside China for 2025. BOUND: upkeep
KW_YEAR = PLANT * (annuity(.07, 20) + UP)       # BOUND: 7 %, 20 years


def surplus_power(h, energy, hours=HOURS):
    """Duration curve: surplus in GW that lasts at least h hours, falling in a straight line."""
    return 2000 * energy / hours * np.clip(1 - h / hours, 0, 1)


def use(size, energy, hours=HOURS):
    """TWh that an electrolyzer fleet of so many GW can take."""
    peak = 2000 * energy / hours
    s = np.minimum(size, peak)
    return hours * (s - s * s / (2 * peak)) / 1000


def surplus_cost(size, energy=SURPLUS["2030"], hours=HOURS, kw_year=KW_YEAR, grid_hours=0, grid=0.0):
    """EUR per kg. The surplus is free; grid power for some more hours costs 'grid' EUR/MWh with all fees."""
    twh = use(size, energy, hours); extra = size * grid_hours / 1000
    return (size * kw_year + extra * grid) / ((twh + extra) * 1000 / KWH) if twh + extra else np.inf


def c05():
    e = SURPLUS["2030"]
    g = np.random.default_rng(2027); n = 20000
    h, k, r = g.uniform(1000, 2500, n), g.uniform(1000, 2600, n), g.uniform(.05, .09, n)
    mc = surplus_cost_many(1.0, e, h, k * (annuity(r, 20) + UP))
    out = {"kw_year": KW_YEAR, "peak_gw": float(surplus_power(0, e)), "size": {str(s): {"eur_kg": float(surplus_cost(s)), "twh": float(use(s, e)), "share": float(use(s, e) / e), "hours": float(use(s, e) / s * 1000), "kt": float(use(s, e) * 1000 / KWH)} for s in (1, 2, 4, 6, 8)},
           "year": {y: float(surplus_cost(1, v)) for y, v in SURPLUS.items()},
           "grid": {f"{p}|{x}": float(surplus_cost(1, grid_hours=x, grid=p)) for p in (60, 80, 100, 120, 150) for x in (0, 1000, 3000, 5000)},
           "grid_limit": KW_YEAR * 1000 / (use(1, e) * 1000), "capex": {str(c): float(surplus_cost(1, kw_year=c * (annuity(.07, 20) + UP))) for c in (1000, 2000, 2600)},
           "monte_carlo": dict(zip(("p10", "p50", "p90"), map(float, np.percentile(mc, (10, 50, 90)))))}
    return out


def surplus_cost_many(size, energy, hours, kw_year):
    peak = 2000 * energy / hours
    return kw_year * KWH / (hours * (1 - size / (2 * peak)))


def main(save=True):
    with ProcessPoolExecutor(3) as ex:
        jobs = {f.__name__.upper(): ex.submit(f) for f in (c01, c02, c03, c04, c05)}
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
