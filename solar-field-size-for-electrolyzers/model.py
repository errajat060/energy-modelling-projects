"""How many solar panels does an electrolyzer need, and is the sun alone enough?

Panels are cheaper than electrolyzers, so more panels than electrolyzers can make sense. Uses the weather of all 8,760 hours of 2025 in Brindisi.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --ratio 2 --invest 1200 --grid 70
"""
import argparse
import csv
import json
from pathlib import Path

import numpy as np
from scipy.optimize import minimize_scalar

HERE = Path(__file__).resolve().parent


def column(name, key):
    with (HERE / "data" / name).open(encoding="utf-8") as f:
        return np.array([float(r[key]) for r in csv.DictReader(f)])


TEMP, SUN = column("weather_2025.csv", "temp_c"), column("weather_2025.csv", "sun_wm2")   # degrees Celsius and W/m2, ERA5
KWH = 54.0                                               # kWh of power per kg of hydrogen
RENT = 0.07 / (1 - 1.07**-20)                            # BOUND: 7 % interest, 20 years
PLANT, PANELS = 2000.0, 700.0                            # BOUND: EUR per kW of electrolyzers and of panels. Upkeep 3 % and 1.5 % per year
GRID = 80.0                                              # BOUND: EUR per MWh of renewable power from the grid with all fees
PLAN_MW, PLAN_M3, PLAN_RATIO = 160.0, 260e6, 380 / 220   # MW, cubic metres of hydrogen per year, MW of panels per MW of electrolyzers in a public plan
NEED_HOURS = PLAN_M3 * 0.08988 * KWH / 1000 / PLAN_MW    # full hours per year that this amount needs. 0.08988 kg per normal cubic metre


def solar():
    """Output per MW of panels at 30 degrees to the south. BOUND: 14 % losses, 0.4 % less per degree above 25 C."""
    return np.maximum(0.86 * SUN / 1000 * (1 - 0.004 * (TEMP + 0.03 * SUN - 25)), 0)


def plant(ratio, full=0.0, invest=PLANT, grid=GRID, sun=None):
    """ratio: MW of panels per MW of electrolyzers. full: full hours per year with power from the grid, 0 for none."""
    own = float(np.minimum(ratio * (solar() if sun is None else sun), 1).mean() * 8760)
    hours = max(own, full)
    cost = invest * 1000 * (RENT + 0.03) + PANELS * 1000 * ratio * (RENT + 0.015) + (hours - own) * grid
    return {"ratio": float(ratio), "sun_hours": own, "hours": hours, "eur_kg": cost * KWH / 1000 / hours}


def best(invest=PLANT, sun=None):
    """Ratio with the lowest cost without power from the grid."""
    return float(minimize_scalar(lambda r: plant(r, invest=invest, sun=sun)["eur_kg"], bounds=(0.5, 8), method="bounded", options={"xatol": 1e-10}).x)


def results():
    top, sample = best(), solar()[::26][:336]
    return {"target_t": PLAN_M3 * 0.08988 / 1000, "need_hours": NEED_HOURS, "panel_hours": float(solar().sum()), "ratio": {k: plant(r) for k, r in (("1", 1.0), ("plan", PLAN_RATIO), ("best", top), ("3", 3.0), ("4", 4.0))},
            "with_grid": plant(PLAN_RATIO, NEED_HOURS), "only_grid": plant(0.0, NEED_HOURS)["eur_kg"], "invest": {str(c): plant(PLAN_RATIO, invest=c)["eur_kg"] for c in (1000.0, 1500.0)},
            "best_by_invest": {str(c): best(c) for c in (1000.0, 2000.0, 3000.0)}, "curve": [[r, plant(r)["eur_kg"]] for r in np.linspace(1, 5, 41).tolist()], "sample": plant(best(sun=sample), sun=sample)["eur_kg"]}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Cost of hydrogen from solar power, by the size of the solar field")
    a.add_argument("--ratio", type=float, help="MW of panels per MW of electrolyzers")
    a.add_argument("--invest", type=float, default=PLANT, help="EUR per kW of electrolyzers")
    a.add_argument("--grid", type=float, help="EUR per MWh of power from the grid, or leave it out for solar power only")
    a = a.parse_args()
    if a.ratio is None:
        out = results()
        (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    else:
        if a.ratio <= 0 or a.invest < 0:
            raise SystemExit("ratio must be positive, invest 0 or more")
        out = plant(a.ratio, 0.0 if a.grid is None else NEED_HOURS, a.invest, a.grid or 0.0)
    print(json.dumps(out, indent=1))
