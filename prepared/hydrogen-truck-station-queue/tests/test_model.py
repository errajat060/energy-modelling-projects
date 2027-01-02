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


def test_one_dispenser_is_the_textbook_case():
    minutes, chance = m.wait(2, 1)                       # 2 trucks per hour, 3 can be filled: chance 2/3, wait = chance / (3 - 2) hours
    assert np.isclose(chance, 2 / 3) and np.isclose(minutes, 40)


def test_simulation_with_random_trucks():
    for c in (3, 4):
        assert np.isclose(m.simulate(6, c, trucks=200_000), m.wait(6, c)[0], rtol=0.08)


def test_full_station_has_no_steady_queue():
    assert m.wait(9, 3) == (None, 1.0)
    assert m.wait(10, 3)[0] is None


def test_store_is_never_empty_and_ends_as_it_began():
    size, level = m.store()
    assert np.isclose(m.SHAPE.sum(), 1)
    assert min(level) == 0 and np.isclose(max(level), size) and np.isclose(level[0], level[-1])
    assert m.store(np.full(24, 1 / 24))[0] < 1e-9
