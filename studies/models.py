"""Five small energy models. Run: python studies/models.py (needs numpy and scipy, takes about a minute).
With --check it solves everything again and compares the numbers with results.json.

They are first estimates with few inputs, not plant designs. Every input is in INPUTS with its source,
or marked as my assumption. Prices: Bundesnetzagentur | SMARD.de, CC BY 4.0, DE-LU day-ahead 2025.
The studies wind, carrier and soec need only the standard library.
"""
import csv
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).parent
MINE = "my assumption"
INPUTS = {
    "need_pem": (53.2, "MWh per t of hydrogen", "best load of my alkaline plant model, used for PEM too"),
    "need_soec": (38.0, "MWh of electricity per t of hydrogen, steam comes from outside", MINE + ", above the 34 of the stack alone (US DOE)"),
    "steam": (9.0, "MWh of steam per t of hydrogen", MINE),
    "steam_price": (30.0, "EUR per MWh", MINE),
    "hold": (0.05, "share of full power that keeps the hot stack warm", MINE),
    "life": (40000, "hours that both stacks run", MINE),
    "wear_pem": (0.2, "% more electricity per 1000 h", MINE),
    "p_low": (60.0, "bar, lowest cavern pressure", MINE),
    "p_high": (180.0, "bar, highest cavern pressure", MINE),
    "p_day": (10.0, "bar of pressure change per day at most", "rate studied by DEEP.KBB"),
    "compress": (1.0, "MWh per t of hydrogen into the cavern", MINE),
    "heat_mol": (65.4, "kJ per mol of hydrogen set free from dibenzyltoluene", "literature"),
    "capacity": (0.062, "t of hydrogen per t of loaded carrier", "literature"),
    "usable": (0.9, "share of this hydrogen that comes out", MINE),
    "burner": (0.9, "heat used of the heat made", MINE),
    "tank": (24.0, "t of carrier per truck", MINE),
    "gas_trailer": (1.0, "t of hydrogen per trailer with compressed gas", MINE),
    "gas_energy": (3.0, "kWh per kg to compress the hydrogen for the trailer", MINE),
    "truck": (3.5, "kWh of diesel per km", MINE),
    "wind_scale": (11.2, "m/s, Weibull scale at FINO1, 102 m, 2004 to 2009", "BSH"),
    "wind_shape": (2.26, "Weibull shape at FINO1", "BSH"),
    "farm": (1000.0, "MW", MINE),
    "farm_loss": (0.1, "lost in the wakes and by faults", MINE),
}
X = {k: v[0] for k, v in INPUTS.items()}
H2_PER_METHANOL = 3 * 2.016 / 32.042  # CO2 + 3 H2 -> CH3OH + H2O
CO2_PER_METHANOL = 44.009 / 32.042


def prices():
    with open(HERE / "prices_2025.csv", encoding="utf-8") as f:
        return [float(r["price_eur_mwh"]) for r in csv.DictReader(f)]


def soec(hours, wear, price=None):
    """Energy cost in EUR per kg for both types when each runs in the cheapest hours of the year. Returns (soec, pem)."""
    p = sorted(price or prices())
    on, off = sum(p[:hours]), sum(p[hours:])
    grow = lambda w: 1 + w / 100 * X["life"] / 1000 / 2  # average over the life, linear wear
    hot = X["need_soec"] * (grow(wear) * on + X["hold"] * off) + X["steam"] * X["steam_price"] * hours
    return hot / hours / 1000, X["need_pem"] * grow(X["wear_pem"]) * on / hours / 1000


def carrier(km, waste):
    """Energy in kWh per kg of hydrogen for a trip of km and the empty way back. Returns (liquid carrier, compressed gas)."""
    heat = X["heat_mol"] / 2.016 / 3.6 / X["burner"] * (1 - waste / 100)
    load = X["tank"] * X["capacity"] * X["usable"]
    return heat + 2 * km * X["truck"] / load / 1000, X["gas_energy"] + 2 * km * X["truck"] / X["gas_trailer"] / 1000


def wind(cable, plant, step=.01):
    """A 1000 MW wind farm, a cable and an electrolyzer in % of the farm.
    Returns (farm GWh, GWh that the cable cannot carry, GWh into the electrolyzer, thousand t of hydrogen)."""
    a, k, farm = X["wind_scale"], X["wind_shape"], X["farm"]
    made = lost = used = 0.0
    for i in range(int(25 / step)):
        v = (i + .5) * step
        share = 0 if v < 3 else min(1, (v ** 3 - 27) / (10.6 ** 3 - 27))
        hours = 8760 * k / a * (v / a) ** (k - 1) * math.exp(-(v / a) ** k) * step
        power = farm * share * (1 - X["farm_loss"])
        over = max(0, power - farm * cable / 100)
        made += power * hours
        lost += over * hours
        used += min(over, farm * plant / 100) * hours
    return made / 1000, lost / 1000, used / 1000, used / X["need_pem"] / 1000


def cushion():
    """Share of the hydrogen in a full cavern that has to stay inside, at 40 degrees C, with a real gas factor Z = 1 + 0.00055 p."""
    mass = lambda p: p / (1 + .00055 * p)
    return mass(X["p_low"]) / mass(X["p_high"])


def lp(price, demand_max, demand_min, plant, store, swing, extra):
    """One hydrogen store between an electrolyzer and a consumer. Least electricity cost in EUR.
    price EUR/MWh; the consumer takes 1 t/h on average, between demand_min and demand_max; plant t/h; store t;
    swing: largest change of the store in t/h; extra: MWh per t that goes into the store."""
    import numpy as np
    from scipy.optimize import linprog
    from scipy.sparse import diags, eye, hstack, vstack, csr_matrix
    n, p = len(price), np.asarray(price)
    # per hour: made, into store, out of store, used, level at the end of the hour
    I, Z = eye(n, format="csr"), csr_matrix((n, n))
    back = diags([np.ones(n - 1)], [-1], shape=(n, n), format="lil")
    back[0, n - 1] = 1  # the last level is the first one
    A = vstack([hstack([I, -I, I, -I, Z]), hstack([Z, -I, I, Z, I - back.tocsr()]), hstack([csr_matrix((1, 3 * n)), csr_matrix(np.ones((1, n))), csr_matrix((1, n))])], format="csr")
    b = np.r_[np.zeros(2 * n), n]
    c = np.r_[X["need_pem"] * p, extra * p, np.zeros(3 * n)]
    # a price below zero must not pay for pumping in a circle
    c[2 * n:3 * n] = 1e-3
    c[n:2 * n] = extra * np.maximum(p, 0)
    lo = np.r_[np.zeros(3 * n), np.full(n, demand_min), np.zeros(n)]
    hi = np.r_[np.full(n, plant), np.full(2 * n, swing), np.full(n, demand_max), np.full(n, store)]
    r = linprog(c, A_eq=A, b_eq=b, bounds=np.c_[lo, hi], method="highs")
    if r.status:
        raise RuntimeError(r.message)
    return r.fun


def cavern(store, plant, price=None):
    """Electricity cost in EUR per kg with a flat need of 1 t/h. store: t of working gas."""
    price = price or prices()
    swing = store * X["p_day"] / (X["p_high"] - X["p_low"]) / 24
    return lp(price, 1, 1, plant, store, swing, X["compress"]) / len(price) / 1000


def methanol(buffer, low, price=None):
    """Electricity cost in EUR per t of methanol. buffer: hours of hydrogen in a tank; low: smallest reactor load in %."""
    price = price or prices()
    high = 1 if low == 100 else 1.2
    return lp(price, high, low / 100, 2, buffer, 2, .5) / len(price) * H2_PER_METHANOL


GRID = {
    "cavern": ([0, 24, 72, 168, 336, 720, 1440], [1.5, 2, 3]),
    "soec": ([500, 1000, 2000, 3000, 4000, 5000, 6000, 7000, 8000], [.12, .25, .5]),
    "carrier": ([50, 100, 200, 300, 500, 800, 1200], [0, 25, 50, 75, 100]),
    "methanol": ([0, 3, 6, 12, 24, 48, 96], [100, 75, 50, 25]),
    "wind": ([40, 50, 60, 70, 80, 90], [5, 10, 20, 30, 50]),
}


def one(job):
    name, a, b = job
    v = globals()[name](a, b)
    return [round(x, 4) for x in v] if isinstance(v, tuple) else round(v, 4)


if __name__ == "__main__":
    from multiprocessing import Pool
    jobs = [(n, a, b) for n, (A, B) in GRID.items() for a in A for b in B]
    with Pool(4) as pool:
        values = dict(zip(jobs, pool.map(one, jobs, chunksize=1)))
    out = {n: {"rows": A, "columns": B, "values": [[values[n, a, b] for b in B] for a in A]} for n, (A, B) in GRID.items()}
    out["cushion"] = round(cushion(), 4)
    p = prices()
    out["check"] = {"cavern_336h": round(cavern(72, 2, p[336:672]), 6), "methanol_336h": round(methanol(12, 50, p[336:672]), 6)}
    if "--check" in sys.argv:
        old = json.loads((HERE / "results.json").read_text(encoding="utf-8"))
        flat = lambda x: [z for y in (x.values() if isinstance(x, dict) else x) for z in flat(y)] if isinstance(x, (dict, list)) else [x]
        a, b = flat(out), flat(old)
        bad = sum(abs(x - y) > 1e-3 * max(1, abs(y)) for x, y in zip(a, b)) + abs(len(a) - len(b))
        print(f"{len(a)} numbers solved again, {bad} differ from results.json")
        sys.exit(bool(bad))
    (HERE / "results.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    for n in GRID:
        print(n, *zip(out[n]["rows"], out[n]["values"]), sep="\n  ")
    print(out["cushion"], out["check"])
