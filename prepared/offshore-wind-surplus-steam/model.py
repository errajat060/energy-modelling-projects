"""How much of a steady need does a contract for wind power cover, and what is the surplus worth as steam?

The surplus goes to the market or through an electric boiler into steam, whichever brings more. Uses all 8,760 hours of 2025.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --contract 250 --boiler 100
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


PRICE = column("prices_2025.csv", "price_eur_mwh")       # EUR/MWh, Bundesnetzagentur, SMARD.de
LAND = column("wind_2025.csv", "wind_ms")                # m/s at 100 m in Papenburg, ERA5
NEED = 100.0                                             # BOUND: MW, the same in every hour
HOURS = 3700.0                                           # BOUND: full hours per year at sea
CO2_MWH = 56.1 * 3.6 / 1000                              # t of CO2 per MWh of natural gas, IPCC
STEAM = 0.99 / 0.92 * (35.0 + CO2_MWH * 80.0)            # EUR that 1 MWh of power is worth as steam. BOUND: gas 35 EUR/MWh, CO2 80 EUR/t, electric boiler 99 %, gas boiler 92 %
BOILER = 150.0 * 1000 * (0.07 / (1 - 1.07**-20) + 0.03)  # EUR per MW and year. BOUND: 150 EUR per kW, 7 % interest, 20 years, 3 % upkeep
TWO_WEEKS = slice(0, 336)


def turbine(v):
    """Output per MW. BOUND: simple curve from 3 m/s to 12 m/s, off above 25 m/s, 12 % losses."""
    return 0.88 * np.where((v < 3) | (v > 25), 0, np.minimum((v**3 - 27) / (12.0**3 - 27), 1))


FACTOR = float(brentq(lambda k: turbine(k * LAND).sum() - HOURS, 1, 2))   # BOUND: the wind at sea follows the wind on land, only stronger
SEA = turbine(FACTOR * LAND)


def surplus(contract, boiler, hours=slice(None), fee=0.0):
    """EUR from the power that the site does not need. It is switched off when market and steam both lose money."""
    price, extra = PRICE[hours], np.maximum(contract * SEA[hours] - NEED, 0)
    worth = np.maximum(STEAM - fee, 0)
    steam = np.where(np.maximum(price, 0) < worth, np.minimum(extra, boiler), 0)
    return float(steam.sum() * worth + ((extra - steam) * np.maximum(price, 0)).sum()), steam, extra


def best_boiler(contract, fee=0.0):
    """MW of the electric boiler that earns most, in steps of 1 MW, and what it earns in EUR per year."""
    without, _, extra = surplus(contract, 0.0)
    sizes = np.arange(0, int(np.ceil(extra.max())) + 1, 1.0)
    gain = [surplus(contract, b, fee=fee)[0] - without - b * BOILER for b in sizes]
    return float(sizes[int(np.argmax(gain))]), float(max(gain))


def contract_of(mw, boiler=None, fee=0.0):
    if boiler is None:
        boiler = best_boiler(mw, fee)[0]
    market, _, extra = surplus(mw, 0.0)
    money, steam, _ = surplus(mw, boiler, fee=fee)
    some = extra.sum() > 0
    return {"cover": float(np.minimum(mw * SEA, NEED).sum() / NEED / 8760), "surplus_gwh": float(extra.sum() / 1000), "market_eur_mwh": float(market / extra.sum()) if some else None, "boiler_mw": boiler,
            "with_steam_eur_mwh": float(money / extra.sum()) if some else None, "gain_eur": float(money - market - boiler * BOILER), "steam_gwh": float(steam.sum() / 1000), "co2_t": float(steam.sum() * 0.99 / 0.92 * CO2_MWH)}


def results():
    extra = surplus(200, 0.0)[2]
    mw, gain = best_boiler(200, 20.0)
    return {"mean_price": float(PRICE.mean()), "steam_eur_mwh": STEAM, "factor": FACTOR, "contract": {str(c): contract_of(c) for c in (100, 150, 200, 300, 400)}, "fee_20": {"boiler_mw": mw, "gain_eur": gain},
            "zero_or_less": float(extra[PRICE <= 0].sum() / extra.sum()), "below_steam": float(extra[PRICE < STEAM].sum() / extra.sum()), "two_weeks": surplus(200, 76.0, TWO_WEEKS)[0]}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Cover of a steady need by wind power, and the value of the surplus")
    a.add_argument("--contract", type=float, help="MW of wind power in the contract")
    a.add_argument("--boiler", type=float, help="MW of the electric boiler, or leave it out for the best size")
    a.add_argument("--fee", type=float, default=0.0, help="EUR/MWh of fees on the power of the boiler")
    a = a.parse_args()
    if a.contract is None:
        out = results()
        (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    else:
        if a.contract <= 0 or a.fee < 0 or (a.boiler is not None and a.boiler < 0):
            raise SystemExit("contract must be positive, boiler and fee 0 or more")
        out = contract_of(a.contract, a.boiler, a.fee)
    print(json.dumps(out, indent=1))
