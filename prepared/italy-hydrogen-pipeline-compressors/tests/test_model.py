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


def test_pressure_falls_as_the_formula_says():
    """Follows the gas along the pipe in small steps, without the integral."""
    flow, area = 4e9 / (8760 * 3600), np.pi * m.D**2 / 4
    f = m.friction(4 * flow / (np.pi * m.D * m.MU))
    p, dx = m.P1, 10.0
    for _ in range(5000):
        p -= dx * f * (flow / area) ** 2 / (2 * m.D * m.density(p))
    assert np.isclose(m.reach(flow, p), 50_000, rtol=1e-4)


def test_best_pressure_is_the_best():
    flow = 3e9 / (8760 * 3600)
    lowest = min(m.transport(flow, bar * 1e5)["total"] for bar in np.linspace(40, 79, 400))
    assert lowest >= m.best(3)["total"] - 1e-12
    assert np.isclose(lowest, m.best(3)["total"], rtol=1e-4)


def test_parts_add_up_and_power_costs_money():
    v = m.best(2)
    assert np.isclose(v["pipe"] + v["machines"] + v["power"], v["total"])
    assert m.best(2, power=150)["total"] > v["total"] > m.best(2, power=50)["total"]
    assert m.best(2, hours=5000)["total"] > v["total"]
