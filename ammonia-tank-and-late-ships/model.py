"""How large must an ammonia tank be if ships are late?

Ships bring a lot at once, but the customers take the same amount every day. The tank must hold enough in the worst case.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --late 10 --ship 20000 --year 900000
"""
import argparse
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
YEAR = 600000.0                                          # t of ammonia per year in a public permit
SHIP = 30000.0                                           # BOUND: t per ship
ENERGY = 5.167                                           # MWh per t of ammonia, lower heating value


def tank(late, ship=SHIP, year=YEAR):
    """Smallest tank in t if every ship can be up to late days behind its plan.

    The stock must last until a late ship comes. It is fullest if a ship on time arrives after a time without any delay.
    """
    return ship + year / 365 * late


def stock(delays, reserve, ship=SHIP, year=YEAR, days=100.0, step=0.25):
    """Times in days and t in the tank. delays: days behind the plan for each ship. The first ship is planned for day 0."""
    flow, gap = year / 365, ship / (year / 365)
    times = np.arange(0, days + step / 2, step)
    come = np.arange(len(delays)) * gap + np.asarray(delays, float)
    return times, reserve + ship * (times[:, None] >= come - 1e-9).sum(1) - flow * times


def numbers(late, ship=SHIP, year=YEAR):
    return {"tank_t": tank(late, ship, year), "energy_gwh": tank(late, ship, year) * ENERGY / 1000, "ships": year / ship, "days_between": ship / (year / 365)}


def results():
    late = np.zeros(8)
    plan = stock(late, YEAR / 365 * 10)
    late[3] = 10
    one = stock(late, YEAR / 365 * 10)
    return {"flow_t_day": YEAR / 365, "large": {str(d): numbers(d) for d in (0, 3, 7, 14)}, "small": {str(d): numbers(d, SHIP / 2) for d in (0, 3, 7, 14)}, "missing_ship_t": tank(SHIP / (YEAR / 365)),
            "days": plan[0][::2].tolist(), "on_time": plan[1][::2].tolist(), "one_late": one[1][::2].tolist()}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Smallest ammonia tank for late ships")
    a.add_argument("--late", type=float, help="days that a ship can be late")
    a.add_argument("--ship", type=float, default=SHIP, help="t per ship")
    a.add_argument("--year", type=float, default=YEAR, help="t per year")
    a = a.parse_args()
    if a.late is None:
        out = results()
        (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    else:
        if a.late < 0 or a.ship <= 0 or a.year <= 0:
            raise SystemExit("late must be 0 or more, ship and year positive")
        out = numbers(a.late, a.ship, a.year)
    print(json.dumps(out, indent=1))
