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


def test_differential_equation_gives_the_same_end():
    for wall in m.WALL.values():
        flow = m.capacity(wall=wall)["kg_s"]
        assert abs(m.pressure(flow, wall=wall)[1][-1] - m.P2) < 100      # Pa


def test_ideal_gas_formula():
    """Without the real gas terms, the well-known formula with the squares of the pressures must come out."""
    M, mu, area = m.GASES["hydrogen"]["M"], m.GASES["hydrogen"]["mu"], np.pi * m.D**2 / 4
    c = m.capacity(rho=lambda p: p * M / (m.R * m.T))
    by_hand = area * np.sqrt(m.D * (m.P1**2 - m.P2**2) * M / (c["friction"] * m.LENGTH * m.R * m.T))
    assert np.isclose(c["kg_s"], by_hand, rtol=1e-9) and np.isclose(c["friction"], m.friction(4 * c["kg_s"] / (np.pi * m.D * mu), m.WALL["repurposed"], m.D))


def test_rough_walls_and_small_pipes_carry_less():
    assert m.capacity(wall=1e-5)["gw"] > m.capacity(wall=5e-5)["gw"] > m.capacity(wall=1e-4)["gw"]
    assert m.capacity(d=0.5)["gw"] < m.capacity(d=0.98)["gw"]
