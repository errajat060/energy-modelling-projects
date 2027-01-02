"""Does a metal hydride tank need a heater, and how fast can it be filled and emptied?

A flat layer of LaNi5, cooled or heated on one side and insulated on the other. Heat conduction and reaction speed are solved together over time:
  heat:     rho cp dT/dt = k d2T/dz2 + rho w dH dx/dt
  charge:   dx/dt = Ca exp(-Ea/RT) ln(p/pa) (1 - x)      if p > pa
  release:  dx/dt = Cd exp(-Ed/RT) (p - pd)/pd x         if p < pd
  pressure: ln pd = -dH/RT + dS/R,  ln pa = ln pd + 0.2  (pressure in bar)
The gas pressure is the same everywhere in the layer and hydrogen is an ideal gas.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --mm 8 --k 10 --wall 500 --water 30
"""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

HERE = Path(__file__).resolve().parent
R, M, KELVIN = 8.314462, 2.01588e-3, 273.15              # J/mol/K, kg/mol, 0 C in K
DH, DS, HYST = 30800.0, 108.0, 0.2                       # J/mol and J/mol/K of LaNi5: Modi and Aguey-Zinsou (2021). BOUND: ln(pa/pd)
CA, EA, CD, ED = 59.187, 21179.6, 9.57, 16473.0          # 1/s and J/mol: Ranjith and Satheesh (2026)
EMPTY, FULL, CP = 7164.0, 7259.0, 419.0                  # kg/m3 and J/kg/K: Wu et al. (2026)
RHO, W = 0.5 * EMPTY, (FULL - EMPTY) / EMPTY             # kg of alloy per m3 of bed with 50 % pores, kg of hydrogen per kg of alloy
PLAIN, GRAPHITE = 2.4, 19.0                              # W/m/K of the plain bed (Wang et al. 2026) and pressed with graphite (Rodriguez Sanchez et al. 2003)
WATER, AIR = 1000.0, 20.0                                # BOUND: W/m2/K at the wall
ROOM, P_IN, P_OUT = 20.0, 10.0, 1.0                      # C of the water or air, bar when filling and when emptying


def pressure(c, absorb):
    """Bar at which LaNi5 absorbs or releases hydrogen at c degrees Celsius."""
    return np.exp(-DH / (R * (c + KELVIN)) + DS / R + HYST * absorb)


def temperature(p, absorb):
    """Temperature in C at which the reaction stops at pressure p."""
    return DH / (DS + R * HYST * absorb - R * np.log(p)) - KELVIN


def bed(fill, mm, k=PLAIN, wall=WATER, fluid=ROOM, n=40):
    """Seconds until 90 % of the layer is filled or emptied, hottest or coldest temperature, heat through the wall in J/m2."""
    dz, p = mm / 1000 / n, P_IN if fill else P_OUT
    first = 1 / (1 / wall + dz / (2 * k))

    def change(_, y):
        c, x = y[:n], y[n:2 * n]
        t = c + KELVIN
        if fill:
            r = CA * np.exp(-EA / (R * t)) * np.maximum(np.log(p / pressure(c, True)), 0) * (1 - x)
        else:
            pd = pressure(c, False)
            r = CD * np.exp(-ED / (R * t)) * np.minimum((p - pd) / pd, 0) * x
        flux = np.r_[first * (fluid - c[0]), k * (c[:-1] - c[1:]) / dz, 0.0]
        return np.r_[((flux[:-1] - flux[1:]) / dz + RHO * W * DH / M * r) / (RHO * CP), r, flux[0]]

    def done(_, y):
        return y[n:2 * n].mean() - (0.9 if fill else 0.1)

    done.terminal = True
    start = np.r_[np.full(n, float(fluid)), np.full(n, 0.0 if fill else 1.0), 0.0]
    s = solve_ivp(change, (0, 4e6), start, method="BDF", events=done, rtol=1e-6, atol=1e-8)
    if s.status != 1:
        raise RuntimeError("the layer does not reach 90 % at these values")
    y, grid = s.y, np.linspace(0, s.t[-1], 60)
    return {"seconds": float(s.t[-1]), "extreme_c": float(y[:n].max() if fill else y[:n].min()), "heat_j_m2": float(y[-1, -1])}, {"minutes": (grid / 60).tolist(), "filled": np.interp(grid, s.t, y[n:2 * n].mean(axis=0)).tolist()}, y[:, -1]


def results():
    kinds = {"plain bed, water": (PLAIN, WATER), "with graphite, water": (GRAPHITE, WATER), "plain bed, air": (PLAIN, AIR)}
    out = {"stop_filling_c": float(temperature(P_IN, True)), "stop_emptying_c": float(temperature(P_OUT, False)), "tank": {}, "curves": {}}
    for name, (k, wall) in kinds.items():
        out["tank"][name] = {}
        for mm in (5, 10, 20):
            a, b = bed(True, mm, k, wall), bed(False, mm, k, wall)
            out["tank"][name][str(mm)] = {"fill": a[0], "empty": b[0]}
            if mm == 10 and wall == WATER:
                out["curves"][name] = {"fill": a[1], "empty": b[1]}
    return out


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Time to fill and empty a metal hydride layer")
    a.add_argument("--mm", type=float, help="thickness of the layer in mm")
    a.add_argument("--k", type=float, default=PLAIN, help="heat conduction of the bed in W/m/K")
    a.add_argument("--wall", type=float, default=WATER, help="heat transfer at the wall in W/m2/K")
    a.add_argument("--water", type=float, default=ROOM, help="temperature of the water or air in C, 15 to 60")
    a = a.parse_args()
    if a.mm is None:
        out = results()
        (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    else:
        if min(a.mm, a.k, a.wall) <= 0 or not 15 <= a.water <= 60:
            raise SystemExit("mm, k and wall must be more than 0, water between 15 and 60")
        out = {name: bed(fill, a.mm, a.k, a.wall, a.water)[0] for name, fill in (("fill", True), ("empty", False))}
    print(json.dumps(out, indent=1))
