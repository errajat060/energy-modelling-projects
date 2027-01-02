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
    wrong = [k for k in saved if (saved[k] is None) != (new[k] is None) or saved[k] is not None and abs(saved[k] - new[k]) > 1e-5 * max(1, abs(saved[k]))]
    assert not wrong, wrong


def test_no_failed_comparison():
    rows = json.loads((ROOT / "results" / "checks.json").read_text(encoding="utf-8"))
    assert rows and not [r for r in rows if r["result"] == "FAIL"]


def test_model_gives_the_real_output_of_2023():
    assert np.isclose(m.turbine(m.SITE * m.WIND).sum(), m.WIND_HOURS)
    assert np.isclose(m.ROOFS * m.panel().sum(), m.SUN_HOURS)


def test_balance_of_the_south():
    lost, made, need = m.stuck(3.0)
    line = np.clip(made - need, 0, m.LINE)
    assert np.allclose(made - np.minimum(made, need) - line, lost)
    assert np.isclose(need.mean(), m.NEED)


def test_more_plants_more_hours_and_larger_line_fewer():
    hours = [m.full_hours(g) for g in (1, 2, 3, 4)]
    assert hours == sorted(hours)
    assert m.full_hours(2, line=5000) < m.full_hours(2) < m.full_hours(2, line=3000)
    assert m.full_hours(2, mw=1000) < m.full_hours(2, mw=250)
