"""How much hydrogen is left when ammonia is split and the heat comes from its own hydrogen?

An energy balance with the heat values of the NIST Chemistry WebBook, and the store between a steady plant and a demand that changes with the season.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --out 200 --loss 0.15 --tonnes 100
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


DAY = 28.0                                               # t of ammonia per day, a public test plant
M_NH3, M_H2 = 17.031, 2.016                              # g per mol
YIELD = 1.5 * M_H2 / M_NH3                               # kg of hydrogen in 1 kg of ammonia
LHV = 119.96                                             # MJ per kg of hydrogen, lower heating value
WARM_UP = 1.370 + 0.122                                  # MJ per kg of ammonia: boil it at -33 C and warm the gas to 25 C
SPLIT = 45.90 / M_NH3                                    # MJ per kg of ammonia, heat of the reaction at 25 C, NIST
SHOMATE = {"N2": (28.98641, 1.853978, -9.647459, 16.63537, 0.000117), "H2": (33.066178, -11.363417, 11.432816, -2.772874, -0.158558)}   # heat capacity, NIST, from 298 K
CASES = {"no losses": (25.0, 0.0), "good": (100.0, 0.05), "usual": (150.0, 0.10), "poor": (250.0, 0.20)}   # BOUND: degrees Celsius of the gases that leave, share of the heat that is lost
SWING = 0.4                                              # BOUND: demand is 40 % above the mean in winter and 40 % below in summer


def warm(gas, celsius):
    """kJ per mol to warm the gas from 25 C."""
    a, b, c, d, e = SHOMATE[gas]
    f = lambda t: a * t + b * t**2 / 2 + c * t**3 / 3 + d * t**4 / 4 - e / t
    return f((celsius + 273.15) / 1000) - f(0.29815)


def heat(out):
    """MJ per kg of ammonia if nitrogen and hydrogen leave at this temperature. Everything above it is used again."""
    return WARM_UP + SPLIT + (0.5 * warm("N2", out) + 1.5 * warm("H2", out)) / M_NH3


def burned(out, loss):
    """Share of the hydrogen that must be burned to make the heat."""
    return heat(out) / (1 - loss) / (YIELD * LHV)


def season(swing=SWING):
    """Use per day over the mean use, highest on the first day of the year."""
    return 1 + swing * np.cos(2 * np.pi * np.arange(365) / 365)


def store(use):
    """Smallest store in days of mean use, if the plant runs steadily and the store ends as full as it started."""
    level = np.r_[0, np.cumsum(use.mean() - use)]
    return float(level.max() - level.min())


def split(tonnes, out, loss):
    inside, part = tonnes * YIELD, burned(out, loss)
    return {"out_c": out, "heat_loss": loss, "heat_mj_kg": heat(out) / (1 - loss), "burned": part, "left_t_day": inside * (1 - part), "energy_left": (1 - part)}


def results():
    return {"inside_t_day": DAY * YIELD, "yield": YIELD, "cases": {k: split(DAY, *v) for k, v in CASES.items()}, "heat_kwh_kg": heat(150.0) / YIELD / 3.6,
            "parts_mj_kg": {"boil and warm up": WARM_UP, "split": SPLIT, "gases leave at 150 C": heat(150.0) - heat(25.0)}, "store_days": {str(s): store(season(s)) for s in (0.2, 0.4, 0.6)}}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Hydrogen that is left from ammonia")
    a.add_argument("--out", type=float, help="degrees Celsius of the gases that leave")
    a.add_argument("--loss", type=float, default=0.10, help="share of the heat that is lost")
    a.add_argument("--tonnes", type=float, default=DAY, help="t of ammonia per day")
    a = a.parse_args()
    if a.out is None:
        out = results()
        (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    else:
        if not 25 <= a.out <= 600 or not 0 <= a.loss < 1 or a.tonnes <= 0:
            raise SystemExit("out must be between 25 and 600 C, loss between 0 and 1, tonnes positive")
        out = split(a.tonnes, a.out, a.loss)
    print(json.dumps(out, indent=1))
