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


def test_both_ways_cost_the_same_at_the_distance():
    for day in (10000.0, 50000.0):
        for truck in (350.0, 1000.0):
            km, (liquid, gas) = m.distance(day, truck), m.before(day)
            assert np.isclose(liquid + 2 * m.ROAD * km / m.LOAD["liquid"], gas + 2 * m.ROAD * km / truck)


def test_compressor_needs_more_than_the_ideal_machine():
    """No machine can use less power than compression at a constant temperature."""
    least = 4.1242 * 303.15 * np.log(500 / 30) / 3600
    assert least < m.squeeze() < 2.5 * least
    assert m.squeeze(stages=5) < m.squeeze(stages=3) < m.squeeze(stages=1)


def test_known_costs_of_the_liquefier():
    assert np.isclose(m.liquefier(6000), 50) and np.isclose(m.liquefier(200000), 800)


def test_direction():
    assert m.distance(50000, 1000) < m.distance(10000, 1000)
    assert m.distance(10000, 1000, road=3.0) < m.distance(10000, 1000, road=2.0)
