"""P31 to P35: five studies on hydrogen in Germany, calculated with the measured day-ahead prices of 2025.

Prices: Bundesnetzagentur, SMARD.de, CC BY 4.0 (file ../prices_2025.csv, 8,760 hours).
Tariff: Bundesnetzagentur, decision GBK-24-02-2#4, 25 EUR/kWh/h/a for 2025, 26.11 EUR/kWh/h/a for 2027 after inflation.
Everything marked BOUND below is an assumption and is varied. Run: python models.py
"""
import csv
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, linprog
from scipy.sparse import csr_matrix, diags, eye, hstack

HERE = Path(__file__).parent
PRICE = np.array([float(r["price_eur_mwh"]) for r in csv.DictReader((HERE.parent / "prices_2025.csv").open())])
LHV, HHV = 33.33, 39.41            # kWh per kg of hydrogen
TARIFF = {"2025": 25.00, "2026": 25.55, "2027": 26.11}   # EUR per kWh/h and year, at entry and again at exit
KWH = 53.6                         # BOUND: electricity per kg of hydrogen, varied 50 to 56 in P35


def solve(c, **kw):
    r = linprog(c, method="highs", **kw)
    if not r.success:
        raise RuntimeError(r.message)
    return r


def blocks(n=10):
    """Sorted prices in groups of n hours. Enough for models in which the order of the hours does not matter."""
    return np.sort(PRICE).reshape(-1, n).mean(1)


# P31 ---------------------------------------------------------------------------------------------------------------
def tariff_per_kg(hours, tariff=TARIFF["2027"], heat=HHV, points=2):
    """EUR per kg for a booking that is used for so many full-load hours a year. points=2: entry and exit."""
    return points * tariff * heat / hours


def booking(target_hours=4000, tariff=TARIFF["2027"], price=None, width=1, mw=100.0, heat=HHV):
    """A 100 MW electrolyzer has to make a fixed yearly amount. How much entry capacity should it book?"""
    price = PRICE if price is None else price
    n, per_mwh = len(price), heat / KWH                       # kWh/h of hydrogen per kWh/h of electricity
    c = np.r_[price * width, tariff * 1000 * per_mwh]         # the last variable is the booked power in MW
    A = hstack([eye(n), csr_matrix(-np.ones((n, 1)))]).tocsr()
    r = solve(c, A_ub=A, b_ub=np.zeros(n), A_eq=csr_matrix(np.r_[np.full(n, width), 0.0]), b_eq=[mw * target_hours], bounds=[(0, None)] * n + [(0, mw)])
    full = solve(c, A_ub=A, b_ub=np.zeros(n), A_eq=csr_matrix(np.r_[np.full(n, width), 0.0]), b_eq=[mw * target_hours], bounds=[(0, None)] * n + [(mw, mw)])
    return {"cost": r.fun, "booked_mw": r.x[-1], "cost_full_booking": full.fun, "kg": mw * target_hours * 1000 / KWH}


def tariff_limit(target_hours, heat=HHV):
    """Entry tariff from which a booking below full power starts to pay: value of the last booked MW in the running hours."""
    s = np.sort(PRICE)[:target_hours]
    return float((s[-1] - s).sum() / (1000 * heat / KWH))


# P32 ---------------------------------------------------------------------------------------------------------------
GAS_PLANT, GAS_CO2, TURBINE = 0.76, 0.2016, 0.58   # BOUND: efficiency of reforming; t CO2 per MWh of gas; efficiency of a hydrogen power plant


def coupling(gas, co2, price=None, demand=100.0, el=200.0, turbine=50.0, store=5000.0):
    """100 MW of hydrogen all year. Each hour: make it from power, make it from gas, store it, or burn it for power.
    The gas plant is not larger than the demand, so only hydrogen made from power can go back to power. Running costs only."""
    p = PRICE if price is None else price
    n, eta = len(p), LHV / KWH
    gas_cost = (gas + GAS_CO2 * co2) / GAS_PLANT
    c = np.r_[p, np.full(n, gas_cost), -p * TURBINE, np.zeros(n)]          # electrolyzer (MW el), gas (MW H2), turbine (MW H2), store (MWh)
    prev = csr_matrix((np.ones(n), (np.arange(n), (np.arange(n) - 1) % n)), shape=(n, n))
    A = hstack([-eta * eye(n), -eye(n), eye(n), eye(n) - prev]).tocsr()
    r = solve(c, A_eq=A, b_eq=np.full(n, -demand), bounds=[(0, el)] * n + [(0, demand)] * n + [(0, turbine)] * n + [(0, store)] * n)
    x, g, t = r.x[:n], r.x[n:2 * n], r.x[2 * n:3 * n]
    made = eta * x.sum() + g.sum()
    return {"cost": r.fun, "gas_cost": gas_cost, "power_share": eta * x.sum() / made, "electrolyzer_hours": x.sum() / el, "turbine_hours": t.sum() / turbine}


# P33 ---------------------------------------------------------------------------------------------------------------
GASES = {"hydrogen": dict(M=2.016e-3, B=14.3e-6, mu=8.6e-6, lhv=119.96e6), "methane": dict(M=16.043e-3, B=-48.0e-6, C=2.45e-9, mu=1.2e-5, lhv=50.03e6)}
PIPE = dict(D=0.98, L=100e3, T=283.15, p1=80e5, p2=60e5)
ROUGH = {"new, coated inside": 0.01e-3, "repurposed": 0.05e-3, "repurposed, rough": 0.1e-3}   # BOUND: wall roughness in m


def rho(p, g):
    """Density from the virial equation p = nRT (1 + B n + C n2). Hydrogen needs no C here. Checked against CoolProp in check.py."""
    RT, B, C = 8.314462618 * PIPE["T"], GASES[g]["B"], GASES[g].get("C", 0.0)
    n = 2 * p / RT / (1 + np.sqrt(1 + 4 * B * p / RT))
    for _ in range(20 if C else 0):
        n = n - (n * (1 + B * n + C * n * n) - p / RT) / (1 + 2 * B * n + 3 * C * n * n)
    return GASES[g]["M"] * n


def friction(Re, k, D):
    f = 0.01
    for _ in range(60):
        f = (-2 * np.log10(k / (3.71 * D) + 2.51 / (Re * np.sqrt(f)))) ** -2
    return f


def outlet(m, g, k, p1=None):
    D, L = PIPE["D"], PIPE["L"]; A = np.pi * D * D / 4
    f = friction(4 * m / (np.pi * D * GASES[g]["mu"]), k, D)
    s = solve_ivp(lambda x, p: -f * (m / A) ** 2 / (2 * D * rho(p, g)), (0, L), [p1 or PIPE["p1"]], rtol=1e-9, atol=1)
    return s.y[0, -1]


def capacity(g, k, p1=None, p2=None):
    """Largest mass flow (kg/s) for the given inlet and outlet pressure, and the energy flow in GW (lower heating value)."""
    p1, p2 = p1 or PIPE["p1"], p2 or PIPE["p2"]
    D, L = PIPE["D"], PIPE["L"]; A = np.pi * D * D / 4
    z, w = np.polynomial.legendre.leggauss(20); ps = (p1 + p2) / 2 + (p1 - p2) / 2 * z
    I = (w * rho(ps, g)).sum() * (p1 - p2) / 2                 # integral of the density over the pressure
    h = lambda m: m - A * np.sqrt(2 * D * I / (friction(4 * m / (np.pi * D * GASES[g]["mu"]), k, D) * L))
    m = brentq(h, 1, 5000, xtol=1e-10)
    return {"kg_s": m, "GW": m * GASES[g]["lhv"] / 1e9, "v_out": m / A / rho(p2, g), "friction": friction(4 * m / (np.pi * D * GASES[g]["mu"]), k, D)}


# P34 ---------------------------------------------------------------------------------------------------------------
def bidding(value, stack=500.0, life=80000.0, start=5.0, price=None, aware=True):
    """Running plan of a 100 MW electrolyzer at a fixed hydrogen value (EUR/kg). Wear: stack price / life per hour, and 'start' hours of wear per start."""
    p = PRICE if price is None else price
    n, wear = len(p), stack * 1000 / life                     # EUR of stack per MWh of electricity
    gain = value * 1000 / KWH - p                             # EUR per MWh before wear
    w = wear if aware else 0.0
    A = hstack([eye(n) - diags([np.ones(n - 1)], [-1]), -eye(n)]).tocsr()
    r = solve(np.r_[-(gain - w), np.full(n, w * start)], A_ub=A, b_ub=np.zeros(n), bounds=[(0, 1)] * (2 * n))
    on = r.x[:n]; starts = np.maximum(np.diff(np.r_[0, on]), 0).sum()
    return {"limit_price": value * 1000 / KWH - wear, "hours": on.sum(), "starts": starts, "objective": -r.fun * 100,
            "margin": 100 * ((gain - wear) @ on - wear * start * starts), "whole": bool(np.all(np.minimum(on, 1 - on) < 1e-6))}


# P35 ---------------------------------------------------------------------------------------------------------------
def buffer(hours, oversize=1.5, kwh=KWH, price=None):
    """Steady offtake of 1 t/h. Electricity cost per kg when the store holds so many hours of offtake."""
    p = PRICE if price is None else price
    n, cap = len(p), oversize * kwh                            # MW for 1 t/h
    prev = csr_matrix((np.ones(n), (np.arange(n), (np.arange(n) - 1) % n)), shape=(n, n))
    A = hstack([-eye(n) / kwh, eye(n) - prev]).tocsr()
    r = solve(np.r_[p, np.zeros(n)], A_eq=A, b_eq=np.full(n, -1.0), bounds=[(0, cap)] * n + [(0, hours)] * n)
    return r.fun / n / 1000


SIZES = (0, 6, 12, 24, 48, 96, 168)


def draw(seed):
    """One random case: eight weeks that start at a random hour of 2025, a random oversize and a random electricity demand."""
    g = np.random.default_rng([2025, seed]); s = g.integers(0, 8760 - 1344); over, kwh = g.uniform(1.2, 2.5), g.uniform(50, 56)
    p = PRICE[s:s + 1344]
    return [buffer(h, over, kwh, p) for h in SIZES]


WEEKS = PRICE[4200:4536]                                     # two weeks from late June, small enough for the free GAMS licence


def main(save=True):
    out = {"prices": {"hours": len(PRICE), "mean": PRICE.mean(), "min": PRICE.min(), "max": PRICE.max(), "negative": int((PRICE < 0).sum())}}
    with ProcessPoolExecutor(4) as ex:
        f32 = {(g, c): ex.submit(coupling, g, c) for g in (20, 30, 40, 50, 60) for c in (60, 80, 120)}
        f34 = {v: (ex.submit(bidding, v), ex.submit(bidding, v, aware=False)) for v in (3, 4, 5, 6)}
        life = {k: ex.submit(bidding, 4, *k) for k in ((300.0, 100000.0), (700.0, 60000.0))}
        f35 = {(h, o): ex.submit(buffer, h, o) for h in SIZES for o in (1.25, 1.5, 2.0)}
        f31 = {(h, t): ex.submit(booking, h, TARIFF["2027"] * t) for h in (3000, 4000, 5000, 6000) for t in (1, 2, 4)}
        mc = np.array(list(ex.map(draw, range(200), chunksize=5)))
        out["P31"] = {"per_kg": {str(h): {"HHV": tariff_per_kg(h), "LHV": tariff_per_kg(h, heat=LHV)} for h in (2000, 3000, 4000, 5000, 6000, 8760)},
                      "booking": {f"{h}|x{t}": f.result() for (h, t), f in f31.items()},
                      "limit": {str(h): tariff_limit(h) for h in (3000, 4000, 5000, 6000)}}
        out["P32"] = {f"{g}|{c}": f.result() for (g, c), f in f32.items()}
        out["P34"] = {str(v): {"aware": a.result(), "blind": b.result()} for v, (a, b) in f34.items()}
        out["P34"]["wear_range_4"] = {f"{int(a)}/{int(b)}": f.result() for (a, b), f in life.items()}
        out["P35"] = {"year": {f"{h}|{o}": f.result() for (h, o), f in f35.items()},
                      "monte_carlo": {str(h): dict(zip(("p10", "p50", "p90"), np.percentile(mc[:, i], (10, 50, 90)))) for i, h in enumerate(SIZES)},
                      "saving_mc": {str(h): dict(zip(("p10", "p50", "p90"), np.percentile(1 - mc[:, i] / mc[:, 0], (10, 50, 90)))) for i, h in enumerate(SIZES)}, "draws": len(mc)}
    out["P33"] = {"cases": {n: capacity("hydrogen", k) for n, k in ROUGH.items()}, "methane": {n: capacity("methane", k) for n, k in ROUGH.items()},
                  "lower_pressure": capacity("hydrogen", ROUGH["repurposed"], 60e5, 40e5)}
    for n, k in ROUGH.items():
        out["P33"]["cases"][n]["outlet_bar_ode"] = outlet(out["P33"]["cases"][n]["kg_s"], "hydrogen", k) / 1e5
    if save:
        (HERE / "data" / "results.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    return json.loads(json.dumps(out, default=float))


def numbers(x, path=""):
    """All numbers of the results with their names. Plans with the same cost can differ, so only these are compared: cost, margin, capacity, tariff."""
    for k, v in x.items():
        if isinstance(v, dict):
            yield from numbers(v, f"{path}/{k}")
        elif isinstance(v, float) and not k.endswith(("hours", "starts", "power_share")):
            yield f"{path}/{k}", v


if __name__ == "__main__":
    if "--check" in sys.argv:
        old, new = dict(numbers(json.loads((HERE / "data" / "results.json").read_text()))), dict(numbers(main(save=False)))
        bad = [k for k in old if abs(new[k] - old[k]) > 1e-5 * max(1, abs(old[k]))]
        print(f"{len(old)} numbers compared, {len(bad)} differ", *bad)
        sys.exit(bool(bad) or old.keys() != new.keys())
    json.dump(main(), sys.stdout, indent=1, default=float)
