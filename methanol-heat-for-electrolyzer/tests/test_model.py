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


def test_mass_balance():
    """CO2 + 3 H2 gives CH3OH + H2O."""
    assert np.isclose(44.009 + 3 * m.H2, m.METHANOL + m.WATER, atol=0.02)


def test_steam_by_hand():
    """3 kmol of water for 1 kmol of methanol."""
    assert np.isclose(m.NEED, 3 * 18.015 * (2745.9 - 84) / 3600 / 32.042)


def test_heat_of_the_reaction_from_heats_of_formation():
    formed = 393.52 - 200.94 - 241.826
    assert abs(-formed - m.REACTION) < 0.5


def test_equal_cost():
    w = m.cost(m.even())
    assert np.isclose(w["normal"], w["hot_with_reactor"])


def test_best_mix_against_many_mixes():
    """Every share of the hot electrolyzer from 0 to 1, with steam from gas for what the reactor cannot give."""
    part = np.linspace(0, 1, 2001)
    for power in (0, 5, 20, 26, 27, 60, 120):
        every = m.HYDROGEN * power * (m.COLD - part * (m.COLD - m.HOT)) + np.maximum(part * m.NEED - m.HEAT, 0) * m.steam_price()
        assert m.best(power) <= every.min() + 1e-9 and np.isclose(m.best(power), every.min(), atol=0.05)


def test_heat_of_the_reactor_saves_its_steam():
    w = m.cost(70)
    assert np.isclose(w["hot"] - w["hot_with_reactor"], m.HEAT * m.steam_price())
