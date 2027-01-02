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
    """300 MWh are too much in the first hour. 90 % come back in the second hour."""
    r = m.cable(np.array([1300.0, 0.0]))
    assert np.isclose(r["sent"], 1270) and r["extra"] == 0
    r = m.cable(np.array([1600.0, 0.0]))
    assert np.isclose(r["sent"], 1360) and np.isclose(r["extra"], 200) and np.isclose(r["used"], 100) and np.isclose(r["lost"], 100)


def test_without_a_battery():
    power = m.plants(2.0)
    r = m.cable(power, 0.0)
    assert np.isclose(r["sent"], np.minimum(power, m.LINE).sum())
    assert np.isclose(r["sent"] + r["extra"], power.sum())


def test_battery_never_makes_power():
    power = m.plants(2.0)
    for store in (100, 1600, 1e6):
        r = m.cable(power, store)
        assert r["sent"] + r["extra"] <= power.sum() + 1e-6
        assert r["extra"] <= m.cable(power, 0.0)["extra"] + 1e-6


def test_small_plants_lose_nothing():
    assert m.numbers(0.4)["no_battery"] == 0


def test_night_has_no_sun():
    assert m.solar().reshape(-1, 24)[:, 0].max() == 0 and m.solar().min() == 0
