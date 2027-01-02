"""How much hydrogen fits through an old gas pipe and through a new one?

One straight pipe over 100 km, from 80 to 60 bar. Darcy-Weisbach with Colebrook friction and real gas density, for hydrogen and for methane.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --diameter 0.7 --roughness 0.05
"""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
R, T = 8.314462618, 283.15                       # J/(mol K); BOUND: 10 degrees Celsius along the whole pipe
D, LENGTH, P1, P2 = 0.98, 100e3, 80e5, 60e5      # BOUND: inner diameter and length in m, pressure at the start and at the end in Pa
GASES = {"hydrogen": dict(M=2.016e-3, B=14.3e-6, C=0.0, mu=8.6e-6, lhv=119.96e6),     # kg/mol, m3/mol, m6/mol2, Pa s, J/kg
         "methane": dict(M=16.043e-3, B=-48.0e-6, C=2.45e-9, mu=1.2e-5, lhv=50.03e6)}
WALL = {"new": 0.01e-3, "repurposed": 0.05e-3, "rough": 0.1e-3}                       # BOUND: roughness of the wall in m


def density(p, gas):
    """kg/m3 from the virial equation p = nRT (1 + B n + C n2), solved with Newton steps. check.py compares it with CoolProp."""
    B, C = GASES[gas]["B"], GASES[gas]["C"]
    q = p / (R * T)
    n = 2 * q / (1 + np.sqrt(1 + 4 * B * q))
    for _ in range(20):
        n = n - (n * (1 + B * n + C * n * n) - q) / (1 + 2 * B * n + 3 * C * n * n)
    return GASES[gas]["M"] * n


def friction(re, wall, d):
    """Darcy friction factor from the equation of Colebrook and White."""
    f = 0.01
    for _ in range(60):
        f = (-2 * np.log10(wall / (3.71 * d) + 2.51 / (re * np.sqrt(f)))) ** -2
    return f


def capacity(gas="hydrogen", wall=WALL["repurposed"], d=D, p1=P1, p2=P2, rho=None):
    """Largest flow in kg/s and GW. The density is integrated over the pressure, so no steps along the pipe are needed."""
    rho = rho or (lambda p: density(p, gas))
    area = np.pi * d * d / 4
    x, w = np.polynomial.legendre.leggauss(20)
    total = float(w @ rho((p1 + p2) / 2 + (p1 - p2) / 2 * x)) * (p1 - p2) / 2
    f = lambda m: friction(4 * m / (np.pi * d * GASES[gas]["mu"]), wall, d)
    m = brentq(lambda m: m - area * np.sqrt(2 * d * total / (f(m) * LENGTH)), 0.1, 2e4, xtol=1e-10)
    return {"kg_s": m, "gw": m * GASES[gas]["lhv"] / 1e9, "speed_end": m / area / float(rho(np.array(p2))), "friction": f(m)}


def pressure(m, gas="hydrogen", wall=WALL["repurposed"], d=D, p1=P1, points=None):
    """Pressure along the pipe for a given flow, as a differential equation. Returns m and Pa."""
    area = np.pi * d * d / 4
    f = friction(4 * m / (np.pi * d * GASES[gas]["mu"]), wall, d)
    s = solve_ivp(lambda x, p: -f * (m / area) ** 2 / (2 * d * density(p, gas)), (0, LENGTH), [p1], rtol=1e-9, atol=1, t_eval=points)
    return s.t, s.y[0]


def results():
    out = {g: {k: capacity(g, w) for k, w in WALL.items()} for g in GASES}
    for k, w in WALL.items():
        out["hydrogen"][k]["end_bar"] = float(pressure(out["hydrogen"][k]["kg_s"], wall=w)[1][-1] / 1e5)
    out["low_pressure"] = capacity(p1=60e5, p2=40e5)
    out["diameter"] = {str(d): {g: capacity(g, d=d)["gw"] for g in GASES} for d in (0.3, 0.5, 0.7, 0.98, 1.2)}
    return out


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Largest hydrogen and methane flow of a pipe")
    a.add_argument("--diameter", type=float, help="inner diameter in m")
    a.add_argument("--roughness", type=float, default=0.05, help="roughness of the wall in mm")
    a = a.parse_args()
    if a.diameter is None:
        out = results()
        (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    else:
        if a.diameter <= 0 or a.roughness < 0:
            raise SystemExit("diameter must be above 0, roughness 0 or more")
        out = {g: capacity(g, a.roughness / 1000, a.diameter) for g in GASES}
    print(json.dumps(out, indent=1))
