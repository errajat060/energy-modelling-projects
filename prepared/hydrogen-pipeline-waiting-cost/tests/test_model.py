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


def test_costs_are_equal_at_the_break_even():
    for road in (7.0, 8.0, 9.0, 11.0):
        y = m.break_even(road)
        assert np.isclose(m.cost(y, True, road), m.cost(y, False, road))
        assert m.cost(y + 1, True, road) < m.cost(y + 1, False, road)


def test_costs_month_by_month():
    """Adds up small steps in time instead of using the formula."""
    build, run = m.own_plant()
    t = (np.arange(240_000) + 0.5) / 12_000
    value = 1.07**-t / 12_000
    road = (np.where(t < 8, 9.0, 5.0) * value).sum()
    own = build + (np.where(t < 8, run, min(run, 5.0)) * value).sum()
    assert np.isclose(road, m.cost(8, False), rtol=1e-6) and np.isclose(own, m.cost(8, True), rtol=1e-6)


def test_cheap_road_never_needs_an_own_plant():
    assert m.break_even(road=5.0) is None
    assert m.break_even(road=5.3) is None


def test_dear_pipeline_keeps_the_plant_running():
    build, run = m.own_plant()
    assert np.isclose(m.cost(4, True, pipe=20.0), build + run * m.worth(20))
