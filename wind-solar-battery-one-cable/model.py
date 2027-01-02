"""How much power is lost if wind, sun and a battery share one cable?

Wind and solar plants rarely run at full power together, so they can share a connection. Uses the weather of all 8,760 hours of 2025 near Cottbus.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --size 1.5 --battery 800 --cells 50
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


WIND, TEMP, SUN = (column("weather_2025.csv", k) for k in ("wind_ms", "temp_c", "sun_wm2"))   # m/s at 100 m, degrees Celsius, W/m2, ERA5
LINE, WIND_MW, SUN_MW = 1000.0, 1000.0, 1500.0           # BOUND: MW of the cable, of wind and of solar plants at size 1
POWER, STORE = 400.0, 1600.0                             # MW and MWh of a battery, public
BACK = 0.90                                              # BOUND: share of the power that the battery gives back
CELLS = 100.0                                            # BOUND: MW of electrolyzers that only use what is left
KWH = 54.0                                               # kWh of power per kg of hydrogen
TWO_WEEKS = slice(3960, 4296)                            # June


def wind():
    """Output of 1 MW. BOUND: hub at 120 m, height exponent 0.14, full power from 11 m/s, 12 % losses."""
    v = WIND * 1.2**0.14
    return 0.88 * np.where((v < 3) | (v > 25), 0, np.minimum((v**3 - 27) / (11**3 - 27), 1))


def solar():
    """Output of 1 MW. BOUND: 14 % losses, 0.4 % less per degree above 25 C."""
    return np.maximum(0.86 * SUN / 1000 * (1 - 0.004 * (TEMP + 0.03 * SUN - 25)), 0)


def plants(size=1.0):
    """MW from wind and sun in every hour."""
    return size * (WIND_MW * wind() + SUN_MW * solar())


def cable(supply, store=STORE, cells=CELLS):
    """MWh that go through the cable, stay without a way out, are used by the electrolyzers, and are lost in the end. The battery works as early as possible."""
    level = sent = extra = used = 0.0
    for s in supply:
        if s > LINE:
            into = min(s - LINE, POWER, (store - level) / BACK) if store else 0.0
            level += BACK * into
            extra += s - LINE - into
            used += min(s - LINE - into, cells)
            sent += LINE
        else:
            out = min(LINE - s, POWER, level)
            level -= out
            sent += s + out
    return {"sent": float(sent), "extra": float(extra), "used": float(used), "lost": float(extra - used)}


def numbers(size, store=STORE, cells=CELLS):
    supply = plants(size)
    made, r = float(supply.sum()), cable(supply, store, cells)
    return {"made_gwh": made / 1000, "no_battery": cable(supply, 0.0)["extra"] / made, "battery": r["extra"] / made, "and_cells": r["lost"] / made, "cell_hours": r["used"] / cells if cells else 0.0, "hydrogen_t": r["used"] / KWH}


def results():
    day = plants(2.0).reshape(-1, 24)[165:169].ravel()
    return {"size": {str(s): numbers(s) for s in (1.0, 1.5, 2.0)}, "alone": {"wind": cable(2 * WIND_MW * wind(), 0.0)["extra"] / float(2 * WIND_MW * wind().sum()), "sun": cable(2 * SUN_MW * solar(), 0.0)["extra"] / float(2 * SUN_MW * solar().sum())},
            "curve": [[s, cable(plants(s), 0.0)["extra"] / float(plants(s).sum()), cable(plants(s))["extra"] / float(plants(s).sum())] for s in np.linspace(0.5, 2.5, 21).tolist()], "two_weeks": cable(plants(2.0)[TWO_WEEKS])["sent"], "four_days": day.tolist()}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Power that is lost behind a shared cable")
    a.add_argument("--size", type=float, help="size of the plants: 1 means 1,000 MW of wind and 1,500 MW of solar plants")
    a.add_argument("--battery", type=float, default=STORE, help="MWh of the battery")
    a.add_argument("--cells", type=float, default=CELLS, help="MW of electrolyzers")
    a = a.parse_args()
    if a.size is None:
        out = results()
        (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    else:
        if a.size <= 0 or a.battery < 0 or a.cells < 0:
            raise SystemExit("size must be positive, battery and cells 0 or more")
        out = numbers(a.size, a.battery, a.cells)
    print(json.dumps(out, indent=1))
