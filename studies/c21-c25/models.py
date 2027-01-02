"""C21 to C25: five questions behind public projects, answered with small independent models.

The companies are named only to say where a question comes from. No affiliation, no endorsement, no company data.
Prices: Bundesnetzagentur, SMARD.de, CC BY 4.0. Weather: ERA5 from Open-Meteo.com, CC BY 4.0.
Every value marked BOUND is an assumption. Run: python models.py (writes data/results.json) or python models.py --check
"""

import csv
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq, linprog
from scipy.sparse import diags, vstack

HERE = Path(__file__).resolve().parent


def column(name, key):
    with (HERE.parent / name).open(encoding="utf-8") as f:
        return np.array([float(r[key]) for r in csv.DictReader(f)])


PRICE = column("prices_2025.csv", "price_eur_mwh")
WIND, TEMP_AIR, SUN = (
    column("c11-c15/data/weather_2025.csv", f"foggia_{k}") for k in ("wind_ms", "temp_c", "sun_wm2")
)
LHV = 33.33  # kWh per kg of hydrogen
KWH = 54.0  # kWh per kg: 54 MW for 1 t per hour (public figures for Ludwigshafen)
CO2_MWH = 56.1 * 3.6 / 1000  # t CO2 per MWh of natural gas, IPCC
GAS, CO2 = (
    35.0,
    80.0,
)  # BOUND: EUR per MWh of gas and EUR per t of CO2, as in C06 and C07
GAS_ALL = GAS + CO2_MWH * CO2  # EUR per MWh of gas with its CO2

# C21 An electrolyzer next to a slow reformer ---------------------------------------------------------------------
SMR = (
    44.5 * GAS_ALL
)  # EUR per t of hydrogen from gas: 44.5 kWh of gas per kg, as in C07
DEMAND, REFORMER = (
    3.0,
    3.0,
)  # BOUND: t per hour that the site needs, and size of the reformer
RAMPS = (
    1.0,
    0.05,
    0.02,
    0.01,
)  # BOUND: share of its size by which the reformer can change per hour
MAY = slice(2904, 3240)  # two weeks that fit into a small GAMS licence


def beside(ramp, price=PRICE):
    """Electrolyzer output in t per hour (0 to 1) with the lowest cost. The reformer makes the rest and changes slowly."""
    n = len(price)
    step = diags([-np.ones(n - 1), np.ones(n - 1)], [0, 1], shape=(n - 1, n))
    r = linprog(
        KWH * price - SMR,
        A_ub=vstack([step, -step]).tocsr(),
        b_ub=np.full(2 * (n - 1), ramp * REFORMER),
        bounds=(0, 1),
        method="highs",
    )
    assert r.success, r.message
    return r.x, -float(r.fun)


def c21():
    out = {
        "limit": SMR / KWH,
        "smr_eur_kg": SMR / 1000,
        "cheap_hours": int((KWH * PRICE < SMR).sum()),
        "ramps": {},
    }
    for ramp in RAMPS:
        x, saved = beside(ramp)
        out["ramps"][str(ramp)] = {
            "tonnes": float(x.sum()),
            "saved": saved,
            "two_weeks": beside(ramp, PRICE[MAY])[1],
        }
    return out


# C22 A factory plant that burns only hydrogen ----------------------------------------------------------------------
EL, HEAT = 22.0, 59.0  # MW of power and heat, as reported for the plant in Neuss
FUEL, BOILER = (
    (EL + HEAT) / 0.91,
    HEAT / 0.92,
)  # BOUND: MW of fuel for the plant and for a gas boiler, as in C06


def power_needed(h2):
    """Power price in EUR/MWh from which the plant on hydrogen (EUR/kg) is as cheap as a gas boiler for the same heat."""
    return (FUEL * h2 * 1000 / LHV - BOILER * GAS_ALL) / EL


def h2_allowed(hours):
    """Highest hydrogen price in EUR/kg at which the plant still runs for this number of hours in 2025."""
    return float(
        (EL * np.sort(PRICE)[::-1][hours - 1] + BOILER * GAS_ALL) / FUEL * LHV / 1000
    )


def c22():
    return {
        "power_needed": {str(h): power_needed(h) for h in (1.5, 2.0, 3.0, 4.0)},
        "hours": {
            str(h): int((PRICE >= power_needed(h)).sum()) for h in (1.5, 2.0, 3.0, 4.0)
        },
        "allowed": {str(n): h2_allowed(n) for n in (1000, 4000, 7000)},
    }


# C23 Hydrogen out of ammonia ---------------------------------------------------------------------------------------
NH3_DAY = 28.0  # t per day, public
M_NH3, M_H2 = 17.031, 2.016
YIELD = 1.5 * M_H2 / M_NH3  # kg of hydrogen in 1 kg of ammonia
LHV_MJ = 119.96  # MJ per kg of hydrogen
WARM_UP = 1.370 + 0.122  # MJ per kg: boil ammonia at -33 C and warm the gas to 25 C
SHOMATE = {  # NIST Chemistry WebBook, gas phase, kJ per mol, valid from 298 K to at least 500 K
    "NH3": (19.99563, 49.77119, -15.37599, 1.921168, 0.189174, -53.30667),
    "N2": (28.98641, 1.853978, -9.647459, 16.63537, 0.000117, -8.671914),
    "H2": (33.066178, -11.363417, 11.432816, -2.772874, -0.158558, -9.980797),
}
SPLIT = 45.90 / M_NH3  # MJ per kg of ammonia, heat of the reaction at 25 C
SWING = 0.4  # BOUND: demand is 40 % above the mean in winter and 40 % below in summer


def enthalpy(gas, kelvin):
    a, b, c, d, e, f = SHOMATE[gas]
    t = kelvin / 1000
    return a * t + b * t**2 / 2 + c * t**3 / 3 + d * t**4 / 4 - e / t + f


def heat(out_c):
    """MJ per kg of ammonia if the products leave at out_c. Everything above that temperature is used again."""
    n2, h2 = (enthalpy(gas, out_c + 273.15) - enthalpy(gas, 298.15) for gas in ("N2", "H2"))
    return WARM_UP + SPLIT + (0.5 * n2 + 1.5 * h2) / M_NH3


def burned(out_c, loss):
    """Share of the hydrogen that is burned to make the heat. loss: share of the heat lost in the flue gas."""
    return heat(out_c) / (1 - loss) / (YIELD * LHV_MJ)


def season():
    """Use per day over mean use, highest in the middle of winter (first day of the year)."""
    return 1 + SWING * np.cos(2 * np.pi * np.arange(365) / 365)


def smallest_store(use):
    """Smallest store in days of mean use, if the plant runs steadily and the store ends as full as it started."""
    level = np.r_[0, np.cumsum(use.mean() - use)]
    return float(level.max() - level.min())


def c23():
    rows = {
        "ideal": (25.0, 0.0),
        "good": (100.0, 0.05),
        "usual": (150.0, 0.10),
        "poor": (250.0, 0.20),
    }  # BOUND
    share = {k: burned(*v) for k, v in rows.items()}
    return {
        "inside": NH3_DAY * YIELD,
        "burned": share,
        "left": {k: NH3_DAY * YIELD * (1 - s) for k, s in share.items()},
        "heat_kwh_kg": heat(150.0) / YIELD / 3.6,
        "store_days": smallest_store(season()),
    }


# C24 Hydrogen for a refinery from wind and sun -----------------------------------------------------------------------
NEED = (
    12500 / 8760
)  # t per hour: lower value of C09 for 500,000 t of feed per year, steady all year
BIG = 2.0  # BOUND: electrolyzers twice as large as the mean need


def wind(speed, hub=120.0, rated=11.0):
    """Output per MW. BOUND: simple power curve, height exponent 0.14, 12 % losses, as in C13."""
    v = speed * (hub / 100) ** 0.14
    return 0.88 * np.where(
        (v < 3) | (v > 25), 0, np.minimum((v**3 - 27) / (rated**3 - 27), 1)
    )


def solar(sun, temp):
    """Output per MW of panels. BOUND: 14 % losses, 0.4 % less per degree above 25 C, as in C15."""
    return np.maximum(0.86 * sun / 1000 * (1 - 0.004 * (temp + 0.03 * sun - 25)), 0)


def covered(share_sun, hours, size=BIG):
    """Share of the steady need that is met. Wind and sun make as much power in the year as the need takes."""
    sun, air = solar(SUN, TEMP_AIR), wind(WIND)
    made = (
        share_sun * sun / sun.mean() + (1 - share_sun) * air / air.mean()
    )  # in units of the mean need
    made = np.minimum(made, size)
    level = 0.0
    for _ in range(2):  # the second year starts with what the first one left, so no hydrogen comes for free
        met = 0.0
        for m in made:
            level += m
            use = min(1.0, level)
            met += use
            level = min(level - use, hours)
    return met / len(made)


def c24():
    sun, air, mw = solar(SUN, TEMP_AIR), wind(WIND), NEED * KWH
    return {
        "mean_mw": mw,
        "sun_mw": 0.5 * mw / sun.mean(),
        "wind_mw": 0.5 * mw / air.mean(),
        "store_t_day": NEED * 24,
        "mix": {str(h): covered(0.5, h) for h in (0, 12, 24, 168)},
        "sun_only": {str(h): covered(1.0, h) for h in (0, 24)},
        "wind_only": {str(h): covered(0.0, h) for h in (0, 24)},
    }


# C25 How far apart should compressor stations be ------------------------------------------------------------------------
D, ROUGH, TEMP, P1 = (
    1.18,
    0.05e-3,
    288.15,
    80e5,
)  # BOUND: 48-inch pipe, reused, ground at 15 C, 80 bar, as in C04
M, B, MU, RG, KAPPA = 2.016e-3, 14.5e-6, 8.75e-6, 8.314462618, 1.41
ETA = 0.80 * 0.95  # BOUND: compressor and motor
AREA = np.pi * D * D / 4
FLOW = 4e9 / (8760 * 3600)  # kg per second: 4 million t per year, as in C04
NODE, WEIGHT = np.polynomial.legendre.leggauss(40)


def density(p):
    return M * 2 * p / (RG * TEMP) / (1 + np.sqrt(1 + 4 * B * p / (RG * TEMP)))


def friction(flow):
    re, f = 4 * flow / (np.pi * D * MU), 0.01
    for _ in range(60):
        f = (-2 * np.log10(ROUGH / (3.71 * D) + 2.51 / (re * np.sqrt(f)))) ** -2
    return f


def along(flow, p2, power):
    """Integral of density**power over the pressure, times the pipe factor. power 1: metres. power 2: kg over the area."""
    ps = (P1 + p2) / 2 + (P1 - p2) / 2 * NODE
    return float(
        (WEIGHT * density(ps) ** power).sum()
        * (P1 - p2)
        / 2
        * 2
        * D
        / (friction(flow) * (flow / AREA) ** 2)
    )


def station(km, flow=FLOW):
    p2 = brentq(lambda p: along(flow, p, 1) - km * 1000, 5e5, P1 - 1, xtol=1e-3)
    z = (p2 / density(p2) + P1 / density(P1)) / 2 * M / (RG * TEMP)
    mw = (
        flow
        / M
        * KAPPA
        / (KAPPA - 1)
        * z
        * RG
        * TEMP
        * ((P1 / p2) ** ((KAPPA - 1) / KAPPA) - 1)
        / ETA
        / 1e6
    )
    inside = AREA * along(flow, p2, 2)  # kg in the pipe while the gas flows
    room = (
        AREA * km * 1000 * density(P1) - inside
    )  # kg that still fit in until all of it is at 80 bar
    return {
        "p2_bar": p2 / 1e5,
        "mw": mw,
        "mw_1000km": mw * 1000 / km,
        "inside_t": inside / 1000,
        "room_hours_1000km": room * 1000 / km / flow / 3600,
    }


def c25():
    half = FLOW / 2
    return {
        "km": {str(k): station(k) for k in (50, 100, 150, 200)},
        "half_flow": {str(k): station(k, half) for k in (100, 200)},
    }


def main(save=True):
    out = json.loads(json.dumps({f.__name__.upper(): f() for f in (c21, c22, c23, c24, c25)}, default=float))
    if save:
        (HERE / "data" / "results.json").write_text(json.dumps(out, indent=1) + "\n")
    return out


def numbers(x, path=""):
    for k, v in x.items():
        if isinstance(v, dict):
            yield from numbers(v, f"{path}/{k}")
        else:
            yield f"{path}/{k}", v


if __name__ == "__main__":
    if "--check" in sys.argv:
        old, new = dict(numbers(json.loads((HERE / "data" / "results.json").read_text()))), dict(numbers(main(save=False)))
        bad = [k for k in old if k not in new or abs(new[k] - old[k]) > 1e-5 * max(1, abs(old[k]))]
        print(f"{len(old)} numbers compared, {len(bad)} differ", *bad)
        sys.exit(bool(bad) or old.keys() != new.keys())
    json.dump(main(), sys.stdout, indent=1)
