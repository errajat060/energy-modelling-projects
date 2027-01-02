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
    wrong = [k for k in saved if abs(saved[k] - new[k]) > 1e-3 * max(1, abs(saved[k]))]
    assert not wrong, wrong


def test_no_failed_comparison():
    rows = json.loads((ROOT / "results" / "checks.json").read_text(encoding="utf-8"))
    assert rows and not [r for r in rows if r["result"] == "FAIL"]


def test_heat_through_the_wall_closes_the_balance():
    for fill in (True, False):
        new, _, y = m.bed(fill, 5)
        warmer, more = y[:40].mean() - m.ROOM, y[40:80].mean() - (not fill)
        by_hand = m.RHO * 0.005 * (m.CP * warmer - m.W * m.DH / m.M * more)
        assert np.isclose(new["heat_j_m2"], by_hand, rtol=1e-4)


def test_temperature_stays_within_the_limits():
    assert m.bed(True, 5)[0]["extreme_c"] <= m.temperature(m.P_IN, True) + 0.01
    assert m.bed(False, 5)[0]["extreme_c"] >= m.temperature(m.P_OUT, False) - 0.01


def test_pressure_and_temperature_fit_together():
    for p, absorb in ((m.P_IN, True), (m.P_OUT, False)):
        assert np.isclose(m.pressure(m.temperature(p, absorb), absorb), p)


def test_warmer_water_empties_faster():
    assert m.bed(False, 5, fluid=40)[0]["seconds"] < m.bed(False, 5)[0]["seconds"]
