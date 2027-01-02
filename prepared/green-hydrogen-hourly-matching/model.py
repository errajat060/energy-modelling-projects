"""How much wind does green hydrogen need if power and wind must match in every month, or in every hour?

The EU asks for a match per month until the end of 2029 and per hour from 2030. The model finds the smallest contract with an offshore wind farm
that is enough for the hydrogen of one year. Wind of the 8,760 hours of 2025.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --tonnes 8000 --mw 100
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


PRICE = column("prices_2025.csv", "price_eur_mwh")   # EUR/MWh, Bundesnetzagentur, SMARD.de. Only used in the two-week comparison with GAMS
SPEED = column("wind_2025.csv", "wind_ms")           # m/s at 100 m over the North Sea (54.0 N, 6.5 E), ERA5
MW, TONNES = 100.0, 11000.0                          # electrolyzer and hydrogen per year, from a public plan
KWH = 54.0                                           # BOUND: kWh of power per kg of hydrogen
MONTH = np.repeat(np.arange(12), np.array([31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]) * 24)
TWO_WEEKS = slice(0, 336)


def turbine(speed, hub=110.0, rated=12.5):
    """Output per MW. BOUND: simple power curve from 3 m/s to the rated speed, off above 25 m/s, height exponent 0.14, 12 % losses."""
    v = speed * (hub / 100) ** 0.14
    return 0.88 * np.where((v < 3) | (v > 25), 0, np.minimum((v**3 - 27) / (rated**3 - 27), 1))


WIND = turbine(SPEED)   # MW per MW of contract


def green(contract, rule, mw=MW):
    """Tonnes per year that count as green with a contract over so many MW of wind."""
    w = contract * WIND
    if rule == "hour":
        mwh = np.minimum(w, mw).sum()
    elif rule == "month":
        mwh = sum(min(w[MONTH == m].sum(), mw * (MONTH == m).sum()) for m in range(12))
    else:
        raise ValueError("rule must be 'hour' or 'month'")
    return float(mwh / KWH)


def contract(rule, tonnes=TONNES, mw=MW):
    """Smallest contract in MW, found by halving the interval. None if no contract is large enough."""
    low, high = 0.0, 100 * mw
    if green(high, rule, mw) < tonnes:
        return None
    for _ in range(70):
        mid = (low + high) / 2
        low, high = (mid, high) if green(mid, rule, mw) < tonnes else (low, mid)
    return high


def two_weeks():
    """EUR for 15,000 MWh in two weeks with 100 MW: over the whole time, or in every hour with a contract for 200 MW. The cheapest hours first."""
    p, out = PRICE[TWO_WEEKS], {}
    order = np.argsort(p, kind="stable")
    for rule, limit in (("month", np.full(336, MW)), ("hour", np.minimum(200 * WIND[TWO_WEEKS], MW))):
        use = np.diff(np.r_[0, np.minimum(np.cumsum(limit[order]), 15000.0)])
        out[rule] = float(use @ p[order])
    return out


def results():
    month, hour = contract("month"), contract("hour")
    sizes = list(range(0, 401, 25))
    return {"month": month, "hour": hour, "ratio": hour / month, "calm": int((WIND == 0).sum()), "full": float(WIND.sum()), "same": green(month, "hour"), "two_weeks": two_weeks(),
            "sizes": sizes, "by_month": [green(s, "month") for s in sizes], "by_hour": [green(s, "hour") for s in sizes],
            "tonnes": {str(t): {"month": contract("month", t), "hour": contract("hour", t)} for t in (5000, 7000, 9000, 11000, 13000)}}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Smallest wind contract for green hydrogen")
    a.add_argument("--tonnes", type=float)
    a.add_argument("--mw", type=float, default=MW)
    a = a.parse_args()
    if a.tonnes is None:
        out = results()
        (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    else:
        if a.tonnes <= 0 or a.mw <= 0:
            raise SystemExit("tonnes and mw must be above 0")
        out = {rule: contract(rule, a.tonnes, a.mw) for rule in ("month", "hour")}
    print(json.dumps(out, indent=1))
