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


def test_best_load_is_better_than_its_neighbours():
    def total(x, stack):
        y = m.steady(x, stack=stack)
        return y["power"] + y["stack"]

    for stack in (100.0, 250.0):
        x = m.best_load(stack=stack)
        assert m.LEAST < x < 1
        assert total(x, stack) < min(total(x - 0.02, stack), total(x + 0.02, stack))


def test_best_hours_against_a_list_of_loads():
    """No load from a fine list may earn more than the plan of the model."""
    load = np.linspace(m.LEAST, 1, 91)[:, None]
    wear = m.STACK * 1000 * m.SIZE / m.LIFE
    gain = m.FULL * (6000 * load - m.PRICE * m.power(load)) - wear
    by_list = np.maximum(gain.max(0), 0).sum()
    earned = m.year(6)["earned_eur"]
    assert by_list <= earned * (1 + 1e-12) and np.isclose(by_list, earned, rtol=1e-5)


def test_full_load():
    assert np.isclose(m.FULL * m.power(1.0), m.SIZE)
    assert np.isclose(m.power(1.0), 26.59 * 1.9 + 4)
    assert m.power(np.zeros(1))[0] == 0


def test_part_load_never_earns_less():
    for value in (3, 5, 8):
        assert m.year(value)["earned_eur"] >= m.year(value, False)["earned_eur"] - 1e-6
