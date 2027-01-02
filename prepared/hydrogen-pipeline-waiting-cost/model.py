"""Should a factory buy hydrogen by road until the pipeline comes, or build its own electrolyzer?

All costs over 20 years in the money of today. The model finds the number of years of waiting from which the own plant is cheaper.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --road 8.5 --pipe 4.5 --years 6
"""
import argparse
import csv
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def column(name, key):
    with (HERE / "data" / name).open(encoding="utf-8") as f:
        return np.array([float(r[key]) for r in csv.DictReader(f)])


PRICE = column("prices_2025.csv", "price_eur_mwh")       # EUR/MWh, Bundesnetzagentur, SMARD.de
TONNES = 1000.0                                          # BOUND: t of hydrogen per year, steady
KWH = 54.0                                               # kWh of power per kg
EUR_KW, UPKEEP = 2000.0, 0.03                            # BOUND: cost of the plant, share of it per year for upkeep
RATE, LIFE = np.log(1.07), 20                            # BOUND: 7 % interest per year, years that are compared
ROAD, PIPE = 9.0, 5.0                                    # BOUND: EUR per kg by road and by pipeline
YEARS = 8                                                # from the start of 2026 to 2034, the earliest year that the chamber of commerce names


def own_plant():
    """Building cost in EUR for each kg per year, and running cost in EUR per kg, for a plant that always runs."""
    build = KWH / 8760 * EUR_KW
    return build, KWH * PRICE.mean() / 1000 + UPKEEP * build


def worth(years):
    """EUR today for 1 EUR per year over this time, paid all the time."""
    return (1 - np.exp(-RATE * years)) / RATE


def cost(years, own, road=ROAD, pipe=PIPE):
    """Million EUR today for 20 years of hydrogen, if the pipeline comes after these years."""
    build, run = own_plant()
    rest = worth(LIFE) - worth(years)
    each = build + run * worth(years) + min(run, pipe) * rest if own else road * worth(years) + pipe * rest
    return float(each * TONNES / 1000)


def break_even(road=ROAD, pipe=PIPE):
    """Years of waiting from which the own plant is cheaper. None: never within the 20 years."""
    build, run = own_plant()
    later = max(pipe - run, 0.0)                         # with a pipeline, the plant only keeps running if it is cheaper
    if road - run - later <= 0:
        return None
    need = (build - later * worth(LIFE)) / (road - run - later)
    return 0.0 if need <= 0 else None if need >= worth(LIFE) else float(-np.log(1 - RATE * need) / RATE)


def results():
    build, run = own_plant()
    years = list(range(0, 21, 2))
    return {"mw": TONNES * 1000 * KWH / 8760 / 1000, "build_million": build * TONNES / 1000, "run_eur_kg": float(run), "break_even": {str(r): break_even(float(r)) for r in (7, 8, 9, 11)}, "pipe_4": break_even(pipe=4.0),
            "years": years, "road_million": [cost(y, False) for y in years], "own_million": [cost(y, True) for y in years], "road_2034": cost(YEARS, False), "own_2034": cost(YEARS, True)}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Hydrogen by road or from an own plant until the pipeline comes")
    a.add_argument("--road", type=float, help="EUR per kg of hydrogen by road")
    a.add_argument("--pipe", type=float, default=PIPE, help="EUR per kg of hydrogen by pipeline")
    a.add_argument("--years", type=float, default=YEARS, help="years until the pipeline comes, 0 to 20")
    a = a.parse_args()
    if a.road is None:
        out = results()
        (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    else:
        if not 0 <= a.years <= LIFE or min(a.road, a.pipe) < 0:
            raise SystemExit("years must be between 0 and 20, prices 0 or more")
        out = {"road_million": cost(a.years, False, a.road, a.pipe), "own_million": cost(a.years, True, a.road, a.pipe), "own_plant_cheaper_after_years": break_even(a.road, a.pipe)}
    print(json.dumps(out, indent=1))
