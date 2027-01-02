"""How much of a steady hydrogen need can wind and sun cover, and how much does a store help?

Wind and solar plants make as much power per year as the need takes. The model follows a store through all 8,760 hours of 2025.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --hours 36 --sun 0.4 --size 2.5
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


SPEED, TEMP, SUN = (column("weather_2025.csv", k) for k in ("wind_ms", "temp_c", "sun_wm2"))   # m/s at 100 m, degrees Celsius, W/m2. ERA5
KWH = 54.0                                               # kWh of power per kg of hydrogen
TONNES = 12500.0                                         # BOUND: t of hydrogen per year, the same in every hour
SIZE = 2.0                                               # BOUND: electrolyzers twice as large as the mean need
TWO_WEEKS = slice(0, 336)


def wind():
    """Output per MW. BOUND: simple curve from 3 to 11 m/s, hub at 120 m, off above 25 m/s, 12 % losses."""
    v = SPEED * 1.2**0.14
    return 0.88 * np.where((v < 3) | (v > 25), 0, np.minimum((v**3 - 27) / (11.0**3 - 27), 1))


def solar():
    """Output per MW of panels at 30 degrees to the south. BOUND: 14 % losses, 0.4 % less per degree above 25 C."""
    return np.maximum(0.86 * SUN / 1000 * (1 - 0.004 * (TEMP + 0.03 * SUN - 25)), 0)


def made(part, size=SIZE):
    """Hydrogen per hour over the mean need. part: share of the power that comes from the sun."""
    sun, air = solar(), wind()
    return np.minimum(part * sun / sun.mean() + (1 - part) * air / air.mean(), size)


def covered(part, hours, size=SIZE, cut=slice(None), years=2):
    """Share of the need that is met with a store for this many hours. The second year starts with what the first one left."""
    made_ = made(part, size)[cut]
    level = met = 0.0
    for _ in range(years):
        met = 0.0
        for x in made_:
            level += x
            use = min(1.0, level)
            met += use
            level = min(level - use, hours)
    return float(met / len(made_))


def results():
    sun, air, mw = solar(), wind(), TONNES / 8760 * KWH
    parts = (0.0, 0.25, 0.5, 0.75, 1.0)
    return {"mean_mw": mw, "sun_mw": 0.5 * mw / sun.mean(), "wind_mw": 0.5 * mw / air.mean(), "day_t": TONNES / 365, "store": {str(h): covered(0.5, h) for h in (0, 6, 12, 24, 48, 168)},
            "sun_part": {str(p): {str(h): covered(p, h) for h in (0, 24)} for p in parts}, "size": {str(s): covered(0.5, 24, s) for s in (1.5, 2.0, 3.0)}, "used": float(made(0.5).mean()),
            "two_weeks": covered(0.5, 24, cut=TWO_WEEKS, years=1) * 336}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Share of a steady hydrogen need covered by wind and sun")
    a.add_argument("--hours", type=float, help="hours of the need that fit into the store")
    a.add_argument("--sun", type=float, default=0.5, help="share of the power from the sun")
    a.add_argument("--size", type=float, default=SIZE, help="electrolyzers over the mean need")
    a = a.parse_args()
    if a.hours is None:
        out = results()
        (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    else:
        if a.hours < 0 or not 0 <= a.sun <= 1 or a.size <= 0:
            raise SystemExit("hours must be 0 or more, sun between 0 and 1, size positive")
        out = {"covered": covered(a.sun, a.hours, a.size), "store_t": a.hours * TONNES / 8760}
    print(json.dumps(out, indent=1))
