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


def test_fast_reformer_every_hour_stands_alone():
    gain = m.GAS_KWH * m.GAS_ALL - m.KWH * m.PRICE
    assert np.isclose(m.plan(1.0)[1], np.maximum(gain, 0).sum())


def test_reformer_keeps_its_speed():
    for ramp in (0.05, 0.02):
        made = m.plan(ramp, hours=m.TWO_WEEKS)[0]
        assert np.abs(np.diff(m.NEED - made)).max() <= ramp * m.REFORMER + 1e-7
        assert made.min() > -1e-9 and made.max() < m.CELLS + 1e-9


def test_slower_reformer_never_saves_more():
    saved = [m.plan(r, hours=m.TWO_WEEKS)[1] for r in (1.0, 0.1, 0.05, 0.02, 0.01, 0.0)]
    assert saved == sorted(saved, reverse=True) and saved[-1] >= 0


def test_reformer_that_cannot_change():
    """The electrolyzer then runs all the time or never."""
    gain = m.GAS_KWH * m.GAS_ALL - m.KWH * m.PRICE[m.TWO_WEEKS]
    assert np.isclose(m.plan(0.0, hours=m.TWO_WEEKS)[1], max(gain.sum(), 0), atol=1e-4)
