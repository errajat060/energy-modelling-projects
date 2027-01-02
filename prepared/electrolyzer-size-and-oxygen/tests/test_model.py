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


def test_a_plant_that_never_stops_pays_the_mean_price():
    assert np.isclose(m.mean_price(20.0, 20 * 8760 / m.KWH), m.PRICE.mean())


def test_small_case_by_hand():
    price = np.array([50.0, 10.0, 30.0, 20.0])
    need = 2.5 * 20 / m.KWH                               # two and a half hours with 20 MW
    assert np.isclose(m.mean_price(20.0, need, price), (10 + 20 + 0.5 * 30) / 2.5)


def test_both_sizes_cost_the_same_at_the_limit():
    limit = m.results()["limit_eur_kw"]
    assert np.isclose(m.compare(20.0, invest=limit)["total_eur_kg"], m.compare(30.0, invest=limit)["total_eur_kg"])


def test_larger_plant_finds_cheaper_hours():
    price = [m.mean_price(mw) for mw in (20, 25, 30, 40, 60)]
    assert price == sorted(price, reverse=True)


def test_mass_of_oxygen():
    """Water is 2.016 parts of hydrogen and 15.999 parts of oxygen."""
    assert np.isclose(m.OXYGEN, 15.999 / 2.016)


def test_too_small_plant_is_refused():
    try:
        m.mean_price(10.0)
    except ValueError:
        return
    raise AssertionError("10 MW cannot make 2,900 t per year")
