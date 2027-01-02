import csv, json, subprocess, sys
from pathlib import Path
N=Path('/home/user/new4'); ST=Path('/home/user/wt-main/studies')
HEAD='''import argparse
import csv
import json
from pathlib import Path

import numpy as np
@IMP@
HERE = Path(__file__).resolve().parent


def column(name, key):
    with (HERE / "data" / name).open(encoding="utf-8") as f:
        return np.array([float(r[key]) for r in csv.DictReader(f)])


'''
MAIN='''

if __name__ == "__main__":
    a = argparse.ArgumentParser(description="@DESC@")
@ARGS@    a = a.parse_args()
    if a.@KEY@ is None:
        out = results()
        (HERE / "results" / "results.json").write_text(json.dumps(out, indent=1) + "\\n", encoding="utf-8")
    else:
@OWN@    print(json.dumps(out, indent=1))
'''
M={}
def add(n,doc,imp,body,desc,args,key,own,data):
    M[n]=(f'"""{doc}"""\n'+HEAD.replace('@IMP@\n',imp+'\n' if imp else '')+body+MAIN.replace('@DESC@',desc).replace('@ARGS@',args).replace('@KEY@',key).replace('@OWN@',own),data)
P='PRICE = column("prices_2025.csv", "price_eur_mwh")       # EUR/MWh, Bundesnetzagentur, SMARD.de\n'
price=('prices_2025.csv',ST/'prices_2025.csv',['price_eur_mwh'])
GASP='''GAS_ALL = 35.0 + 56.1 * 3.6 / 1000 * 80.0                # EUR per MWh of natural gas with its CO2. BOUND: gas 35 EUR/MWh, CO2 80 EUR/t. 56.1 kg of CO2 per GJ: IPCC
'''
add('electrolyzer-beside-gas-reformer','''How much cheap power can an electrolyzer use if the gas reformer next to it changes slowly?

Together they must make the same amount of hydrogen in every hour. Linear program for all 8,760 hours of 2025, solved with HiGHS.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --ramp 0.03 --gas 45 --co2 100
''','from scipy.optimize import linprog\nfrom scipy.sparse import diags_array, vstack\n',P+GASP+'''KWH = 54.0                                               # kWh of power per kg of hydrogen, and MW for 1 t per hour
GAS_KWH = 44.5                                           # BOUND: kWh of gas per kg of hydrogen from the reformer
NEED, REFORMER, CELLS = 3.0, 3.0, 1.0                    # BOUND: t per hour: need of the site, size of the reformer, size of the electrolyzer
RAMPS = (1.0, 0.1, 0.05, 0.02, 0.01)                     # BOUND: share of its size by which the reformer can change per hour
TWO_WEEKS = slice(2904, 3240)                            # May


def plan(ramp, gas=GAS_ALL, hours=slice(None)):
    """t per hour from the electrolyzer with the lowest cost, and EUR saved against the reformer alone. The reformer makes the rest."""
    price = PRICE[hours]
    n = len(price)
    step = diags_array([-np.ones(n - 1), np.ones(n - 1)], offsets=[0, 1], shape=(n - 1, n))
    r = linprog(KWH * price - GAS_KWH * gas, A_ub=vstack([step, -step]).tocsr(), b_ub=np.full(2 * (n - 1), ramp * REFORMER), bounds=(0, CELLS), method="highs")
    if not r.success:
        raise RuntimeError(r.message)
    return r.x, -float(r.fun)


def numbers(ramp, gas=GAS_ALL):
    made, saved = plan(ramp, gas)
    return {"tonnes": float(made.sum()), "saved_eur": saved, "co2_t": float(made.sum() * GAS_KWH * 56.1 * 3.6 / 1000), "two_weeks": plan(ramp, gas, TWO_WEEKS)[1]}


def results():
    k = slice(TWO_WEEKS.start, TWO_WEEKS.start + 96)
    return {"limit_eur_mwh": GAS_KWH * GAS_ALL / KWH, "gas_eur_kg": GAS_KWH * GAS_ALL / 1000, "cheap_hours": int((KWH * PRICE < GAS_KWH * GAS_ALL).sum()), "ramp": {str(r): numbers(r) for r in RAMPS},
            "four_days": {"price": PRICE[k].tolist(), **{str(r): plan(r)[0][k].tolist() for r in (1.0, 0.02)}}}
''','Savings of an electrolyzer next to a slow reformer','''    a.add_argument("--ramp", type=float, help="share of its size by which the reformer can change per hour")
    a.add_argument("--gas", type=float, default=35.0, help="EUR per MWh of natural gas")
    a.add_argument("--co2", type=float, default=80.0, help="EUR per t of CO2")
''','ramp','''        if not 0 <= a.ramp <= 1 or a.gas < 0 or a.co2 < 0:
            raise SystemExit("ramp must be between 0 and 1, gas and co2 0 or more")
        out = numbers(a.ramp, a.gas + 56.1 * 3.6 / 1000 * a.co2)
''',[price])
add('ammonia-cracking-hydrogen-yield','''How much hydrogen is left when ammonia is split and the heat comes from its own hydrogen?

An energy balance with the heat values of the NIST Chemistry WebBook, and the store between a steady plant and a demand that changes with the season.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --out 200 --loss 0.15 --tonnes 100
''','','''DAY = 28.0                                               # t of ammonia per day, a public test plant
M_NH3, M_H2 = 17.031, 2.016                              # g per mol
YIELD = 1.5 * M_H2 / M_NH3                               # kg of hydrogen in 1 kg of ammonia
LHV = 119.96                                             # MJ per kg of hydrogen, lower heating value
WARM_UP = 1.370 + 0.122                                  # MJ per kg of ammonia: boil it at -33 C and warm the gas to 25 C
SPLIT = 45.90 / M_NH3                                    # MJ per kg of ammonia, heat of the reaction at 25 C, NIST
SHOMATE = {"N2": (28.98641, 1.853978, -9.647459, 16.63537, 0.000117), "H2": (33.066178, -11.363417, 11.432816, -2.772874, -0.158558)}   # heat capacity, NIST, from 298 K
CASES = {"no losses": (25.0, 0.0), "good": (100.0, 0.05), "usual": (150.0, 0.10), "poor": (250.0, 0.20)}   # BOUND: degrees Celsius of the gases that leave, share of the heat that is lost
SWING = 0.4                                              # BOUND: demand is 40 % above the mean in winter and 40 % below in summer


def warm(gas, celsius):
    """kJ per mol to warm the gas from 25 C."""
    a, b, c, d, e = SHOMATE[gas]
    f = lambda t: a * t + b * t**2 / 2 + c * t**3 / 3 + d * t**4 / 4 - e / t
    return f((celsius + 273.15) / 1000) - f(0.29815)


def heat(out):
    """MJ per kg of ammonia if nitrogen and hydrogen leave at this temperature. Everything above it is used again."""
    return WARM_UP + SPLIT + (0.5 * warm("N2", out) + 1.5 * warm("H2", out)) / M_NH3


def burned(out, loss):
    """Share of the hydrogen that must be burned to make the heat."""
    return heat(out) / (1 - loss) / (YIELD * LHV)


def season(swing=SWING):
    """Use per day over the mean use, highest on the first day of the year."""
    return 1 + swing * np.cos(2 * np.pi * np.arange(365) / 365)


def store(use):
    """Smallest store in days of mean use, if the plant runs steadily and the store ends as full as it started."""
    level = np.r_[0, np.cumsum(use.mean() - use)]
    return float(level.max() - level.min())


def split(tonnes, out, loss):
    inside, part = tonnes * YIELD, burned(out, loss)
    return {"out_c": out, "heat_loss": loss, "heat_mj_kg": heat(out) / (1 - loss), "burned": part, "left_t_day": inside * (1 - part), "energy_left": (1 - part)}


def results():
    return {"inside_t_day": DAY * YIELD, "yield": YIELD, "cases": {k: split(DAY, *v) for k, v in CASES.items()}, "heat_kwh_kg": heat(150.0) / YIELD / 3.6,
            "parts_mj_kg": {"boil and warm up": WARM_UP, "split": SPLIT, "gases leave at 150 C": heat(150.0) - heat(25.0)}, "store_days": {str(s): store(season(s)) for s in (0.2, 0.4, 0.6)}}
''','Hydrogen that is left from ammonia','''    a.add_argument("--out", type=float, help="degrees Celsius of the gases that leave")
    a.add_argument("--loss", type=float, default=0.10, help="share of the heat that is lost")
    a.add_argument("--tonnes", type=float, default=DAY, help="t of ammonia per day")
''','out','''        if not 25 <= a.out <= 600 or not 0 <= a.loss < 1 or a.tonnes <= 0:
            raise SystemExit("out must be between 25 and 600 C, loss between 0 and 1, tonnes positive")
        out = split(a.tonnes, a.out, a.loss)
''',[])
WS='''SPEED, TEMP, SUN = (column("weather_2025.csv", k) for k in ("wind_ms", "temp_c", "sun_wm2"))   # m/s at 100 m, degrees Celsius, W/m2. ERA5
'''
SUNF='''

def solar():
    """Output per MW of panels at 30 degrees to the south. BOUND: 14 % losses, 0.4 % less per degree above 25 C."""
    return np.maximum(0.86 * SUN / 1000 * (1 - 0.004 * (TEMP + 0.03 * SUN - 25)), 0)
'''
fog=('weather_2025.csv',ST/'c11-c15/data/weather_2025.csv',[('foggia_wind_ms','wind_ms'),('foggia_temp_c','temp_c'),('foggia_sun_wm2','sun_wm2')])
add('steady-hydrogen-from-wind-and-sun','''How much of a steady hydrogen need can wind and sun cover, and how much does a store help?

Wind and solar plants make as much power per year as the need takes. The model follows a store through all 8,760 hours of 2025.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --hours 36 --sun 0.4 --size 2.5
''','',WS+'''KWH = 54.0                                               # kWh of power per kg of hydrogen
TONNES = 12500.0                                         # BOUND: t of hydrogen per year, the same in every hour
SIZE = 2.0                                               # BOUND: electrolyzers twice as large as the mean need
TWO_WEEKS = slice(0, 336)


def wind():
    """Output per MW. BOUND: simple curve from 3 to 11 m/s, hub at 120 m, off above 25 m/s, 12 % losses."""
    v = SPEED * 1.2**0.14
    return 0.88 * np.where((v < 3) | (v > 25), 0, np.minimum((v**3 - 27) / (11.0**3 - 27), 1))
'''+SUNF+'''

def made(part, size=SIZE):
    """Hydrogen per hour over the mean need. part: share of the power that comes from the sun."""
    sun, air = solar(), wind()
    return np.minimum(part * sun / sun.mean() + (1 - part) * air / air.mean(), size)


def covered(part, hours, size=SIZE, cut=slice(None), years=2):
    """Share of the need that is met with a store for this many hours. The second year starts with what the first one left."""
    made_ = made(part, size)[cut]
    level = met = 0.0
    for _ in range(years):
        met = 0.0
        for x in made_:
            level += x
            use = min(1.0, level)
            met += use
            level = min(level - use, hours)
    return float(met / len(made_))


def results():
    sun, air, mw = solar(), wind(), TONNES / 8760 * KWH
    parts = (0.0, 0.25, 0.5, 0.75, 1.0)
    return {"mean_mw": mw, "sun_mw": 0.5 * mw / sun.mean(), "wind_mw": 0.5 * mw / air.mean(), "day_t": TONNES / 365, "store": {str(h): covered(0.5, h) for h in (0, 6, 12, 24, 48, 168)},
            "sun_part": {str(p): {str(h): covered(p, h) for h in (0, 24)} for p in parts}, "size": {str(s): covered(0.5, 24, s) for s in (1.5, 2.0, 3.0)}, "used": float(made(0.5).mean()),
            "two_weeks": covered(0.5, 24, cut=TWO_WEEKS, years=1) * 336}
''','Share of a steady hydrogen need covered by wind and sun','''    a.add_argument("--hours", type=float, help="hours of the need that fit into the store")
    a.add_argument("--sun", type=float, default=0.5, help="share of the power from the sun")
    a.add_argument("--size", type=float, default=SIZE, help="electrolyzers over the mean need")
''','hours','''        if a.hours < 0 or not 0 <= a.sun <= 1 or a.size <= 0:
            raise SystemExit("hours must be 0 or more, sun between 0 and 1, size positive")
        out = {"covered": covered(a.sun, a.hours, a.size), "store_t": a.hours * TONNES / 8760}
''',[fog])
add('hydrogen-gas-turbine-dispatch','''How often does a gas power plant run if it burns hydrogen?

Every start costs money, and the plant cannot run at a very small load. Exact plan for all 8,760 hours of 2025 with dynamic programming.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --volume 0.3 --hydrogen 3 --co2 120
''','',P+'''CO2_MWH = 56.1 * 3.6 / 1000                              # t of CO2 per MWh of natural gas, IPCC
GAS, CO2 = 35.0, 80.0                                    # BOUND: EUR per MWh of gas, EUR per t of CO2
POWER, ETA, LEAST = 800.0, 0.626, 0.30                   # BOUND: MW, smallest load. Efficiency with a steam turbine from the maker (public)
HALF = 0.9                                               # efficiency at half load over the one at full load, UK Energy Research Centre
START, OM = 60.0, 3.0                                    # BOUND: EUR per MW for one start, EUR per MWh of power for upkeep
H2_M3, GAS_M3, H2_KG = 10.8 / 3.6, 35.9 / 3.6, 33.33     # lower heating value: kWh per cubic metre of hydrogen and methane, kWh per kg of hydrogen
TWO_WEEKS = slice(0, 336)


def share(volume):
    """Share of the energy that comes from hydrogen if this share of the volume is hydrogen."""
    return volume * H2_M3 / (volume * H2_M3 + (1 - volume) * GAS_M3)


def fuel(load):
    """MWh of fuel in one hour at a load between 0.3 and 1. A line through the points at half and full load."""
    half = 0.5 / HALF
    return POWER / ETA * (2 * half - 1 + 2 * (1 - half) * load)


def fuel_price(volume, hydrogen, co2=CO2):
    """EUR per MWh of the mix, with CO2. hydrogen in EUR per kg."""
    s = share(volume)
    return s * hydrogen * 1000 / H2_KG + (1 - s) * (GAS + CO2_MWH * co2)


def dispatch(price, cost):
    """Load in every hour and EUR earned. The plant starts cold. Costs grow in a line, so the best load is always the smallest or the full one."""
    loads = np.array([LEAST, 1.0])
    gain = np.array([POWER * x * (price - OM) - fuel(x) * cost for x in loads])
    best, pick = gain.max(0), loads[gain.argmax(0)]
    off, on, back = 0.0, -np.inf, np.zeros((2, len(price)), int)
    for t, g in enumerate(best):
        start = off - START * POWER
        back[1, t], back[0, t] = on >= start, on > off
        off, on = max(off, on), max(on, start) + g
    state, load = int(on > off), np.zeros(len(price))
    for t in range(len(price) - 1, -1, -1):
        if state:
            load[t] = pick[t]
        state = int(back[state, t])
    return load, float(max(on, off))


def year(volume, hydrogen=0.0, co2=CO2):
    load, earned = dispatch(PRICE, fuel_price(volume, hydrogen, co2))
    on = load > 0
    burnt = float(fuel(load[on]).sum())
    return {"hours": int(on.sum()), "starts": int((np.diff(np.r_[0, on]) == 1).sum()), "gwh": float(POWER * load.sum() / 1000), "earned_eur": earned, "hydrogen_t": burnt * share(volume) / H2_KG, "co2_t": burnt * (1 - share(volume)) * CO2_MWH}


def results():
    flow = fuel(1.0) * share(0.5) * 1000 / H2_KG
    return {"energy": {str(v): share(v) for v in (0.3, 0.5, 0.7, 1.0)}, "curve": [[v, share(v)] for v in np.linspace(0, 1, 21).tolist()], "hydrogen_kg_h": flow, "electrolyzers_mw": flow * 54 / 1000, "even_eur_kg": (GAS + CO2_MWH * CO2) * H2_KG / 1000, "gas": year(0.0),
            "price": {str(h): year(0.5, h) for h in (2.0, 3.0, 4.0, 5.5)}, "volume": {str(v): year(v, 4.0) for v in (0.3, 0.5, 0.7, 1.0)}, "eur_per_t_co2": (4.0 * 1000 / H2_KG - GAS) / CO2_MWH,
            "two_weeks": {"gas": dispatch(PRICE[TWO_WEEKS], fuel_price(0.0, 0.0))[1], "mix": dispatch(PRICE[TWO_WEEKS], fuel_price(0.5, 4.0))[1]}}
''','Hours and profit of a gas power plant with hydrogen','''    a.add_argument("--volume", type=float, help="share of hydrogen by volume")
    a.add_argument("--hydrogen", type=float, default=4.0, help="EUR per kg of hydrogen")
    a.add_argument("--co2", type=float, default=CO2, help="EUR per t of CO2")
''','volume','''        if not 0 <= a.volume <= 1 or a.hydrogen < 0 or a.co2 < 0:
            raise SystemExit("volume must be between 0 and 1, prices 0 or more")
        out = year(a.volume, a.hydrogen, a.co2)
''',[price])
add('battery-for-steady-wind-power','''How much wind power does a steady user get in the same hour, and does a battery pay off?

The user needs as much power per year as the wind farm makes. The model follows a battery through all 8,760 hours of 2025.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --hours 6 --cell 80 --farm 200
''','',P+'''SPEED = column("wind_2025.csv", "wind_ms")               # m/s at 100 m in Papenburg, ERA5
FARM, HUB = 140.0, 164.0                                 # MW and height in m of a real wind farm (public)
ROUND, LONG = 0.88, 4.0                                  # BOUND: share of the power that the battery gives back, hours to fill or empty it
CELL = 110.0                                             # BOUND: EUR per kWh, 125 US dollars in October 2025 after Ember
YEAR = 0.07 / (1 - 1.07**-20) + 0.015                    # BOUND: 7 % interest, 20 years, 1.5 % upkeep per year
TWO_WEEKS = slice(0, 336)


def wind():
    """Output per MW. BOUND: simple curve from 3 to 11 m/s, off above 25 m/s, height exponent 0.14, 12 % losses."""
    v = SPEED * (HUB / 100) ** 0.14
    return 0.88 * np.where((v < 3) | (v > 25), 0, np.minimum((v**3 - 27) / (11.0**3 - 27), 1))


def battery(power, load, size):
    """MWh from the battery in every hour, and its level. It takes only surplus wind power. size in MWh."""
    level, out, levels = 0.0, np.zeros(len(power)), np.zeros(len(power))
    for t, gap in enumerate(power - load):
        if gap > 0:
            level += min(gap, size / LONG, (size - level) / ROUND) * ROUND
        else:
            out[t] = min(-gap, size / LONG, level)
            level -= out[t]
        levels[t] = level
    return out, levels


def user(hours, farm=FARM, cell=CELL):
    """hours: size of the battery in hours of the need."""
    power = farm * wind()
    load = power.mean()
    extra = np.maximum(power - load, 0)
    sold, size = float((extra * PRICE).sum() / extra.sum()), hours * load
    got = float(battery(power, load, size)[0].sum()) if size > 0 else 0.0
    cost = cell * 1000 * size * YEAR
    return {"load_mw": float(load), "battery_mwh": float(size), "covered": float((np.minimum(power, load).sum() + got) / (load * 8760)), "full_cycles": got / size if size else 0.0,
            "eur_mwh_lost": cost / got if got else None, "eur_mwh_sold": cost / got + sold / ROUND if got else None}


def results():
    power = FARM * wind()
    load, extra = power.mean(), np.maximum(power - power.mean(), 0)
    k = slice(0, 240)
    return {"full_hours": float(power.sum() / FARM), "load_mw": float(load), "surplus_gwh": float(extra.sum() / 1000), "surplus_eur_mwh": float((extra * PRICE).sum() / extra.sum()), "mean_price": float(PRICE.mean()),
            "battery": {str(h): user(h) for h in (0, 2, 4, 8, 12, 24, 48)}, "half_price": user(4, cell=CELL / 2)["eur_mwh_lost"], "two_weeks": float(battery(power[TWO_WEEKS], load, 4 * load)[0].sum()), "ten_days": power[k].tolist()}
''','Wind power for a steady user, with a battery','''    a.add_argument("--hours", type=float, help="size of the battery in hours of the need")
    a.add_argument("--cell", type=float, default=CELL, help="EUR per kWh of battery")
    a.add_argument("--farm", type=float, default=FARM, help="MW of the wind farm")
''','hours','''        if a.hours < 0 or a.cell < 0 or a.farm <= 0:
            raise SystemExit("hours and cell must be 0 or more, farm positive")
        out = user(a.hours, a.farm, a.cell)
''',[price,('wind_2025.csv',ST/'c11-c15/data/weather_2025.csv',[('papenburg_wind_ms','wind_ms')])])
add('solar-field-size-for-electrolyzers','''How many solar panels does an electrolyzer need, and is the sun alone enough?

Panels are cheaper than electrolyzers, so more panels than electrolyzers can make sense. Uses the weather of all 8,760 hours of 2025 in Brindisi.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --ratio 2 --invest 1200 --grid 70
''','from scipy.optimize import minimize_scalar\n','''TEMP, SUN = column("weather_2025.csv", "temp_c"), column("weather_2025.csv", "sun_wm2")   # degrees Celsius and W/m2, ERA5
KWH = 54.0                                               # kWh of power per kg of hydrogen
RENT = 0.07 / (1 - 1.07**-20)                            # BOUND: 7 % interest, 20 years
PLANT, PANELS = 2000.0, 700.0                            # BOUND: EUR per kW of electrolyzers and of panels. Upkeep 3 % and 1.5 % per year
GRID = 80.0                                              # BOUND: EUR per MWh of renewable power from the grid with all fees
PLAN_MW, PLAN_M3, PLAN_RATIO = 160.0, 260e6, 380 / 220   # MW, cubic metres of hydrogen per year, MW of panels per MW of electrolyzers in a public plan
NEED_HOURS = PLAN_M3 * 0.08988 * KWH / 1000 / PLAN_MW    # full hours per year that this amount needs. 0.08988 kg per normal cubic metre
'''+SUNF+'''

def plant(ratio, full=0.0, invest=PLANT, grid=GRID, sun=None):
    """ratio: MW of panels per MW of electrolyzers. full: full hours per year with power from the grid, 0 for none."""
    own = float(np.minimum(ratio * (solar() if sun is None else sun), 1).mean() * 8760)
    hours = max(own, full)
    cost = invest * 1000 * (RENT + 0.03) + PANELS * 1000 * ratio * (RENT + 0.015) + (hours - own) * grid
    return {"ratio": float(ratio), "sun_hours": own, "hours": hours, "eur_kg": cost * KWH / 1000 / hours}


def best(invest=PLANT, sun=None):
    """Ratio with the lowest cost without power from the grid."""
    return float(minimize_scalar(lambda r: plant(r, invest=invest, sun=sun)["eur_kg"], bounds=(0.5, 8), method="bounded", options={"xatol": 1e-10}).x)


def results():
    top, sample = best(), solar()[::26][:336]
    return {"target_t": PLAN_M3 * 0.08988 / 1000, "need_hours": NEED_HOURS, "panel_hours": float(solar().sum()), "ratio": {k: plant(r) for k, r in (("1", 1.0), ("plan", PLAN_RATIO), ("best", top), ("3", 3.0), ("4", 4.0))},
            "with_grid": plant(PLAN_RATIO, NEED_HOURS), "only_grid": plant(0.0, NEED_HOURS)["eur_kg"], "invest": {str(c): plant(PLAN_RATIO, invest=c)["eur_kg"] for c in (1000.0, 1500.0)},
            "best_by_invest": {str(c): best(c) for c in (1000.0, 2000.0, 3000.0)}, "curve": [[r, plant(r)["eur_kg"]] for r in np.linspace(1, 5, 41).tolist()], "sample": plant(best(sun=sample), sun=sample)["eur_kg"]}
''','Cost of hydrogen from solar power, by the size of the solar field','''    a.add_argument("--ratio", type=float, help="MW of panels per MW of electrolyzers")
    a.add_argument("--invest", type=float, default=PLANT, help="EUR per kW of electrolyzers")
    a.add_argument("--grid", type=float, help="EUR per MWh of power from the grid, or leave it out for solar power only")
''','ratio','''        if a.ratio <= 0 or a.invest < 0:
            raise SystemExit("ratio must be positive, invest 0 or more")
        out = plant(a.ratio, 0.0 if a.grid is None else NEED_HOURS, a.invest, a.grid or 0.0)
''',[('weather_2025.csv',ST/'c11-c15/data/weather_2025.csv',[('brindisi_temp_c','temp_c'),('brindisi_sun_wm2','sun_wm2')])])
for n,(t,data) in M.items():
    p=N/n
    for d in ('results','figures','tests','matlab','data','gams','.github/workflows'): (p/d).mkdir(parents=True,exist_ok=True)
    (p/'model.py').write_text(t)
    for f,src,cols in data:
        r=list(csv.DictReader(src.open())); cols=[c if isinstance(c,tuple) else (c,c) for c in cols]; k=next(x for x in r[0] if 'time' in x)
        (p/'data'/f).write_text('time_utc,'+','.join(c[1] for c in cols)+'\n'+''.join(x[k]+','+','.join(x[c[0]] for c in cols)+'\n' for x in r))
