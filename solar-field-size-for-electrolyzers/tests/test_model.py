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


def test_best_ratio_is_better_than_its_neighbours():
    r = m.best()
    assert all(m.plant(r)["eur_kg"] <= m.plant(r + d)["eur_kg"] for d in (-0.5, -0.1, 0.1, 0.5))


def test_small_field_by_hand():
    """One MW of panels never makes more than one MW, so nothing is cut off."""
    assert m.solar().max() < 1
    assert np.isclose(m.plant(1.0)["sun_hours"], m.solar().sum())


def test_hours_that_the_plan_needs():
    """260 million cubic metres with 0.08988 kg each, 54 kWh per kg, 160 MW."""
    assert np.isclose(m.NEED_HOURS, 260e6 * 0.08988 * 54 / 1000 / 160)
    assert m.plant(4.0)["sun_hours"] < m.NEED_HOURS


def test_dear_electrolyzers_want_more_panels():
    x = [m.best(c) for c in (1000, 2000, 3000)]
    assert x == sorted(x)


def test_grid_only():
    cost = (m.PLANT * 1000 * (m.RENT + 0.03) + m.NEED_HOURS * m.GRID) * 0.054 / m.NEED_HOURS
    assert np.isclose(m.results()["only_grid"], cost)
