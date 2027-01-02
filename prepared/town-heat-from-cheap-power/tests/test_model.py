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


def test_without_a_store_every_hour_is_simple():
    q, p = m.town(), m.PRICE
    power = np.minimum(m.BOILER, q / m.ETA) * (p < m.GAS * m.ETA)
    by_hand = (power * p + (q - m.ETA * power) * m.GAS).sum()
    assert np.isclose(m.plan(0)[0]["eur"], by_hand, rtol=1e-7)


def test_balance():
    v, (power, gas, into, out, level) = m.plan(600, hours=m.TWO_WEEKS)
    assert np.allclose(m.ETA * power + gas + out - into, m.town()[m.TWO_WEEKS])
    assert np.allclose(level, (1 - m.LOSS) * np.roll(level, 1) + into - out, atol=1e-5)
    assert power.max() <= m.BOILER + 1e-6 and level.max() <= 600 + 1e-6


def test_larger_store_is_never_worse():
    cost = [m.plan(s, hours=m.TWO_WEEKS)[0]["eur"] for s in (0, 300, 600)]
    assert cost == sorted(cost, reverse=True)
