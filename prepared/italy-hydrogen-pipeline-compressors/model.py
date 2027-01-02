"""What does it cost to move hydrogen through 1,900 km of pipeline, and where should the compressors stand?

Real gas flow with friction (Colebrook and White) between two compressor stations. The cheapest pressure before the next station is found by minimisation.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --mt 2.5 --power 80 --hours 6000
"""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.optimize import minimize_scalar

HERE = Path(__file__).resolve().parent
LENGTH = 1900e3                                          # m, length of the planned Italian hydrogen network (public)
D, ROUGH, T, P1 = 1.18, 0.05e-3, 288.15, 80e5            # BOUND: inner diameter of a 48-inch pipe, roughness of a reused pipe, ground at 15 C, 80 bar
M, B, MU, R, KAPPA = 2.016e-3, 14.5e-6, 8.75e-6, 8.314462618, 1.41   # kg/mol, second virial coefficient in m3/mol, Pa s, J/mol/K, heat capacity ratio
ETA = 0.80 * 0.95                                        # BOUND: compressor and motor
OLD, NEW, STATION = 0.6, 3.4, 3.4                        # million EUR per km and per MW, upper end of the ranges of the European Hydrogen Backbone
FIX = 15.0                                               # BOUND: million EUR per station for ground, building and pipes
REUSE, RATE, LIFE, UPKEEP = 0.70, 0.06, 40, 0.01         # share of reused pipes (public). BOUND: interest, years, upkeep per year
POWER = 100.0                                            # BOUND: EUR per MWh
LHV = 33.33                                              # kWh per kg of hydrogen


def density(p):
    """kg/m3 from the virial equation p = nRT(1 + Bn)."""
    return 2 * M * p / (R * T) / (1 + np.sqrt(1 + 4 * B * p / (R * T)))


def friction(re):
    f = 0.01
    for _ in range(60):
        f = (-2 * np.log10(ROUGH / (3.71 * D) + 2.51 / (re * np.sqrt(f)))) ** -2
    return f


def reach(flow, p2, p1=P1, rho=density):
    """Metres until the pressure has fallen from p1 to p2, for a flow in kg/s."""
    z, w = np.polynomial.legendre.leggauss(20)
    area = np.pi * D**2 / 4
    integral = (w * rho((p1 + p2) / 2 + (p1 - p2) / 2 * z)).sum() * (p1 - p2) / 2
    return integral * 2 * D / (friction(4 * flow / (np.pi * D * MU)) * (flow / area) ** 2)


def compressor(flow, p2, p1=P1):
    """MW of power of one station that lifts the gas back to p1. Real gas through the mean compressibility."""
    z = (p2 / density(p2) + p1 / density(p1)) / 2 * M / (R * T)
    return flow / M * KAPPA / (KAPPA - 1) * z * R * T * ((p1 / p2) ** ((KAPPA - 1) / KAPPA) - 1) / ETA / 1e6


def transport(flow, p2, power=POWER, hours=8760, fix=FIX):
    """Cost in EUR/kg over the whole length. The number of stations is not rounded, so it is an average."""
    stations = LENGTH / reach(flow, p2)
    mw = stations * compressor(flow, p2)
    year = RATE / (1 - (1 + RATE) ** -LIFE) + UPKEEP
    kg = flow * 3600 * hours
    pipe = year * LENGTH / 1000 * (REUSE * OLD + (1 - REUSE) * NEW) * 1e6 / kg
    machines = year * (STATION * mw + fix * stations) * 1e6 / kg
    energy = power * mw * hours / kg
    return {"stations": stations, "km": LENGTH / 1000 / stations, "mw": mw, "gw": flow * LHV * 3.6 / 1000, "p2_bar": p2 / 1e5, "pipe": pipe, "machines": machines, "power": energy,
            "total": pipe + machines + energy, "loss": mw / (flow * LHV * 3.6)}


def best(mt, hours=8760, **values):
    """Cheapest pressure at which the next station should stand. mt: million t per year."""
    flow = mt * 1e9 / (8760 * 3600)
    r = minimize_scalar(lambda bar: transport(flow, bar * 1e5, hours=hours, **values)["total"], bounds=(20, 79), method="bounded", options={"xatol": 1e-9})
    return transport(flow, r.x * 1e5, hours=hours, **values)


def results():
    return {"flows": {str(q): best(q) for q in (1, 2, 3, 4)}, "power_price": {str(p): best(4, power=p)["total"] for p in (60, 100, 150)}, "fix": {str(x): best(4, fix=x) for x in (5, 15, 40)}, "hours_5000": best(4, hours=5000)["total"]}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Cost of moving hydrogen through 1,900 km of pipeline")
    a.add_argument("--mt", type=float, help="million t per year, if the pipe is full all year")
    a.add_argument("--power", type=float, default=POWER, help="EUR per MWh of power")
    a.add_argument("--hours", type=float, default=8760, help="hours per year in which the pipe is full")
    a = a.parse_args()
    if a.mt is None:
        out = results()
        (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    else:
        if not 0.2 <= a.mt <= 8 or not 0 < a.hours <= 8760:
            raise SystemExit("mt must be between 0.2 and 8, hours between 1 and 8760")
        out = best(a.mt, power=a.power, hours=a.hours)
    print(json.dumps(out, indent=1))
