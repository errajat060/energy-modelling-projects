"""Tests of the model. Run: python -m pytest -q"""
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import model as m


def numbers(x, path=""):
    for k, v in x.items() if isinstance(x, dict) else enumerate(x):
        if isinstance(v, (dict, list)):
            yield from numbers(v, f"{path}/{k}")
        else:
            yield f"{path}/{k}", v


def test_saved_results_are_up_to_date():
    saved = dict(numbers(json.loads((ROOT / "results" / "results.json").read_text(encoding="utf-8"))))
    new = dict(numbers(json.loads(json.dumps(m.results()))))
    assert saved.keys() == new.keys()
    wrong = [k for k in saved if saved[k] != new[k] and abs(saved[k] - new[k]) > 1e-5 * max(1, abs(saved[k]))]
    assert not wrong, wrong


def test_no_failed_comparison():
    rows = json.loads((ROOT / "results" / "checks.json").read_text(encoding="utf-8"))
    assert rows and not [r for r in rows if r["result"] == "FAIL"]


def test_account_is_empty_in_the_last_year():
    for full in (2035, 2040, 2045):
        assert abs(m.account(m.booked(full), full)[-1]) < 1e-6


def test_network_is_paid_off():
    """Without interest and upkeep, the costs add up to the investment."""
    interest = m.WACC, m.CARE
    try:
        m.WACC = m.CARE = 0.0
        assert np.isclose(m.costs().sum(), m.INVEST * 1000)
    finally:
        m.WACC, m.CARE = interest


def test_later_bookings_need_more():
    x = [m.booked(y) for y in (2030, 2035, 2040, 2045, 2055)]
    assert x == sorted(x)


def test_fee_and_bookings_trade_off():
    assert np.isclose(m.booked(2040, fee=50), m.booked(2040) / 2)
    assert np.isclose(m.booked(2040, invest=38), m.booked(2040) * 2)


def test_fee_per_kg_by_hand():
    """25 EUR at the entry and 25 EUR at the exit for 4,000 kWh, and 39.4 kWh in one kg."""
    assert np.isclose(m.fee_kg(4000), 50 / 4000 * 39.4)
