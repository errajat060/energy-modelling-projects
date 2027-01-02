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


def test_the_hour_is_never_easier():
    for s in (50, 150, 300):
        assert m.green(s, "hour") <= m.green(s, "month") + 1e-9


def test_contract_is_just_enough():
    for rule in ("month", "hour"):
        c = m.contract(rule)
        assert abs(m.green(c, rule) - m.TONNES) < 1e-3
        assert m.green(c * 0.999, rule) < m.TONNES


def test_impossible_amount():
    assert m.contract("hour", tonnes=17000) is None


def test_small_contract_is_the_same_for_both_rules():
    """Up to the power of the electrolyzer, every MWh of wind can be used at once."""
    assert abs(m.green(100, "hour") - m.green(100, "month")) < 1e-9
