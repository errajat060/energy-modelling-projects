"""How long do trucks wait at a hydrogen station, and how much hydrogen must it store?

Queue with random arrivals (Erlang C), and a store that is filled evenly all day.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --dispensers 4 --minutes 15 --trucks 80
"""
import argparse
import json
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
DAY, FILL = 2000.0, 40.0                                 # kg per day of one planned station (public). BOUND: kg per truck
MINUTES = 20.0                                           # BOUND: minutes per truck at the dispenser, on average
SHAPE = np.array([1] * 6 + [12] * 3 + [2] * 7 + [12] * 3 + [2] * 3 + [1] * 2) / 100   # BOUND: share of the trucks in every hour, two rush times


def wait(per_hour, dispensers, minutes=MINUTES):
    """Mean minutes in the queue and the chance to wait. None: more trucks come than the station can fill."""
    a = per_hour * minutes / 60                          # trucks at the dispensers on average
    if a >= dispensers:
        return None, 1.0
    last = a**dispensers / math.factorial(dispensers) * dispensers / (dispensers - a)
    chance = last / (sum(a**k / math.factorial(k) for k in range(dispensers)) + last)
    return chance / (dispensers * 60 / minutes - per_hour) * 60, chance


def store(shape=SHAPE, day=DAY):
    """Smallest store in kg if hydrogen arrives evenly all day, and its level at the start of every hour."""
    level = np.r_[0, np.cumsum(day / 24 - day * shape)]
    return float(level.max() - level.min()), (level - level.min()).tolist()


def simulate(per_hour, dispensers, minutes=MINUTES, trucks=400_000, seed=1):
    """The same queue, truck by truck, with random numbers. Mean minutes in the queue."""
    rng = np.random.default_rng(seed)
    come = np.cumsum(rng.exponential(60 / per_hour, trucks))
    fill = rng.exponential(minutes, trucks)
    free, total = [0.0] * dispensers, 0.0                # time at which each dispenser is free again
    for t, f in zip(come.tolist(), fill.tolist(), strict=True):
        i = free.index(min(free))
        start = max(t, free[i])
        total += start - t
        free[i] = start + f
    return total / trucks


def results():
    trucks = DAY / FILL
    rush = trucks * float(SHAPE.max())
    size, level = store()
    daytime = np.r_[np.zeros(6), np.ones(12), np.zeros(6)] / 12
    out = {str(c): dict(zip(("minutes", "chance"), wait(rush, c), strict=True)) for c in (3, 4, 5)}
    return {"trucks": trucks, "rush": rush, "dispensers": out, "two_stations": dict(zip(("minutes", "chance"), wait(rush / 2, 2), strict=True)),
            "traffic": {str(n): {str(c): wait(n, c)[0] for c in (3, 4, 5)} for n in (4, 5, 6, 7, 8)}, "store_kg": size, "store_daytime_kg": store(daytime)[0], "level": level}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Waiting time of trucks at a hydrogen station")
    a.add_argument("--dispensers", type=int, help="number of dispensers")
    a.add_argument("--minutes", type=float, default=MINUTES, help="minutes per truck at the dispenser")
    a.add_argument("--trucks", type=float, default=DAY / FILL, help="trucks per day, 12 %% of them come in each rush hour")
    a = a.parse_args()
    if a.dispensers is None:
        out = results()
        (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    else:
        if a.dispensers < 1 or a.minutes <= 0 or a.trucks <= 0:
            raise SystemExit("all values must be more than 0")
        minutes, chance = wait(a.trucks * float(SHAPE.max()), a.dispensers, a.minutes)
        out = {"minutes_in_the_queue": minutes, "chance_to_wait": chance, "store_kg": store(day=a.trucks * FILL)[0]}
        if minutes is None:
            out["note"] = "More trucks come in the rush hour than the station can fill. The queue grows."
    print(json.dumps(out, indent=1))
