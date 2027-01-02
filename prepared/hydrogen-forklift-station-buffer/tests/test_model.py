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


def test_one_week_has_five_working_days():
    days = m.week().reshape(7, 24).sum(axis=1)
    assert np.allclose(days, [m.VEHICLES * m.KG] * 5 + [0, 0])


def test_store_never_runs_empty():
    """Plays four weeks with the smallest plant. The store starts full."""
    for store in (50, 100, 200, 400):
        level, rate = float(store), m.peak(store) * 1000 / m.KWH
        for u in np.tile(m.week(), 4):
            level = min(level + rate - u, store)
            assert level > -1e-6


def test_larger_store_needs_a_smaller_plant():
    size = [m.peak(s) for s in (0, 50, 100, 200, 400)]
    assert size == sorted(size, reverse=True) and size[-1] >= m.week().mean() * m.KWH / 1000
    assert np.isclose(m.peak(1e6), m.week().mean() * m.KWH / 1000)


def test_plan_keeps_the_limits_of_the_store():
    use, mw = m.fills()[:336], 1.2
    made = m.plan(m.PRICE[:336], 300.0, mw, use)
    level = 150 + np.cumsum(made - use)
    assert level.min() > -1e-6 and level.max() < 300 + 1e-6 and np.isclose(level[-1], 150)
    assert made.max() <= mw * 1000 / m.KWH + 1e-6


def test_cleanest_hours_cause_least():
    r = json.loads((ROOT / "results" / "results.json").read_text(encoding="utf-8"))["run"]
    assert r["in the cleanest hours"]["co2"] == min(v["co2"] for v in r.values())
    assert r["in the cheapest hours"]["power_eur_kg"] == min(v["power_eur_kg"] for v in r.values())
