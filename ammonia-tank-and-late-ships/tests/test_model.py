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


def test_reserve_is_just_enough():
    """One ship is as late as it can be. The tank is then empty just before it comes."""
    for late in (3, 7, 14):
        delays = np.zeros(8)
        delays[3] = late
        level = m.stock(delays, m.YEAR / 365 * late, step=0.25)[1]
        assert level.min() >= 0 and level.min() <= m.YEAR / 365 * 0.25 + 1e-6


def test_random_delays_never_break_the_tank():
    draw = np.random.default_rng(1)
    for late in (3, 7, 14):
        for _ in range(200):
            level = m.stock(draw.uniform(0, late, 8), m.YEAR / 365 * late)[1]
            assert level.min() >= -1e-6 and level.max() <= m.tank(late) + 1e-6


def test_punctual_ships_need_one_load():
    assert m.tank(0) == m.SHIP


def test_missing_ship():
    """A ship that is late by one full interval counts as a second load."""
    assert np.isclose(m.results()["missing_ship_t"], 2 * m.SHIP)
