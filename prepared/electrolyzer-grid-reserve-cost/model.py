"""What does a reserve for the grid cost an electrolyzer? Prices of the 8,760 hours of 2025.

A plant that promises "I can use less" must run, also when power is dear. A plant that promises "I can use more" must stand still, also when
power is cheap. The model adds up the money that is lost by waiting in this way. This is the lowest price for the plant, not what the market pays.
Values marked BOUND are assumptions. Run: python model.py, or with your own value: python model.py --hydrogen 4.5
"""
import argparse
import csv
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
with (HERE / "data" / "prices_2025.csv").open(encoding="utf-8") as f:
    PRICE = np.array([float(r["price_eur_mwh"]) for r in csv.DictReader(f)])   # EUR/MWh, Bundesnetzagentur, SMARD.de
HYDROGEN = 5.0        # BOUND: EUR per kg that the customer pays
KWH = 54.0            # BOUND: kWh of power per kg of hydrogen
BLOCK = 4             # hours: in Germany, reserve is sold in blocks of four hours
TWO_WEEKS = slice(0, 336)


def waiting(hydrogen=HYDROGEN, price=PRICE):
    """EUR lost per MW in every block: for the promise to use less, and for the promise to use more."""
    gain = (hydrogen * 1000 / KWH - price).reshape(-1, BLOCK)   # EUR per MWh of power turned into hydrogen
    return np.maximum(-gain, 0).sum(1), np.maximum(gain, 0).sum(1)


def year(hydrogen=HYDROGEN):
    """EUR per MW and hour for three rules: always less, always more, or the cheaper promise in every block."""
    less, more = waiting(hydrogen)
    best = np.minimum(less, more)
    return {"less": float(less.sum() / len(PRICE)), "more": float(more.sum() / len(PRICE)), "best": float(best.sum() / len(PRICE)), "free": float((best == 0).mean()),
            "worth": hydrogen * 1000 / KWH, "hours": int((PRICE < hydrogen * 1000 / KWH).sum())}


def by_hour(hydrogen=HYDROGEN):
    """The same for the six blocks of the day (UTC, the first one starts at 23:00 of the day before)."""
    return [float(x) for x in np.minimum(*waiting(hydrogen)).reshape(-1, 24 // BLOCK).mean(0) / BLOCK]


def results():
    return {"hydrogen": {str(h): year(h) for h in (3.0, 4.0, 5.0, 6.0, 7.0, 8.0)}, "by_block": by_hour(), "two_weeks": float(np.minimum(*waiting())[:84].sum())}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Lowest price of a grid reserve from an electrolyzer")
    a.add_argument("--hydrogen", type=float, help="EUR per kg")
    a = a.parse_args()
    if a.hydrogen is None:
        out = results()
        (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    else:
        if a.hydrogen <= 0:
            raise SystemExit("hydrogen must be above 0")
        out = year(a.hydrogen)
    print(json.dumps(out, indent=1))
