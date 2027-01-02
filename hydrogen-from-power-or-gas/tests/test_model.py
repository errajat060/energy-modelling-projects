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


def test_mass_of_methane():
    """CH4 holds 12.011 parts of carbon and 4.032 parts of hydrogen."""
    assert np.isclose(m.CARBON, 12.011 / 4.032)
    assert np.isclose(1 + m.CARBON, 16.043 / 4.032)


def test_equal_price():
    w = m.ways(m.equal_price())
    assert np.isclose(w["electrolysis"]["eur_kg"], w["pyrolysis"]["eur_kg"])


def test_equal_co2_of_the_power():
    w = m.ways(80, grid=m.results()["grid_equal_g"] / 1000)
    assert np.isclose(w["electrolysis"]["co2_kg"], w["reforming"]["co2_kg"])


def test_mix_keeps_its_limits():
    co2 = [x["co2_kg"] for x in m.ways(80, grid=0.05).values()]
    for limit in (8, 7, 5):
        r = m.mix(limit, 0.05)
        assert np.isclose(sum(r["t_h"]), 3) and max(r["t_h"][:2]) <= 1 + 1e-9 and min(r["t_h"]) >= -1e-9
        assert np.dot(r["t_h"], co2) / 3 <= limit + 1e-9


def test_mix_that_is_not_possible():
    assert m.mix(1, 0.344) is None


def test_stricter_limit_costs_more():
    x = [m.mix(k, 0.05)["eur_kg"] for k in (9, 8, 7, 6, 5)]
    assert x == sorted(x)
