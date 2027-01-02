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
    wrong = [k for k in saved if "day_ahead" not in k and "turns" not in k and abs(saved[k] - new[k]) > 1e-5 * max(1, abs(saved[k]))]
    assert not wrong, wrong


def test_no_failed_comparison():
    rows = json.loads((ROOT / "results" / "checks.json").read_text(encoding="utf-8"))
    assert rows and not [r for r in rows if r["result"] == "FAIL"]


def test_balance_of_the_store():
    p = m.PRICE[m.TWO_WEEKS]
    made, into, taken = m.plan(p, 500.0, 250.0, 250.0)
    level = 250 + np.cumsum((1 - m.LOSS) * into - taken)
    assert np.allclose(made - into + taken, m.NEED) and level.min() > -1e-6 and level.max() < 500 + 1e-6 and level[-1] > 250 - 1e-6


def test_store_that_cannot_help():
    """With the same price in every hour, a store saves nothing."""
    p = np.full(48, 50.0)
    made, into, _ = m.plan(p, 100.0, 0.0, 0.0)
    assert np.isclose(m.bill(made, into, p), 48 * m.NEED * m.KWH * 50) and np.allclose(into, 0)


def test_larger_store_is_never_worse():
    cost = [m.two_weeks(s) for s in (50.0, 200.0, 500.0)]
    assert cost == sorted(cost, reverse=True)
