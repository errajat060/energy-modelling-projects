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


def test_plants_make_what_the_need_takes():
    for part in (0.0, 0.3, 1.0):
        assert np.isclose(m.made(part, size=1e9).mean(), 1)


def test_without_a_store():
    for part in (0.0, 0.5, 1.0):
        assert np.isclose(m.covered(part, 0), np.minimum(m.made(part), 1).mean())


def test_never_more_than_is_made():
    for hours in (0, 24, 168, 1e6):
        assert m.covered(0.5, hours) <= min(1, m.made(0.5).mean()) + 1e-9


def test_larger_store_covers_more():
    x = [m.covered(0.5, h) for h in (0, 6, 24, 168)]
    assert x == sorted(x)


def test_night_has_no_sun():
    assert m.solar().reshape(-1, 24)[:, 0].max() == 0 and m.solar().min() == 0
