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


def test_full_hours_and_power_curve():
    assert np.isclose(m.SEA.sum(), m.HOURS)
    assert np.allclose(m.turbine(np.array([0.0, 3.0, 12.0, 25.0, 25.1])), [0, 0, 0.88, 0.88, 0])


def test_energy_balance():
    c = m.contract_of(200)
    assert np.isclose(c["cover"] * m.NEED * 8760 + c["surplus_gwh"] * 1000, 200 * m.SEA.sum())


def test_every_hour_takes_the_best_use():
    boiler = 76.0
    money, _, extra = m.surplus(200, boiler)
    by_hand = 0.0
    for p, e in zip(m.PRICE, extra, strict=True):
        by_hand += max(min(e, s) * m.STEAM + (e - min(e, s)) * max(p, 0.0) for s in (0.0, boiler))
    assert np.isclose(money, by_hand)


def test_best_boiler_is_better_than_its_neighbours():
    mw, gain = m.best_boiler(200)
    start = m.surplus(200, 0.0)[0]
    assert all(m.surplus(200, mw + d)[0] - start - (mw + d) * m.BOILER <= gain for d in (-5, -1, 1, 5))


def test_fees_make_the_boiler_worth_less():
    gain = [m.best_boiler(200, fee)[1] for fee in (0.0, 10.0, 20.0, 60.0)]
    assert gain == sorted(gain, reverse=True) and gain[-1] == 0
