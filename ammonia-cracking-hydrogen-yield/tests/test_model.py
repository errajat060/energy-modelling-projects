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


def test_mass_of_hydrogen_in_ammonia():
    """NH3: 14.007 parts of nitrogen and three times 1.008 parts of hydrogen."""
    assert np.isclose(m.YIELD, 3 * 1.008 / (14.007 + 3 * 1.008), atol=1e-4)


def test_heat_capacity_near_room_temperature():
    """Close to 25 C: 29.1 J/(mol K) for nitrogen and 28.8 for hydrogen."""
    for gas, known in (("N2", 29.1), ("H2", 28.8)):
        assert abs((m.warm(gas, 35) - m.warm(gas, 25)) * 100 - known) < 0.2


def test_ideal_loss_by_hand():
    by_hand = (1.370 + 0.122 + 45.90 / 17.031) / (m.YIELD * m.LHV)
    assert np.isclose(m.burned(25, 0), by_hand)


def test_store_follows_the_season():
    """The sum of a cosine: swing * 365 / pi days."""
    assert np.isclose(m.store(m.season(0.4)), 0.4 * 365 / np.pi, rtol=1e-3)
    assert m.store(np.ones(365)) < 1e-9


def test_worse_plants_leave_less():
    left = [v["left_t_day"] for v in m.results()["cases"].values()]
    assert left == sorted(left, reverse=True)
