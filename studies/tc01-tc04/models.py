"""TC-01 to TC-04: four small models of metal hydride systems with LaNi5 and related alloys.

TC-01 purification of H2/N2 and H2/CO2, TC-02 compression with heat, TC-03 tank that charges and discharges at
ambient temperature, TC-04 cooling with a hydrogen compressor. Run: python models.py. The results go to data/results.json.

Bed model (TC-02, TC-03, slow-reaction part of TC-01): a flat layer, heated or cooled on one side and insulated on the other.
  heat:     rho cp dT/dt = k d2T/dz2 + rho w dH dx/dt
  charge:   dx/dt = f Ca exp(-Ea/RT) ln(p/pa) (1 - x)        if p > pa
  release:  dx/dt = Cd exp(-Ed/RT) (p - pd)/pd x             if p < pd
  pressure: ln pd = -dH/RT + dS/R,  ln pa = ln pd + 0.2      (pressure in bar)
The gas pressure is the same everywhere in the layer and hydrogen is an ideal gas.
"""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize

HERE = Path(__file__).parent
R, M = 8.314462, 2.01588e-3                                   # J/mol/K, kg/mol
# enthalpy kJ/mol and entropy J/mol/K: Modi and Aguey-Zinsou (2021), table 4, doi:10.3389/fenrg.2021.616115
ALLOYS = {"TiFe": (28.1, 106), "TiFe0.85Mn0.15": (29.5, 107), "TiFe0.8Ni0.2": (41.2, 119), "TiMn1.5": (28.7, 114),
          "ZrFe1.5Cr0.5": (25.6, 97), "Ti0.98Zr0.02V0.43Fe0.09Cr0.05Mn1.5": (27.4, 112), "Ti1.1CrMn": (22.0, 94),
          "MmNi5": (21.1, 97), "LaNi5": (30.8, 108), "LaNi4.25Al0.75": (44.1, 117), "CaNi5": (31.9, 101)}
HYST = 0.2                                                    # ln(pa/pd), assumed
CA, EA, CD, ED = 59.187, 21179.6, 9.57, 16473.0               # 1/s, J/mol: doi:10.3389/fmech.2026.1961950
RHO_EMPTY, RHO_FULL, CP = 7164.0, 7259.0, 419.0               # kg/m3, kg/m3, J/kg/K
EPS, K_BED = 0.5, 2.4                                         # porosity, W/m/K of the plain bed
K_GRAPHITE = 19.0                                             # W/m/K, pressed with expanded graphite: doi:10.1016/S0360-3199(02)00057-5
RHO, W = (1 - EPS)*RHO_EMPTY, (RHO_FULL - RHO_EMPTY)/RHO_EMPTY  # kg alloy per m3 of bed, kg H2 per kg alloy
H_WATER, H_AIR = 1000.0, 20.0                                 # W/m2/K at the wall, assumed
DH = ALLOYS["LaNi5"][0]*1e3
KELVIN = 273.15


def p_des(alloy, c):
    h, s = ALLOYS[alloy]
    return np.exp(-h*1e3/(R*(c + KELVIN)) + s/R)


def p_abs(alloy, c):
    return p_des(alloy, c)*np.exp(HYST)


def t_eq(p, absorb):
    """Temperature in C at which LaNi5 stops to absorb or to release at pressure p."""
    h, s = ALLOYS["LaNi5"]
    return h*1e3/(s + R*(HYST if absorb else 0) - R*np.log(p)) - KELVIN


def bed(mode, p, fluid, L, k=K_BED, h=H_WATER, start=None, target=0.9, f=1.0, n=40, tmax=4e6):
    """Time in s until the mean filling reaches the target. Returns time, state, heat through the wall in J/m2, hottest or coldest temperature."""
    dz = L/n
    wall = 1/(1/h + dz/(2*k))
    y0 = np.r_[np.full(n, float(fluid)), np.full(n, 0.0 if mode == "charge" else 1.0), 0.0] if start is None else np.r_[start[:2*n], 0.0]

    def rhs(_, y):
        c, x = y[:n], y[n:2*n]
        t = c + KELVIN
        if mode == "charge":
            r = f*CA*np.exp(-EA/(R*t))*np.maximum(np.log(p/p_abs("LaNi5", c)), 0)*(1 - x)
        else:                                                 # a check valve stops hydrogen from flowing back
            pd = p_des("LaNi5", c)
            r = CD*np.exp(-ED/(R*t))*np.minimum((p - pd)/pd, 0)*x
        flux = np.r_[wall*(fluid - c[0]), k*(c[:-1] - c[1:])/dz, 0.0]
        return np.r_[((flux[:-1] - flux[1:])/dz + RHO*W*DH/M*r)/(RHO*CP), r, flux[0]]

    def done(_, y):
        return y[n:2*n].mean() - target
    done.terminal = True
    s = solve_ivp(rhs, (0, tmax), y0, method="BDF", events=done, rtol=1e-6, atol=1e-8, dense_output=False)
    assert s.status == 1, "target not reached"
    y = s.y[:, -1]
    return dict(t=s.t[-1], y=y, q=y[-1], extreme=float(s.y[:n].max() if mode == "charge" else s.y[:n].min()))


def front(p, fluid, L, k, h, absorb, part=0.9):
    """Hand calculation: a sharp front moves through the layer and only heat conduction counts. It leaves out reaction speed and the heat stored in the bed, so it is an estimate."""
    q, dt = RHO*W*DH/M, abs(t_eq(p, absorb) - fluid)
    return q/dt*((part*L)**2/(2*k) + part*L/h)


# TC-01 ---------------------------------------------------------------------------------------------------------------
def breakthrough(y, p, c=20.0):
    """Gas leaves the bed when its hydrogen pressure has fallen to the absorption pressure. Share of hydrogen that stays."""
    out = p_abs("LaNi5", c)/p
    return out, 1 - out*(1 - y)/(y*(1 - out))


def purity_loss(y, p, pb, n, c=20.0, usable=0.9):
    """Impurity in the product and hydrogen recovery after letting the gas in the pores down to pb and flushing n pore volumes."""
    out, stay = breakthrough(y, p, c)
    stored, pore = RHO*W*usable/M, EPS*1e5/(R*(c + KELVIN))    # mol per m3 of bed, mol per m3 and bar
    bad = pore*pb*(1 - out)*np.exp(-n)
    product = stored - pore*pb*n
    feed = stored/stay + pore*p*out
    return bad/(product + bad), product/feed


def purification(y, p, limit=3e-4, c=20.0):
    """Best pressure and flushing for a product with at most `limit` impurity."""
    low = 1.2*p_des("LaNi5", c)                               # above the release pressure, so the stored hydrogen stays
    s = minimize(lambda v: -purity_loss(y, p, v[0], v[1], c)[1], [low*1.5, 3.0], bounds=[(low, p), (0, 30)], method="SLSQP",
                 constraints=dict(type="ineq", fun=lambda v: 1e3*(limit - purity_loss(y, p, v[0], v[1], c)[0])), options=dict(ftol=1e-12, maxiter=500))
    assert s.success, s.message
    out, stay = breakthrough(y, p, c)
    return dict(out=out, stay=stay, pb=s.x[0], n=s.x[1], recovery=-s.fun, purity_raw=1 - purity_loss(y, p, p, 0, c)[0])


# TC-02 ---------------------------------------------------------------------------------------------------------------
def compress(p_out, hot, p_in=5.0, cold=20.0, L=0.01, k=K_BED, cycles=4):
    """Fill cold from 10 to 90 %, deliver hot down to 10 %, repeat until the cycle no longer changes."""
    s = None
    for _ in range(cycles):
        a = bed("charge", p_in, cold, L, k, start=s, target=0.9)
        b = bed("release", p_out, hot, L, k, start=a["y"], target=0.1)
        s = b["y"]
    kg = RHO*W*0.8*L                                          # kg per m2 and cycle
    change = RHO*L*(W*DH/M*(a["y"][40:80].mean() - b["y"][40:80].mean()) + CP*(b["y"][:40].mean() - a["y"][:40].mean()))
    return dict(balance=change/kg/3.6e6, fill=a["t"], deliver=b["t"], cycle=a["t"] + b["t"], heat=b["q"]/kg/3.6e6, rate=kg/(RHO*L)*100*3600/(a["t"] + b["t"]))


# TC-04 ---------------------------------------------------------------------------------------------------------------
def cooling(alloy, room, outside, gap=5.0, eta=0.55, usable=0.012, g=1.405):
    """Cooling per work: one bed releases hydrogen and gets cold, a compressor pushes it into the second bed outside."""
    c, h = room - gap, outside + gap
    p1, p2 = p_des(alloy, c), p_abs(alloy, h)
    q = ALLOYS[alloy][0]*1e3 - CP*(h - c)/usable*M            # the bed itself has to be cooled down in every cycle
    w = g/(g - 1)*R*(c + KELVIN)*((p2/p1)**((g - 1)/g) - 1)/eta
    return dict(p1=p1, p2=p2, cop=q/w, cop_carnot=(room + KELVIN)/(outside - room), ok=bool(p1 >= 1 and p2 <= 50))


def screen(room, outside):
    rows = {a: cooling(a, room, outside) for a in ALLOYS}
    return dict(sorted(rows.items(), key=lambda r: -r[1]["cop"]))


def main(save=True):
    strip = lambda d: {k: v for k, v in d.items() if k != "y"}
    out = {"bed": dict(rho=RHO, w=W, p_des20=p_des("LaNi5", 20), p_abs20=p_abs("LaNi5", 20))}
    out["TC-01"] = dict(
        mix={f"{y:g}|{p}": purification(y, p) for y in (0.5, 0.75, 0.8) for p in (10, 20, 30)},
        slow={f"{f:g}": strip(bed("charge", 0.8*20, 20, 0.01, f=f)) for f in (1, 0.3, 0.1, 0.03)})
    out["TC-02"] = dict(hot100={str(p): compress(p, 100) for p in (12, 14, 16, 18)}, at={str(t): compress(0.75*p_des("LaNi5", t), t) | dict(p=0.75*p_des("LaNi5", t)) for t in (80, 100, 120)})
    tank = {}
    for name, k, h in (("plain", K_BED, H_WATER), ("graphite", K_GRAPHITE, H_WATER), ("air", K_BED, H_AIR)):
        for mm in (5, 10, 20):
            a, b = bed("charge", 10, 20, mm/1e3, k, h), bed("release", 1, 20, mm/1e3, k, h, target=0.1)
            tank[f"{name}|{mm}"] = dict(charge=a["t"], hottest=a["extreme"], release=b["t"], coldest=b["extreme"],
                                        front_charge=front(10, 20, mm/1e3, k, h, True), front_release=front(1, 20, mm/1e3, k, h, False))
    out["TC-03"] = dict(tank=tank, stop_charge=t_eq(10, True), stop_release=t_eq(1, False))
    out["TC-04"] = {f"{a}|{b}": screen(a, b) for a, b in ((15, 35), (15, 45), (5, 35))}
    out = json.loads(json.dumps(out, default=float))
    if save:
        (HERE/"data").mkdir(exist_ok=True)
        (HERE/"data"/"results.json").write_text(json.dumps(out, indent=1) + "\n")
    return out


def numbers(x, path=""):
    for k, v in x.items():
        if isinstance(v, dict):
            yield from numbers(v, f"{path}/{k}")
        elif isinstance(v, float):
            yield f"{path}/{k}", v


if __name__ == "__main__":
    if "--check" in sys.argv:
        old, new = dict(numbers(json.loads((HERE/"data"/"results.json").read_text()))), dict(numbers(main(save=False)))
        bad = [k for k in old if abs(new[k] - old[k]) > 1e-3*max(1, abs(old[k]))]
        print(f"{len(old)} numbers compared, {len(bad)} differ", *bad)
        sys.exit(bool(bad) or old.keys() != new.keys())
    main()
