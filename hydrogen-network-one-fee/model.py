"""How much must be booked so that one fee pays back a whole hydrogen network?

The fee stays the same from the first year, but the first users are few. An account pays the gap and must be empty again in 2055.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --full 2042 --invest 25 --fee 30
"""
import argparse
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
INVEST = 19.0                                            # billion EUR for the German core network, public and rounded
FIRST, BUILT, LAST = 2025, 2032, 2055                    # first year, last year of building, year in which the account must be empty
WACC, LOAN, CARE = 0.05, 0.03, 0.015                     # BOUND: interest on the network, interest of the account, upkeep as a share of the built network per year
FEE = 25.0                                               # EUR per kWh/h and year, paid at the entry and again at the exit, Bundesnetzagentur
UPPER = 39.4                                             # kWh per kg of hydrogen, upper heating value
YEARS = np.arange(FIRST, LAST + 1)


def costs(invest=INVEST):
    """Million EUR per year. The network is built in equal parts and paid off until the last year."""
    part = invest * 1000 / (BUILT - FIRST + 1)
    built = rest = 0.0
    out = []
    for y in YEARS:
        if y <= BUILT:
            built, rest = built + part, rest + part
        paid = rest / (LAST - y + 1)
        out.append(paid + WACC * rest + CARE * built)
        rest -= paid
    return np.array(out)


def growth(full):
    """Share of all bookings that is reached in each year. It grows in equal steps until the year full."""
    return np.minimum((YEARS - FIRST) / (full - FIRST), 1)


def account(gw, full, fee=FEE, invest=INVEST):
    """Million EUR on the account at the end of each year."""
    level, out = 0.0, []
    for cost, share in zip(costs(invest), growth(full), strict=True):
        level = level * (1 + LOAN) + fee * gw * share - cost
        out.append(level)
    return np.array(out)


def income_needed(full, invest=INVEST):
    """Million EUR per year at full bookings that empty the account in the last year."""
    weight = (1 + LOAN) ** (LAST - YEARS)
    return float((costs(invest) * weight).sum() / (growth(full) * weight).sum())


def booked(full, fee=FEE, invest=INVEST):
    """GW that must be booked, entries and exits together."""
    return income_needed(full, invest) / fee


def fee_kg(hours, fee=FEE):
    """EUR per kg for one entry and one exit that are used for so many full hours per year."""
    return 2 * fee * UPPER / hours


def results():
    need = {str(y): booked(y) for y in (2035, 2040, 2045)}
    plan, late = account(need["2040"], 2040), account(need["2040"], 2045)
    return {"need_gw": need, "fee_late": income_needed(2045) / need["2040"], "fee_less": FEE / 0.7, "lowest": float(plan.min()), "lowest_year": int(YEARS[plan.argmin()]), "left_late": float(late[-1]), "highest_cost": float(costs().max()),
            "eur_kg": {str(h): fee_kg(h) for h in (8000, 6000, 4000, 3000, 2000)}, "years": YEARS.tolist(), "plan": plan.tolist(), "late": late.tolist()}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Bookings that pay back a hydrogen network with one fee")
    a.add_argument("--full", type=int, help="year in which all bookings are reached, 2026 to 2055")
    a.add_argument("--invest", type=float, default=INVEST, help="billion EUR for the network")
    a.add_argument("--fee", type=float, default=FEE, help="EUR per kWh/h and year")
    a = a.parse_args()
    if a.full is None:
        out = results()
        (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    else:
        if not FIRST < a.full <= LAST or a.invest <= 0 or a.fee <= 0:
            raise SystemExit("full must be between 2026 and 2055, invest and fee positive")
        gw = booked(a.full, a.fee, a.invest)
        out = {"gw": gw, "lowest_million_eur": float(account(gw, a.full, a.fee, a.invest).min())}
    print(json.dumps(out, indent=1))
