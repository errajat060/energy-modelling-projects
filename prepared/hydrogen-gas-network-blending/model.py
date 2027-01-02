"""How many homes must a town gas network have to take all the hydrogen from a solar plant?

The sun makes most hydrogen in summer, homes need most gas in winter. The model follows a tank hour by hour through 2025.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --limit 0.1 --tank 1000 --size 2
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


SUN, TEMP = column("weather_2025.csv", "sun_wm2"), column("weather_2025.csv", "temp_c")   # W/m2 and degrees Celsius in Sestu, ERA5
PANELS, CELLS, TANK = 1.0, 0.5, 550.0                    # MW of panels, MW of electrolyzers, kg of hydrogen in the tank (public)
KWH = 54.0                                               # kWh of power per kg of hydrogen
H2_M3, GAS_M3, H2_KG = 10.8 / 3.6, 35.9 / 3.6, 33.33     # lower heating value: kWh per cubic metre of hydrogen and methane, kWh per kg of hydrogen
HOT, WARM = 250.0, 450.0                                 # BOUND: cubic metres of gas per home and year for hot water and cooking, and for heating
TWO_WEEKS = slice(4344, 4680)                            # July


def share(volume):
    """Share of the energy that comes from hydrogen if this share of the volume is hydrogen."""
    return volume * H2_M3 / (volume * H2_M3 + (1 - volume) * GAS_M3)


def made(size=1.0):
    """kg of hydrogen per hour. BOUND: 14 % losses of the panels, 0.4 % less per degree above 25 C. The electrolyzers follow the sun."""
    panels = np.maximum(0.86 * SUN / 1000 * (1 - 0.004 * (TEMP + 0.03 * SUN - 25)), 0)
    return size * np.minimum(PANELS * panels, CELLS) * 1000 / KWH


def home():
    """kWh of gas per home in every hour. BOUND: heating follows the degrees below 16 C of the day, from 6 to 22 h; hot water from 6 to 23 h."""
    h = np.arange(8760) % 24
    cold = np.repeat(np.maximum(16 - TEMP.reshape(-1, 24).mean(axis=1), 0), 24) * ((h >= 6) & (h < 22))
    hot = ((h >= 6) & (h < 23)).astype(float)
    return GAS_M3 * (HOT * hot / hot.sum() + WARM * cold / cold.sum())


def left_over(homes, limit, tank=TANK, size=1.0, hours=slice(None), years=2):
    """kg of hydrogen that find no place. The network takes as much as the limit allows, the rest waits in the tank. The last year counts."""
    kg, room = made(size)[hours], homes * home()[hours] * share(limit) / H2_KG
    level = lost = 0.0
    for _ in range(years):
        lost = 0.0
        for a, b in zip(kg, room, strict=True):
            level = max(level + a - b, 0.0)
            if level > tank:
                lost += level - tank
                level = tank
    return lost


def homes_needed(limit, tank=TANK, size=1.0):
    """Fewest homes that take all the hydrogen."""
    low, high = 0, 2**22
    while high - low > 1:
        mid = (low + high) // 2
        low, high = (low, mid) if left_over(mid, limit, tank, size) <= 1e-9 else (mid, high)
    return high


def homes_two_weeks(limit=0.2):
    """The same for two weeks in July that start with an empty tank, not rounded to whole homes."""
    low, high = 0.0, 1e6
    for _ in range(60):
        mid = (low + high) / 2
        low, high = (low, mid) if left_over(mid, limit, hours=TWO_WEEKS, years=1) <= 0 else (mid, high)
    return high


def results():
    kg, day = made().sum(), home().reshape(-1, 24).sum(axis=1)
    need = {str(v): homes_needed(v) for v in (0.05, 0.1, 0.2)}
    return {"kg": float(kg), "homes": need, "tank": {str(t): homes_needed(0.2, float(t)) for t in (0, 550, 2000)}, "homes_by_the_mean": float(kg / (day.sum() * share(0.2) / H2_KG)),
            "energy": {str(v): share(v) for v in (0.05, 0.1, 0.2)}, "less_energy_per_m3": 1 - (0.2 * 12.75 + 0.8 * 39.82) / 39.82, "lost_with_half": left_over(need["0.2"] // 2, 0.2) / float(kg),
            "summer": float(day[181:243].mean() / day.mean()), "winter": float(day[:59].mean() / day.mean()), "co2_t": float(kg * H2_KG / 1000 * 56.1 * 3.6 / 1000), "two_weeks": homes_two_weeks(),
            "month_kg": [float(x.sum()) for x in np.split(made(), np.cumsum([31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30])[:] * 24)],
            "month_gas": [float(x.sum() / day.sum()) for x in np.split(home(), np.cumsum([31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30]) * 24)]}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Homes that a gas network needs to take solar hydrogen")
    a.add_argument("--limit", type=float, help="highest share of hydrogen by volume, for example 0.1")
    a.add_argument("--tank", type=float, default=TANK, help="kg of hydrogen in the tank")
    a.add_argument("--size", type=float, default=1.0, help="size of the solar plant, 1 is the plant in Sestu")
    a = a.parse_args()
    if a.limit is None:
        out = results()
        (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    else:
        if not 0 < a.limit <= 1 or a.tank < 0 or a.size <= 0:
            raise SystemExit("limit must be between 0 and 1, tank 0 or more, size positive")
        out = {"hydrogen_kg": float(made(a.size).sum()), "share_of_the_energy": share(a.limit), "homes": homes_needed(a.limit, a.tank, a.size)}
    print(json.dumps(out, indent=1))
