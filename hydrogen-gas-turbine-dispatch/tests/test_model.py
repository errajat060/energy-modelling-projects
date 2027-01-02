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
    wrong = [k for k in saved if abs(saved[k] - new[k]) > 1e-5 * max(1, abs(saved[k]))]
    assert not wrong, wrong


def test_no_failed_comparison():
    rows = json.loads((ROOT / "results" / "checks.json").read_text(encoding="utf-8"))
    assert rows and not [r for r in rows if r["result"] == "FAIL"]


def test_plan_is_the_best_of_all_plans():
    """Tries every way to switch the plant on and off in ten hours."""
    price = np.array([40, 95, 30, 120, 90, 60, 20, 150, 10, 99.0])
    cost = m.fuel_price(0.0, 0.0)
    best = 0.0
    for k in range(2**10):
        on = np.array([(k >> i) & 1 for i in range(10)])
        gain = np.maximum(*(m.POWER * x * (price - m.OM) - m.fuel(x) * cost for x in (m.LEAST, 1.0)))
        best = max(best, float((gain * on).sum() - m.START * m.POWER * (np.diff(np.r_[0, on]) == 1).sum()))
    assert np.isclose(m.dispatch(price, cost)[1], best)


def test_money_of_the_plan():
    cost = m.fuel_price(0.5, 3.0)
    load, earned = m.dispatch(m.PRICE, cost)
    on = load > 0
    by_hand = (m.POWER * load * (m.PRICE - m.OM) - np.where(on, m.fuel(load), 0) * cost).sum() - m.START * m.POWER * (np.diff(np.r_[0, on]) == 1).sum()
    assert np.isclose(earned, by_hand)
    assert set(np.unique(load)) <= {0.0, m.LEAST, 1.0}


def test_efficiency():
    assert np.isclose(m.POWER / m.fuel(1.0), m.ETA)
    assert np.isclose(0.5 * m.POWER / m.fuel(0.5), m.ETA * m.HALF)


def test_pure_fuels():
    assert m.share(0) == 0 and m.share(1) == 1
    assert np.isclose(m.fuel_price(0.5, m.results()["even_eur_kg"]), m.fuel_price(0.0, 0.0))


def test_dear_fuel_never_helps():
    earned = [m.year(0.5, h)["earned_eur"] for h in (2, 3, 4, 6)]
    assert earned == sorted(earned, reverse=True)
