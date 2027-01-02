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


def test_gas_of_one_home():
    assert np.isclose(m.home().sum(), (m.HOT + m.WARM) * m.GAS_M3)


def test_share_of_the_energy():
    assert m.share(0) == 0 and m.share(1) == 1
    assert np.isclose(m.share(0.2), 0.2 * 10.8 / (0.2 * 10.8 + 0.8 * 35.9))


def test_homes_are_the_smallest_number():
    need = m.homes_needed(0.2)
    assert m.left_over(need, 0.2) <= 1e-9 < m.left_over(need - 1, 0.2)


def test_without_homes_everything_is_left_over():
    assert np.isclose(m.left_over(0, 0.2), m.made().sum())


def test_without_a_tank_the_hardest_hour_decides():
    made, room = m.made(), m.home() * m.share(0.2) / m.H2_KG
    hours = made > 0
    assert np.all(room[hours] > 0)
    assert m.homes_needed(0.2, 0.0) == int(np.ceil((made[hours] / room[hours]).max() - 1e-9))


def test_more_homes_or_a_larger_tank_never_lose_more():
    assert m.left_over(3000, 0.2) >= m.left_over(4000, 0.2) >= m.left_over(4000, 0.2, tank=2000)
