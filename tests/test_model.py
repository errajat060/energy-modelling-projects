"""Checks of the model itself: balances, limits, simple cases and the stored results."""
import json
from dataclasses import replace
from pathlib import Path
import sys

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from model import Plant, money, perfect, read_data, rolling
from run_all import HORIZONS, TANKS, case

PRICE, SOLAR = read_data()
A = slice(3840, 3936)
ROWS = {(r["tank_kg"], r["horizon_h"], r["value_eur_kg"]): r for r in json.loads((ROOT / "results" / "results.json").read_text(encoding="utf-8"))}


def test_data_is_the_whole_year():
    assert len(PRICE) == len(SOLAR) == 8760 and SOLAR.max() == 1 and SOLAR.min() >= 0 and np.isfinite(PRICE).all()


@pytest.mark.parametrize("horizon", [1, 6, 24])
def test_energy_and_hydrogen_balance(horizon):
    p, price, solar = Plant(), PRICE[A], SOLAR[A]
    r = rolling(p, price, solar, horizon)
    assert np.allclose(r["buy"] + r["solar"] + r["discharge"], r["electrolyzer"] + r["charge"] + r["sell"], atol=1e-6)
    tank = np.concatenate([[60], r["tank"]])
    assert np.allclose(np.diff(tank), r["electrolyzer"] / 52 - 5, atol=1e-6)
    battery = np.concatenate([[250], r["battery"]])
    assert np.allclose(np.diff(battery), 0.95 * r["charge"] - r["discharge"] / 0.95, atol=1e-6)
    assert min(v.min() for v in r.values()) > -1e-6
    assert r["tank"].max() <= 120 + 1e-6 and r["battery"].max() <= 500 + 1e-6 and r["electrolyzer"].max() <= 500 + 1e-6
    assert (r["solar"] <= solar * 800 + 1e-6).all()


def test_hand_calculation_without_any_storage():
    p = Plant(solar_kw=0, battery_kwh=0, battery_kw=0, start_share=0, tank_kg=0)
    price = np.array([50.0, 100.0])
    assert money(p, price, perfect(p, price, np.zeros(2))).sum() == pytest.approx(260 * (110 + 160) / 1000)


def test_plan_over_everything_equals_perfect_knowledge():
    p, price, solar = Plant(), PRICE[A], SOLAR[A]
    assert money(p, price, rolling(p, price, solar, 96)).sum() == pytest.approx(money(p, price, perfect(p, price, solar)).sum(), abs=1e-4)


def test_very_negative_price_does_not_give_endless_money():
    p = Plant()
    r = perfect(p, np.full(6, -200.0), np.zeros(6))
    assert r["buy"].max() <= 750 + 1e-6 and r["sell"].max() < 1e-6


def test_perfect_knowledge_of_the_year():
    assert case((120, 0, 0.0))["cost_eur"] == pytest.approx(ROWS[120, 0, 0.0]["cost_eur"], abs=0.01)


def test_stored_results_make_sense():
    assert len(ROWS) == 65
    for t in TANKS:
        bills = [ROWS[t, h, 0.0]["cost_eur"] for h in HORIZONS]
        assert bills == sorted(bills, reverse=True) and bills[-1] >= ROWS[t, 0, 0.0]["cost_eur"]


def test_programs_agree():
    rows = (ROOT / "results" / "tools.csv").read_text(encoding="utf-8").split("\n")[1:]
    costs = [float(r.split(",")[-3]) for r in rows if r.strip()]
    week = slice(3840, 4008)
    here = money(Plant(), PRICE[week], perfect(Plant(), PRICE[week], SOLAR[week].round(8))).sum()
    assert len(costs) >= 5 and max(abs(c - here) for c in costs) < 1e-5
