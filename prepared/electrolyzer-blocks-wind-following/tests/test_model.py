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


def test_no_choice_of_blocks_is_better():
    """For every hour all numbers of running blocks are tried."""
    wind = np.linspace(0, 440, 1500)
    for n in (1, 3, 8):
        unit = m.SIZE / n
        best = np.max([np.where(wind >= m.LOWEST * on * unit, np.minimum(wind, on * unit), 0) for on in range(1, n + 1)], axis=0)
        assert np.allclose(m.follow(n, wind=wind), best)


def test_limits():
    used = m.follow(8)
    assert (used <= m.WIND + 1e-9).all() and used.max() <= m.SIZE
    assert used[used > 0].min() >= m.LOWEST * m.SIZE / 8 - 1e-9


def test_more_blocks_stand_still_less():
    hours = [m.year(n)["stopped"] for n in (1, 2, 4, 8, 16)]
    assert hours == sorted(hours, reverse=True)
