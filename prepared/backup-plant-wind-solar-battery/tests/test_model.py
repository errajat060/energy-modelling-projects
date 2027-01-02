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


def test_without_a_battery_the_worst_hour_decides():
    supply = m.made(1.0)[:1000]
    assert np.isclose(m.smallest(supply, 0), (m.NEED - supply).max())
    assert np.isclose(m.energy(supply, 0), np.maximum(m.NEED - supply, 0).sum())


def test_wind_and_sun_make_the_energy_of_the_need():
    for wind in (0.0, 0.5, 1.0):
        assert np.isclose(m.made(1.0, wind).sum(), m.NEED * 8760)


def test_larger_battery_is_never_worse():
    i = m.hardest()
    supply = m.made(1.0)[i:i + 336]
    size = [m.smallest(supply, h) for h in (0, 4, 12, 24)]
    assert all(a >= b - 1e-6 for a, b in zip(size, size[1:], strict=False))


def test_a_steady_supply_needs_no_backup():
    assert abs(m.smallest(np.full(48, m.NEED))) < 1e-6
    assert m.energy(np.full(48, m.NEED)) == 0
