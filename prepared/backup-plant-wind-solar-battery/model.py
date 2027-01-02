"""How large must a backup plant be if wind, sun and a battery supply a steady user?

Linear program for all 8,760 hours of 2025, solved with HiGHS, and a battery that is followed hour by hour.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --times 1.2 --battery 8 --wind 0.7
"""
import argparse
import csv
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import block_array, csr_array, eye_array

HERE = Path(__file__).resolve().parent


def column(name, key):
    with (HERE / "data" / name).open(encoding="utf-8") as f:
        return np.array([float(r[key]) for r in csv.DictReader(f)])


WIND, TEMP, SUN = (column("weather_2025.csv", k) for k in ("wind_ms", "temp_c", "sun_wm2"))   # Cottbus, ERA5
NEED, HOURS = 100.0, 4.0                                 # BOUND: MW needed in every hour, hours of the battery. Its power is NEED
EFF = 0.90                                               # BOUND: the battery gives back 90 % of what it takes
TURBINE, LHV = 0.58, 33.33                               # BOUND: share of the fuel that becomes power. kWh per kg of hydrogen


def turbine(speed, hub=120.0, rated=11.0):
    """Output per MW. BOUND: simple power curve, height exponent 0.14, 12 % losses."""
    v = speed * (hub / 100) ** 0.14
    return 0.88 * np.where((v < 3) | (v > 25), 0, np.minimum((v**3 - 27) / (rated**3 - 27), 1))


def panel():
    """Output per MW. BOUND: 14 % losses, 0.4 % less per degree above 25 C."""
    return np.maximum(0.86 * SUN / 1000 * (1 - 0.004 * (TEMP + 0.03 * SUN - 25)), 0)


AIR, LIGHT = turbine(WIND), panel()


def made(times, wind=0.5):
    """MW from wind and sun. times: energy per year compared with the need. wind: share of the energy from wind."""
    return times * NEED * (wind * AIR / AIR.mean() + (1 - wind) * LIGHT / LIGHT.mean())


def smallest(supply, battery=HOURS):
    """Smallest backup plant in MW, if the weather is known in advance. Variables: into the battery, out of it, level, backup."""
    n = len(supply)
    one, zero, all_hours = eye_array(n), csr_array((n, n)), csr_array(np.ones((n, 1)))
    before = csr_array((np.ones(n), (np.arange(n), (np.arange(n) - 1) % n)), shape=(n, n))   # the first hour follows the last one
    r = linprog(np.r_[np.zeros(3 * n), 1], A_ub=block_array([[one, -one, zero, -all_hours]]), b_ub=supply - NEED, A_eq=block_array([[-EFF * one, one, one - before, csr_array((n, 1))]]), b_eq=np.zeros(n),
                bounds=[(0, NEED)] * (2 * n) + [(0, battery * NEED)] * n + [(0, None)], method="highs")
    if not r.success:
        raise RuntimeError(r.message)
    return float(r.fun)


def energy(supply, battery=HOURS):
    """MWh per year from the backup plant. The battery takes every surplus and gives it back as early as possible. The second year counts."""
    full = battery * NEED
    level = full / 2
    for _ in range(2):
        total = 0.0
        for s in supply:
            if s > NEED:
                level = min(full, level + EFF * min(s - NEED, NEED))
            else:
                out = min(NEED - s, level)
                level -= out
                total += NEED - s - out
    return float(total)


def case(times, battery=HOURS, wind=0.5):
    supply = made(times, wind)
    mw, mwh = smallest(supply, battery), energy(supply, battery)
    return {"mw": mw, "mwh": mwh, "full_hours": mwh / mw if mw > 0 else 0.0, "share": mwh / (NEED * 8760), "hydrogen_t": mwh / TURBINE / LHV}


def hardest():
    """First hour of the two weeks with the least wind and sun."""
    total = np.r_[0, np.cumsum(made(1.0))]
    return int(np.argmin(total[336:] - total[:-336]))


def results():
    i = hardest()
    return {"times": {str(t): case(t) for t in (1.0, 1.5, 2.0)}, "battery": {str(h): case(1.0, h) for h in (0, 12, 24)}, "wind_mw": 0.5 * NEED / AIR.mean(), "sun_mw": 0.5 * NEED / LIGHT.mean(),
            "two_weeks": {"first_hour": i, "mw": smallest(made(1.0)[i:i + 336]), "day_mw": made(1.0)[i:i + 336].reshape(-1, 24).mean(axis=1).tolist()}}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Smallest backup plant for a steady user of 100 MW")
    a.add_argument("--times", type=float, help="energy from wind and sun per year, compared with the need")
    a.add_argument("--battery", type=float, default=HOURS, help="hours of the battery")
    a.add_argument("--wind", type=float, default=0.5, help="share of the energy from wind, 0 to 1")
    a = a.parse_args()
    if a.times is None:
        out = results()
        (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    else:
        if a.times < 0 or a.battery < 0 or not 0 <= a.wind <= 1:
            raise SystemExit("times and battery must be 0 or more, wind between 0 and 1")
        out = case(a.times, a.battery, a.wind)
    print(json.dumps(out, indent=1))
