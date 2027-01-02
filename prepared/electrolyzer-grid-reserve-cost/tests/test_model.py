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


def test_every_block_by_hand():
    """One block: 1,000 EUR per MWh would be lost by running, or 4 x 50 EUR by standing still."""
    less, more = m.waiting(5.4, np.array([50.0, 50, 50, 50, 150, 150, 150, 150, 90, 110, 90, 110]))
    assert np.allclose(less, [0, 200, 20]) and np.allclose(more, [200, 0, 20])


def test_free_choice_is_never_worse():
    for h in (3.0, 5.0, 8.0):
        v = m.year(h)
        assert 0 <= v["best"] <= min(v["less"], v["more"])


def test_sum_of_both_promises():
    """Less minus more is the mean loss of a plant that always runs."""
    v = m.year(5.0)
    assert abs(v["less"] - v["more"] - float((m.PRICE - v["worth"]).mean())) < 1e-9
