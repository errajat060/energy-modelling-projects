from pathlib import Path
import csv
N=Path('/home/user/new2'); ST=Path('/home/user/wt-main/studies')
M={}
COL='''

def column(name, key):
    with (HERE / "data" / name).open(encoding="utf-8") as f:
        return np.array([float(r[key]) for r in csv.DictReader(f)])

'''
M['italy-hydrogen-pipeline-compressors']='''"""What does it cost to move hydrogen through 1,900 km of pipeline, and where should the compressors stand?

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
        (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1) + "\\n", encoding="utf-8")
    else:
        if not 0.2 <= a.mt <= 8 or not 0 < a.hours <= 8760:
            raise SystemExit("mt must be between 0.2 and 8, hours between 1 and 8760")
        out = best(a.mt, power=a.power, hours=a.hours)
    print(json.dumps(out, indent=1))
'''
M['electrolyzers-power-grid-congestion']='''"""Where should electrolyzers stand if the power line from the south of Italy to the north is full?

Two regions and one line, hour by hour for 2025. Plants and demand of the south from Terna, wind and sun from ERA5.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --growth 2.2 --mw 800 --line 4600
"""
import argparse
import csv
import json
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
'''+COL+'''
WIND, TEMP, SUN = (column("weather_2025.csv", k) for k in ("wind_ms", "temp_c", "sun_wm2"))   # near Foggia, ERA5
WIND_MW = 3106.6 + 1496.3 + 406.9                        # MW in Puglia, Basilicata and Molise at the end of 2023, Terna
SUN_MW = 3312.7 + 503.6 + 206.0
WIND_HOURS = (6463.7 + 3239.1 + 769.8) * 1000 / WIND_MW  # full hours in 2023, Terna
SUN_HOURS = (4193.3 + 573.0 + 232.9) * 1000 / SUN_MW
NEED = (17809 + 3107 + 1411) / 8.76                      # MW of demand on average, Terna
DAY = 0.15                                               # BOUND: demand is 15 % higher from 8 to 20 h and 15 % lower at night
RATED = 12.0                                             # BOUND: m/s at which the mostly older turbines reach full power
LINE, LINK = 4000.0, 600.0                               # MW from the south to the north for 2028 and a planned link, Terna
MW = 500.0                                               # BOUND: MW of electrolyzers
KWH, EUR_KW, YEAR = 54.0, 2000.0, 0.07 / (1 - 1.07**-20) + 0.03   # kWh per kg. BOUND: EUR per kW, 7 % interest, 20 years, 3 % upkeep


def turbine(speed):
    """Output per MW. BOUND: simple power curve from 3 m/s to the rated speed, off above 25 m/s, 12 % losses."""
    return 0.88 * np.where((speed < 3) | (speed > 25), 0, np.minimum((speed**3 - 27) / (RATED**3 - 27), 1))


def panel():
    """Output per MW. BOUND: 14 % losses, 0.4 % less per degree above 25 C."""
    return np.maximum(0.86 * SUN / 1000 * (1 - 0.004 * (TEMP + 0.03 * SUN - 25)), 0)


SITE = brentq(lambda k: turbine(k * WIND).sum() - WIND_HOURS, 1, 2)   # wind farms stand on windier hills: this factor gives the real full hours
ROOFS = SUN_HOURS / panel().sum()                        # many panels are on roofs and face other directions


def stuck(growth, line=LINE, demand=1.0):
    """MW in every hour that neither the south nor the line can take. growth: plants compared with 2023."""
    hour = np.arange(8760) % 24
    need = demand * NEED * np.where((hour >= 8) & (hour < 20), 1 + DAY, 1 - DAY)
    made = growth * (WIND_MW * turbine(SITE * WIND) + ROOFS * SUN_MW * panel())
    return np.maximum(made - need - line, 0), made, need


def full_hours(growth, mw=MW, line=LINE, demand=1.0):
    """Full hours per year of electrolyzers south of the line that only use what is stuck. North of the line it is always zero."""
    return float(np.minimum(stuck(growth, line, demand)[0], mw).sum() / mw)


def case(growth, mw=MW, line=LINE):
    lost, hours = stuck(growth, line)[0], full_hours(growth, mw, line)
    return {"plants_gw": growth * (WIND_MW + SUN_MW) / 1000, "stuck_twh": float(lost.sum() / 1e6), "stuck_hours": int((lost > 0).sum()), "full_hours": hours, "used_twh": hours * mw / 1e6,
            "plant_eur_kg": EUR_KW * YEAR * KWH / hours if hours > 200 else None}


def two_weeks():
    """First hour of the two weeks in which most power is stuck, with twice the plants."""
    total = np.r_[0, np.cumsum(stuck(2.0)[0])]
    return int(np.argmax(total[336:] - total[:-336]))


def results():
    i = two_weeks()
    lost = stuck(2.0)[0][i:i + 336]
    return {"growth": {str(g): case(g) for g in (1.0, 2.0, 2.5, 3.0, 4.0)}, "with_link_twh": {str(g): case(g, line=LINE + LINK)["stuck_twh"] for g in (2.0, 3.0)}, "size": {str(x): full_hours(3.0, x) for x in (250, 500, 1000, 2000)},
            "demand": {str(x): full_hours(3.0, demand=x) for x in (0.8, 1.2)}, "growth_for_2000": float(brentq(lambda g: full_hours(g) - 2000, 1, 12)),
            "two_weeks": {"first_hour": i, "south": float(np.maximum(lost - MW, 0).sum()), "north": float(lost.sum())}}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Electrolyzers south of a full power line")
    a.add_argument("--growth", type=float, help="wind and solar plants compared with 2023, for example 2")
    a.add_argument("--mw", type=float, default=MW, help="MW of electrolyzers")
    a.add_argument("--line", type=float, default=LINE, help="MW of the line to the north")
    a = a.parse_args()
    if a.growth is None:
        out = results()
        (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1) + "\\n", encoding="utf-8")
    else:
        if a.growth < 0 or a.mw <= 0 or a.line < 0:
            raise SystemExit("growth and line must be 0 or more, mw more than 0")
        out = case(a.growth, a.mw, a.line)
    print(json.dumps(out, indent=1))
'''
M['backup-plant-wind-solar-battery']='''"""How large must a backup plant be if wind, sun and a battery supply a steady user?

Linear program for all 8,760 hours of 2025, solved with HiGHS, and a battery that is followed hour by hour.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --times 1.2 --battery 8 --wind 0.7
"""
import argparse
import csv
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import block_array, csr_array, eye_array

HERE = Path(__file__).resolve().parent
'''+COL+'''
WIND, TEMP, SUN = (column("weather_2025.csv", k) for k in ("wind_ms", "temp_c", "sun_wm2"))   # Cottbus, ERA5
NEED, HOURS = 100.0, 4.0                                 # BOUND: MW needed in every hour, hours of the battery. Its power is NEED
EFF = 0.90                                               # BOUND: the battery gives back 90 % of what it takes
TURBINE, LHV = 0.58, 33.33                               # BOUND: share of the fuel that becomes power. kWh per kg of hydrogen


def turbine(speed, hub=120.0, rated=11.0):
    """Output per MW. BOUND: simple power curve, height exponent 0.14, 12 % losses."""
    v = speed * (hub / 100) ** 0.14
    return 0.88 * np.where((v < 3) | (v > 25), 0, np.minimum((v**3 - 27) / (rated**3 - 27), 1))


def panel():
    """Output per MW. BOUND: 14 % losses, 0.4 % less per degree above 25 C."""
    return np.maximum(0.86 * SUN / 1000 * (1 - 0.004 * (TEMP + 0.03 * SUN - 25)), 0)


AIR, LIGHT = turbine(WIND), panel()


def made(times, wind=0.5):
    """MW from wind and sun. times: energy per year compared with the need. wind: share of the energy from wind."""
    return times * NEED * (wind * AIR / AIR.mean() + (1 - wind) * LIGHT / LIGHT.mean())


def smallest(supply, battery=HOURS):
    """Smallest backup plant in MW, if the weather is known in advance. Variables: into the battery, out of it, level, backup."""
    n = len(supply)
    one, zero, all_hours = eye_array(n), csr_array((n, n)), csr_array(np.ones((n, 1)))
    before = csr_array((np.ones(n), (np.arange(n), (np.arange(n) - 1) % n)), shape=(n, n))   # the first hour follows the last one
    r = linprog(np.r_[np.zeros(3 * n), 1], A_ub=block_array([[one, -one, zero, -all_hours]]), b_ub=supply - NEED, A_eq=block_array([[-EFF * one, one, one - before, csr_array((n, 1))]]), b_eq=np.zeros(n),
                bounds=[(0, NEED)] * (2 * n) + [(0, battery * NEED)] * n + [(0, None)], method="highs")
    if not r.success:
        raise RuntimeError(r.message)
    return float(r.fun)


def energy(supply, battery=HOURS):
    """MWh per year from the backup plant. The battery takes every surplus and gives it back as early as possible. The second year counts."""
    full = battery * NEED
    level = full / 2
    for _ in range(2):
        total = 0.0
        for s in supply:
            if s > NEED:
                level = min(full, level + EFF * min(s - NEED, NEED))
            else:
                out = min(NEED - s, level)
                level -= out
                total += NEED - s - out
    return float(total)


def case(times, battery=HOURS, wind=0.5):
    supply = made(times, wind)
    mw, mwh = smallest(supply, battery), energy(supply, battery)
    return {"mw": mw, "mwh": mwh, "full_hours": mwh / mw if mw > 0 else 0.0, "share": mwh / (NEED * 8760), "hydrogen_t": mwh / TURBINE / LHV}


def hardest():
    """First hour of the two weeks with the least wind and sun."""
    total = np.r_[0, np.cumsum(made(1.0))]
    return int(np.argmin(total[336:] - total[:-336]))


def results():
    i = hardest()
    return {"times": {str(t): case(t) for t in (1.0, 1.5, 2.0)}, "battery": {str(h): case(1.0, h) for h in (0, 12, 24)}, "wind_mw": 0.5 * NEED / AIR.mean(), "sun_mw": 0.5 * NEED / LIGHT.mean(),
            "two_weeks": {"first_hour": i, "mw": smallest(made(1.0)[i:i + 336]), "day_mw": made(1.0)[i:i + 336].reshape(-1, 24).mean(axis=1).tolist()}}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Smallest backup plant for a steady user of 100 MW")
    a.add_argument("--times", type=float, help="energy from wind and sun per year, compared with the need")
    a.add_argument("--battery", type=float, default=HOURS, help="hours of the battery")
    a.add_argument("--wind", type=float, default=0.5, help="share of the energy from wind, 0 to 1")
    a = a.parse_args()
    if a.times is None:
        out = results()
        (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1) + "\\n", encoding="utf-8")
    else:
        if a.times < 0 or a.battery < 0 or not 0 <= a.wind <= 1:
            raise SystemExit("times and battery must be 0 or more, wind between 0 and 1")
        out = case(a.times, a.battery, a.wind)
    print(json.dumps(out, indent=1))
'''
M['hydrogen-pipeline-waiting-cost']='''"""Should a factory buy hydrogen by road until the pipeline comes, or build its own electrolyzer?

All costs over 20 years in the money of today. The model finds the number of years of waiting from which the own plant is cheaper.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --road 8.5 --pipe 4.5 --years 6
"""
import argparse
import csv
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
'''+COL+'''
PRICE = column("prices_2025.csv", "price_eur_mwh")       # EUR/MWh, Bundesnetzagentur, SMARD.de
TONNES = 1000.0                                          # BOUND: t of hydrogen per year, steady
KWH = 54.0                                               # kWh of power per kg
EUR_KW, UPKEEP = 2000.0, 0.03                            # BOUND: cost of the plant, share of it per year for upkeep
RATE, LIFE = np.log(1.07), 20                            # BOUND: 7 % interest per year, years that are compared
ROAD, PIPE = 9.0, 5.0                                    # BOUND: EUR per kg by road and by pipeline
YEARS = 8                                                # from the start of 2026 to 2034, the earliest year that the chamber of commerce names


def own_plant():
    """Building cost in EUR for each kg per year, and running cost in EUR per kg, for a plant that always runs."""
    build = KWH / 8760 * EUR_KW
    return build, KWH * PRICE.mean() / 1000 + UPKEEP * build


def worth(years):
    """EUR today for 1 EUR per year over this time, paid all the time."""
    return (1 - np.exp(-RATE * years)) / RATE


def cost(years, own, road=ROAD, pipe=PIPE):
    """Million EUR today for 20 years of hydrogen, if the pipeline comes after these years."""
    build, run = own_plant()
    rest = worth(LIFE) - worth(years)
    each = build + run * worth(years) + min(run, pipe) * rest if own else road * worth(years) + pipe * rest
    return float(each * TONNES / 1000)


def break_even(road=ROAD, pipe=PIPE):
    """Years of waiting from which the own plant is cheaper. None: never within the 20 years."""
    build, run = own_plant()
    later = max(pipe - run, 0.0)                         # with a pipeline, the plant only keeps running if it is cheaper
    if road - run - later <= 0:
        return None
    need = (build - later * worth(LIFE)) / (road - run - later)
    return 0.0 if need <= 0 else None if need >= worth(LIFE) else float(-np.log(1 - RATE * need) / RATE)


def results():
    build, run = own_plant()
    years = list(range(0, 21, 2))
    return {"mw": TONNES * 1000 * KWH / 8760 / 1000, "build_million": build * TONNES / 1000, "run_eur_kg": float(run), "break_even": {str(r): break_even(float(r)) for r in (7, 8, 9, 11)}, "pipe_4": break_even(pipe=4.0),
            "years": years, "road_million": [cost(y, False) for y in years], "own_million": [cost(y, True) for y in years], "road_2034": cost(YEARS, False), "own_2034": cost(YEARS, True)}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Hydrogen by road or from an own plant until the pipeline comes")
    a.add_argument("--road", type=float, help="EUR per kg of hydrogen by road")
    a.add_argument("--pipe", type=float, default=PIPE, help="EUR per kg of hydrogen by pipeline")
    a.add_argument("--years", type=float, default=YEARS, help="years until the pipeline comes, 0 to 20")
    a = a.parse_args()
    if a.road is None:
        out = results()
        (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1) + "\\n", encoding="utf-8")
    else:
        if not 0 <= a.years <= LIFE or min(a.road, a.pipe) < 0:
            raise SystemExit("years must be between 0 and 20, prices 0 or more")
        out = {"road_million": cost(a.years, False, a.road, a.pipe), "own_million": cost(a.years, True, a.road, a.pipe), "own_plant_cheaper_after_years": break_even(a.road, a.pipe)}
    print(json.dumps(out, indent=1))
'''
M['hydrogen-truck-station-queue']='''"""How long do trucks wait at a hydrogen station, and how much hydrogen must it store?

Queue with random arrivals (Erlang C), and a store that is filled evenly all day.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --dispensers 4 --minutes 15 --trucks 80
"""
import argparse
import json
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
DAY, FILL = 2000.0, 40.0                                 # kg per day of one planned station (public). BOUND: kg per truck
MINUTES = 20.0                                           # BOUND: minutes per truck at the dispenser, on average
SHAPE = np.array([1] * 6 + [12] * 3 + [2] * 7 + [12] * 3 + [2] * 3 + [1] * 2) / 100   # BOUND: share of the trucks in every hour, two rush times


def wait(per_hour, dispensers, minutes=MINUTES):
    """Mean minutes in the queue and the chance to wait. None: more trucks come than the station can fill."""
    a = per_hour * minutes / 60                          # trucks at the dispensers on average
    if a >= dispensers:
        return None, 1.0
    last = a**dispensers / math.factorial(dispensers) * dispensers / (dispensers - a)
    chance = last / (sum(a**k / math.factorial(k) for k in range(dispensers)) + last)
    return chance / (dispensers * 60 / minutes - per_hour) * 60, chance


def store(shape=SHAPE, day=DAY):
    """Smallest store in kg if hydrogen arrives evenly all day, and its level at the start of every hour."""
    level = np.r_[0, np.cumsum(day / 24 - day * shape)]
    return float(level.max() - level.min()), (level - level.min()).tolist()


def simulate(per_hour, dispensers, minutes=MINUTES, trucks=400_000, seed=1):
    """The same queue, truck by truck, with random numbers. Mean minutes in the queue."""
    rng = np.random.default_rng(seed)
    come = np.cumsum(rng.exponential(60 / per_hour, trucks))
    fill = rng.exponential(minutes, trucks)
    free, total = [0.0] * dispensers, 0.0                # time at which each dispenser is free again
    for t, f in zip(come.tolist(), fill.tolist(), strict=True):
        i = free.index(min(free))
        start = max(t, free[i])
        total += start - t
        free[i] = start + f
    return total / trucks


def results():
    trucks = DAY / FILL
    rush = trucks * float(SHAPE.max())
    size, level = store()
    daytime = np.r_[np.zeros(6), np.ones(12), np.zeros(6)] / 12
    out = {str(c): dict(zip(("minutes", "chance"), wait(rush, c), strict=True)) for c in (3, 4, 5)}
    return {"trucks": trucks, "rush": rush, "dispensers": out, "two_stations": dict(zip(("minutes", "chance"), wait(rush / 2, 2), strict=True)),
            "traffic": {str(n): {str(c): wait(n, c)[0] for c in (3, 4, 5)} for n in (4, 5, 6, 7, 8)}, "store_kg": size, "store_daytime_kg": store(daytime)[0], "level": level}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="Waiting time of trucks at a hydrogen station")
    a.add_argument("--dispensers", type=int, help="number of dispensers")
    a.add_argument("--minutes", type=float, default=MINUTES, help="minutes per truck at the dispenser")
    a.add_argument("--trucks", type=float, default=DAY / FILL, help="trucks per day, 12 %% of them come in each rush hour")
    a = a.parse_args()
    if a.dispensers is None:
        out = results()
        (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1) + "\\n", encoding="utf-8")
    else:
        if a.dispensers < 1 or a.minutes <= 0 or a.trucks <= 0:
            raise SystemExit("all values must be more than 0")
        minutes, chance = wait(a.trucks * float(SHAPE.max()), a.dispensers, a.minutes)
        out = {"minutes_in_the_queue": minutes, "chance_to_wait": chance, "store_kg": store(day=a.trucks * FILL)[0]}
        if minutes is None:
            out["note"] = "More trucks come in the rush hour than the station can fill. The queue grows."
    print(json.dumps(out, indent=1))
'''
M['metal-hydride-tank-heat-transfer']='''"""Does a metal hydride tank need a heater, and how fast can it be filled and emptied?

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
        (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1) + "\\n", encoding="utf-8")
    else:
        if min(a.mm, a.k, a.wall) <= 0 or not 15 <= a.water <= 60:
            raise SystemExit("mm, k and wall must be more than 0, water between 15 and 60")
        out = {name: bed(fill, a.mm, a.k, a.wall, a.water)[0] for name, fill in (("fill", True), ("empty", False))}
    print(json.dumps(out, indent=1))
'''
for n,t in M.items():
    for d in ('results','figures','tests','matlab','data','gams','.github/workflows'): (N/n/d).mkdir(parents=True,exist_ok=True)
    (N/n/'model.py').write_text(t)
def pick(src,dst,cols):
    with open(src,encoding='utf-8') as f: rows=list(csv.DictReader(f))
    with open(dst,'w',encoding='utf-8',newline='\n') as f:
        f.write(','.join(cols.values())+'\n'); f.writelines(','.join(r[k] for k in cols)+'\n' for r in rows)
pick(ST/'c11-c15/data/weather_2025.csv',N/'electrolyzers-power-grid-congestion/data/weather_2025.csv',{'time_utc':'time_utc','foggia_wind_ms':'wind_ms','foggia_temp_c':'temp_c','foggia_sun_wm2':'sun_wm2'})
(N/'backup-plant-wind-solar-battery/data/weather_2025.csv').write_text((ST/'c26-c30/data/weather_2025_cottbus.csv').read_text())
(N/'hydrogen-pipeline-waiting-cost/data/prices_2025.csv').write_text((ST/'prices_2025.csv').read_text())
