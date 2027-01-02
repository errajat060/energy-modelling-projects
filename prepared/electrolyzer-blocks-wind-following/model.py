"""One large electrolyzer or many small blocks? A plant follows the wind for the 8,760 hours of 2025.

Every block can run between its lowest and its full load. If the wind gives less than the lowest load of one block, nothing runs.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --blocks 4 --lowest 0.2
"""
import argparse
import csv
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
with (HERE / "data" / "wind_2025.csv").open(encoding="utf-8") as f:
    SPEED = np.array([float(r["wind_ms"]) for r in csv.DictReader(f)])   # m/s at 100 m near Papenburg, ERA5
SIZE = 320.0          # MW of the plant, from a public plan
PARK = 500.0          # BOUND: MW of wind farms
LOWEST = 0.25         # BOUND: smallest load of one block, as a share of its full load
KWH = 54.0            # BOUND: kWh of power per kg of hydrogen
TWO_WEEKS = slice(0, 336)


def turbine(speed, hub=120.0, rated=11.0):
    """Output per MW. BOUND: simple power curve from 3 m/s to the rated speed, off above 25 m/s, height exponent 0.14, 12 % losses."""
    v = speed * (hub / 100) ** 0.14
    return 0.88 * np.where((v < 3) | (v > 25), 0, np.minimum((v**3 - 27) / (rated**3 - 27), 1))


WIND = PARK * turbine(SPEED)   # MW in every hour


def follow(n, lowest=LOWEST, size=SIZE, wind=WIND):
    """MW used in every hour by n equal blocks. As many blocks run as the wind can keep above their lowest load."""
    unit = size / n
    on = np.minimum(np.floor(wind / (lowest * unit) + 1e-9), n)
    return np.minimum(wind, on * unit)


def year(n, lowest=LOWEST, size=SIZE):
    used = follow(n, lowest, size)
    run = used > 0
    return {"t": float(used.sum() / KWH), "stopped": int((~run).sum()), "stops": int((run[:-1] & ~run[1:]).sum()), "missed": float(1 - used.sum() / np.minimum(WIND, size).sum())}


def broken(n, lowest=LOWEST):
    """Share of the yearly hydrogen that is lost if one block does not work all year."""
    return 1.0 if n == 1 else float(1 - follow(n - 1, lowest, SIZE * (n - 1) / n).sum() / follow(n, lowest).sum())


def results():
    return {"blocks": {str(n): year(n) for n in (1, 2, 4, 8, 16)}, "broken": {str(n): broken(n) for n in (1, 2, 4, 8, 16)},
            "lowest": {str(s): {str(n): year(n, s)["stopped"] for n in (1, 2, 4, 8, 16)} for s in (0.1, 0.25, 0.4)},
            "two_weeks": {str(n): float(follow(n)[TWO_WEEKS].sum()) for n in (1, 8)}}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Hydrogen and standstill of a plant with n equal blocks")
    a.add_argument("--blocks", type=int)
    a.add_argument("--lowest", type=float, default=LOWEST)
    a = a.parse_args()
    if a.blocks is None:
        out = results()
        (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    else:
        if a.blocks < 1 or not 0 < a.lowest <= 1:
            raise SystemExit("blocks must be 1 or more, lowest must be above 0 and at most 1")
        out = year(a.blocks, a.lowest)
    print(json.dumps(out, indent=1))
