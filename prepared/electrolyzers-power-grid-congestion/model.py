"""Where should electrolyzers stand if the power line from the south of Italy to the north is full?

Two regions and one line, hour by hour for 2025. Plants and demand of the south from Terna, wind and sun from ERA5.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --growth 2.2 --mw 800 --line 4600
"""
import argparse
import csv
import json
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent


def column(name, key):
    with (HERE / "data" / name).open(encoding="utf-8") as f:
        return np.array([float(r[key]) for r in csv.DictReader(f)])


WIND, TEMP, SUN = (column("weather_2025.csv", k) for k in ("wind_ms", "temp_c", "sun_wm2"))   # near Foggia, ERA5
WIND_MW = 3106.6 + 1496.3 + 406.9                        # MW in Puglia, Basilicata and Molise at the end of 2023, Terna
SUN_MW = 3312.7 + 503.6 + 206.0
WIND_HOURS = (6463.7 + 3239.1 + 769.8) * 1000 / WIND_MW  # full hours in 2023, Terna
SUN_HOURS = (4193.3 + 573.0 + 232.9) * 1000 / SUN_MW
NEED = (17809 + 3107 + 1411) / 8.76                      # MW of demand on average, Terna
DAY = 0.15                                               # BOUND: demand is 15 % higher from 8 to 20 h and 15 % lower at night
RATED = 12.0                                             # BOUND: m/s at which the mostly older turbines reach full power
LINE, LINK = 4000.0, 600.0                               # MW from the south to the north for 2028 and a planned link, Terna
MW = 500.0                                               # BOUND: MW of electrolyzers
KWH, EUR_KW, YEAR = 54.0, 2000.0, 0.07 / (1 - 1.07**-20) + 0.03   # kWh per kg. BOUND: EUR per kW, 7 % interest, 20 years, 3 % upkeep


def turbine(speed):
    """Output per MW. BOUND: simple power curve from 3 m/s to the rated speed, off above 25 m/s, 12 % losses."""
    return 0.88 * np.where((speed < 3) | (speed > 25), 0, np.minimum((speed**3 - 27) / (RATED**3 - 27), 1))


def panel():
    """Output per MW. BOUND: 14 % losses, 0.4 % less per degree above 25 C."""
    return np.maximum(0.86 * SUN / 1000 * (1 - 0.004 * (TEMP + 0.03 * SUN - 25)), 0)


SITE = brentq(lambda k: turbine(k * WIND).sum() - WIND_HOURS, 1, 2)   # wind farms stand on windier hills: this factor gives the real full hours
ROOFS = SUN_HOURS / panel().sum()                        # many panels are on roofs and face other directions


def stuck(growth, line=LINE, demand=1.0):
    """MW in every hour that neither the south nor the line can take. growth: plants compared with 2023."""
    hour = np.arange(8760) % 24
    need = demand * NEED * np.where((hour >= 8) & (hour < 20), 1 + DAY, 1 - DAY)
    made = growth * (WIND_MW * turbine(SITE * WIND) + ROOFS * SUN_MW * panel())
    return np.maximum(made - need - line, 0), made, need


def full_hours(growth, mw=MW, line=LINE, demand=1.0):
    """Full hours per year of electrolyzers south of the line that only use what is stuck. North of the line it is always zero."""
    return float(np.minimum(stuck(growth, line, demand)[0], mw).sum() / mw)


def case(growth, mw=MW, line=LINE):
    lost, hours = stuck(growth, line)[0], full_hours(growth, mw, line)
    return {"plants_gw": growth * (WIND_MW + SUN_MW) / 1000, "stuck_twh": float(lost.sum() / 1e6), "stuck_hours": int((lost > 0).sum()), "full_hours": hours, "used_twh": hours * mw / 1e6,
            "plant_eur_kg": EUR_KW * YEAR * KWH / hours if hours > 200 else None}


def two_weeks():
    """First hour of the two weeks in which most power is stuck, with twice the plants."""
    total = np.r_[0, np.cumsum(stuck(2.0)[0])]
    return int(np.argmax(total[336:] - total[:-336]))


def results():
    i = two_weeks()
    lost = stuck(2.0)[0][i:i + 336]
    return {"growth": {str(g): case(g) for g in (1.0, 2.0, 2.5, 3.0, 4.0)}, "with_link_twh": {str(g): case(g, line=LINE + LINK)["stuck_twh"] for g in (2.0, 3.0)}, "size": {str(x): full_hours(3.0, x) for x in (250, 500, 1000, 2000)},
            "demand": {str(x): full_hours(3.0, demand=x) for x in (0.8, 1.2)}, "growth_for_2000": float(brentq(lambda g: full_hours(g) - 2000, 1, 12)),
            "two_weeks": {"first_hour": i, "south": float(np.maximum(lost - MW, 0).sum()), "north": float(lost.sum())}}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Electrolyzers south of a full power line")
    a.add_argument("--growth", type=float, help="wind and solar plants compared with 2023, for example 2")
    a.add_argument("--mw", type=float, default=MW, help="MW of electrolyzers")
    a.add_argument("--line", type=float, default=LINE, help="MW of the line to the north")
    a = a.parse_args()
    if a.growth is None:
        out = results()
        (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    else:
        if a.growth < 0 or a.mw <= 0 or a.line < 0:
            raise SystemExit("growth and line must be 0 or more, mw more than 0")
        out = case(a.growth, a.mw, a.line)
    print(json.dumps(out, indent=1))
