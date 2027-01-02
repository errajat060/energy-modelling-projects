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


def test_small_case_by_hand():
    """5 MWh of surplus, 88 % come back, and only 1 MW can go in and out of a 4 MWh battery."""
    out, level = m.battery(np.array([6.0, 6.0, 0.0, 0.0]), 1.0, 4.0)
    assert np.allclose(level, [0.88, 1.76, 0.76, 0.0]) and np.allclose(out, [0, 0, 1, 0.76])


def test_battery_keeps_its_limits():
    power = m.FARM * m.wind()
    size = 4 * power.mean()
    out, level = m.battery(power, power.mean(), size)
    assert level.min() >= -1e-9 and level.max() <= size + 1e-6 and out.max() <= size / m.LONG + 1e-9
    assert np.all(out[power > power.mean()] == 0)


def test_covered_share():
    power = m.FARM * m.wind()
    assert np.isclose(m.user(0)["covered"], np.minimum(power / power.mean(), 1).mean())
    x = [m.user(h)["covered"] for h in (0, 4, 12, 48)]
    assert x == sorted(x) and x[-1] < 1


def test_size_of_the_farm_does_not_change_the_share():
    assert np.isclose(m.user(4, farm=10)["covered"], m.user(4, farm=500)["covered"])
