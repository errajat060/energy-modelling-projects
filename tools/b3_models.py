import csv, json, subprocess, sys
from pathlib import Path
N=Path('/home/user/new3'); ST=Path('/home/user/wt-main/studies')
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
add('hydrogen-truck-liquid-or-gas','''From which distance is liquid hydrogen cheaper on the road than compressed hydrogen?

Liquid hydrogen needs more energy and a dear plant, but one truck carries much more. Prices of all 8,760 hours of 2025 give the mean price of power.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --day 30000 --truck 900 --road 2.2
''','',P+'''YEAR = 0.07 / (1 - 1.07**-20) + 0.03                     # BOUND: 7 % interest, 20 years, 3 % upkeep per year
LIQUID_KWH = 11.0                                        # kWh per kg to make hydrogen liquid. BOUND within 10 to 13, US Department of Energy
LOAD = {"liquid": 3500.0, "new": 1000.0, "old": 350.0}   # BOUND: kg per truck: liquid, compressed at 500 bar, compressed at 200 bar
ROAD = 2.5                                               # BOUND: EUR per km of truck with driver, paid there and back
PRESS = 0.35                                             # BOUND: EUR per kg for the compressor and its upkeep
DAY = 10000.0                                            # kg of hydrogen per day


def squeeze(low=30.0, high=500.0, stages=3, t=303.15):
    """kWh of power per kg of hydrogen, from low to high pressure in bar. Cooling to 30 C after each stage. BOUND: 75 % efficiency, 95 % motor.

    Real gas through the density p = rho R T (1 + b p), b from tables of hydrogen at 30 C.
    """
    b, r, k = 5.7e-4, 4.1242, 1.41                       # 1/bar, kJ/(kg K), ratio of the heat capacities
    ratio = (high / low) ** (1 / stages)
    total, p = 0.0, low
    for _ in range(stages):
        q = p * ratio
        total += (k / (k - 1) * r * t * (ratio ** ((k - 1) / k) - 1) + b * r * t * (q - p)) / 0.75 / 0.95
        p = q
    return total / 3600


def liquefier(day):
    """Million EUR for a plant that makes this many kg per day liquid. 50 for 6,000 and 800 for 200,000 kg (US Department of Energy), a power law between. BOUND: 1 EUR for 1 USD."""
    return 50 * (day / 6000) ** (np.log(16) / np.log(200 / 6))


def before(day):
    """EUR per kg before the first km: liquid, compressed."""
    power = float(PRICE.mean()) / 1000
    return float(LIQUID_KWH * power + liquefier(day) * 1e6 * YEAR / (day * 365)), float(squeeze() * power + PRESS)


def distance(day, truck, road=ROAD):
    """km from which liquid hydrogen is cheaper than compressed hydrogen in trucks with this many kg."""
    liquid, gas = before(day)
    return float((liquid - gas) / (2 * road * (1 / truck - 1 / LOAD["liquid"])))


def results():
    liquid, gas = before(DAY)
    km = list(range(0, 1001, 50))
    return {"compression_kwh": squeeze(), "liquid_eur": {str(int(d)): before(d)[0] for d in (DAY, 50000.0)}, "gas_eur": gas, "power_eur": LIQUID_KWH * float(PRICE.mean()) / 1000, "share": LIQUID_KWH / 33.33,
            "km": {str(int(d)): {k: distance(d, LOAD[k]) for k in ("new", "old")} for d in (DAY, 50000.0)}, "trucks": {k: DAY / v for k, v in LOAD.items()},
            "road": {str(r): {k: distance(DAY, LOAD[k], r) for k in ("new", "old")} for r in (2.0, 2.5, 3.0)},
            "way": km, "cost": {k: [(liquid if k == "liquid" else gas) + 2 * ROAD * x / v for x in km] for k, v in LOAD.items()}}
''','Distance from which liquid hydrogen is cheaper by truck','''    a.add_argument("--day", type=float, help="kg of hydrogen per day")
    a.add_argument("--truck", type=float, default=LOAD["new"], help="kg per truck with compressed hydrogen")
    a.add_argument("--road", type=float, default=ROAD, help="EUR per km of truck with driver")
''','day','''        if a.day <= 0 or not 0 < a.truck < LOAD["liquid"] or a.road <= 0:
            raise SystemExit("day and road must be positive, truck between 0 and 3,500 kg")
        liquid, gas = before(a.day)
        out = {"liquid_eur_kg": liquid, "compressed_eur_kg": gas, "liquid_is_cheaper_from_km": distance(a.day, a.truck, a.road)}
''',[price])
add('electrolyzer-size-and-oxygen','''Does a larger electrolyzer pay off, and what is the oxygen worth?

A plant with 30 instead of 20 MW can make the same hydrogen in cheaper hours. Uses the prices of all 8,760 hours of 2025.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --mw 25 --tonnes 2500 --invest 1500
''','',P+'''KWH = 54.0                                               # kWh of power per kg of hydrogen
YEAR = 0.07 / (1 - 1.07**-20) + 0.03                     # BOUND: 7 % interest, 20 years, 3 % upkeep per year
INVEST = 2000.0                                          # BOUND: EUR per kW of electrolyzers
NOW, LATER, TONNES = 20.0, 30.0, 2900.0                  # MW, MW of a larger plant, t of hydrogen per year (public)
OXYGEN = 31.998 / 2 / 2.016                              # kg of oxygen per kg of hydrogen
AIR = 0.25                                               # BOUND: kWh per kg of oxygen from air, a typical value of large plants
TWO_WEEKS = slice(0, 336)


def mean_price(mw, tonnes=TONNES, price=PRICE):
    """Mean price in EUR/MWh if the plant makes its hydrogen in the cheapest hours."""
    need = tonnes * KWH
    if mw * len(price) < need:
        raise ValueError("the plant is too small for this much hydrogen")
    p = np.sort(price)
    use = np.diff(np.r_[0, np.minimum(mw * np.arange(1, len(p) + 1), need)])
    return float((use * p).sum() / need)


def compare(mw, tonnes=TONNES, invest=INVEST):
    """EUR per kg for power and plant."""
    price = mean_price(mw, tonnes)
    power, plant = price * KWH / 1000, mw * 1000 * invest * YEAR / (tonnes * 1000)
    return {"mw": mw, "full_hours": tonnes * KWH / mw, "price_eur_mwh": price, "power_eur_kg": power, "plant_eur_kg": plant, "total_eur_kg": power + plant}


def results():
    small, large = compare(NOW), compare(LATER)
    saved = small["power_eur_kg"] - large["power_eur_kg"]
    oxygen = OXYGEN * AIR * small["price_eur_mwh"] / 1000
    hours = np.sort(PRICE[TWO_WEEKS])[:200]
    return {"size": {str(mw): compare(float(mw)) for mw in (20, 22, 25, 30, 35, 40)}, "saved_by_size": saved, "cost_of_size": large["plant_eur_kg"] - small["plant_eur_kg"],
            "limit_eur_kw": saved * TONNES / (LATER - NOW) / YEAR, "oxygen_kg": OXYGEN, "oxygen_t": OXYGEN * TONNES, "oxygen_kwh": OXYGEN * AIR, "oxygen_eur_kg": oxygen,
            "oxygen_eur_t_for_10_percent": small["power_eur_kg"] * 0.1 / OXYGEN * 1000, "two_weeks": float(hours.sum() * LATER * (1 - OXYGEN * AIR / KWH))}
''','Cost of hydrogen from a larger electrolyzer in cheaper hours','''    a.add_argument("--mw", type=float, help="MW of the electrolyzer")
    a.add_argument("--tonnes", type=float, default=TONNES, help="t of hydrogen per year")
    a.add_argument("--invest", type=float, default=INVEST, help="EUR per kW of electrolyzers")
''','mw','''        if min(a.mw, a.tonnes, a.invest) <= 0 or a.mw * 8760 < a.tonnes * KWH:
            raise SystemExit("all values must be positive, and the plant must be large enough for the hydrogen")
        out = compare(a.mw, a.tonnes, a.invest)
''',[price])
add('offshore-wind-surplus-steam','''How much of a steady need does a contract for wind power cover, and what is the surplus worth as steam?

The surplus goes to the market or through an electric boiler into steam, whichever brings more. Uses all 8,760 hours of 2025.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --contract 250 --boiler 100
''','from scipy.optimize import brentq\n',P+'''LAND = column("wind_2025.csv", "wind_ms")                # m/s at 100 m in Papenburg, ERA5
NEED = 100.0                                             # BOUND: MW, the same in every hour
HOURS = 3700.0                                           # BOUND: full hours per year at sea
CO2_MWH = 56.1 * 3.6 / 1000                              # t of CO2 per MWh of natural gas, IPCC
STEAM = 0.99 / 0.92 * (35.0 + CO2_MWH * 80.0)            # EUR that 1 MWh of power is worth as steam. BOUND: gas 35 EUR/MWh, CO2 80 EUR/t, electric boiler 99 %, gas boiler 92 %
BOILER = 150.0 * 1000 * (0.07 / (1 - 1.07**-20) + 0.03)  # EUR per MW and year. BOUND: 150 EUR per kW, 7 % interest, 20 years, 3 % upkeep
TWO_WEEKS = slice(0, 336)


def turbine(v):
    """Output per MW. BOUND: simple curve from 3 m/s to 12 m/s, off above 25 m/s, 12 % losses."""
    return 0.88 * np.where((v < 3) | (v > 25), 0, np.minimum((v**3 - 27) / (12.0**3 - 27), 1))


FACTOR = float(brentq(lambda k: turbine(k * LAND).sum() - HOURS, 1, 2))   # BOUND: the wind at sea follows the wind on land, only stronger
SEA = turbine(FACTOR * LAND)


def surplus(contract, boiler, hours=slice(None), fee=0.0):
    """EUR from the power that the site does not need. It is switched off when market and steam both lose money."""
    price, extra = PRICE[hours], np.maximum(contract * SEA[hours] - NEED, 0)
    worth = np.maximum(STEAM - fee, 0)
    steam = np.where(np.maximum(price, 0) < worth, np.minimum(extra, boiler), 0)
    return float(steam.sum() * worth + ((extra - steam) * np.maximum(price, 0)).sum()), steam, extra


def best_boiler(contract, fee=0.0):
    """MW of the electric boiler that earns most, in steps of 1 MW, and what it earns in EUR per year."""
    without, _, extra = surplus(contract, 0.0)
    sizes = np.arange(0, int(np.ceil(extra.max())) + 1, 1.0)
    gain = [surplus(contract, b, fee=fee)[0] - without - b * BOILER for b in sizes]
    return float(sizes[int(np.argmax(gain))]), float(max(gain))


def contract_of(mw, boiler=None, fee=0.0):
    if boiler is None:
        boiler = best_boiler(mw, fee)[0]
    market, _, extra = surplus(mw, 0.0)
    money, steam, _ = surplus(mw, boiler, fee=fee)
    some = extra.sum() > 0
    return {"cover": float(np.minimum(mw * SEA, NEED).sum() / NEED / 8760), "surplus_gwh": float(extra.sum() / 1000), "market_eur_mwh": float(market / extra.sum()) if some else None, "boiler_mw": boiler,
            "with_steam_eur_mwh": float(money / extra.sum()) if some else None, "gain_eur": float(money - market - boiler * BOILER), "steam_gwh": float(steam.sum() / 1000), "co2_t": float(steam.sum() * 0.99 / 0.92 * CO2_MWH)}


def results():
    extra = surplus(200, 0.0)[2]
    mw, gain = best_boiler(200, 20.0)
    return {"mean_price": float(PRICE.mean()), "steam_eur_mwh": STEAM, "factor": FACTOR, "contract": {str(c): contract_of(c) for c in (100, 150, 200, 300, 400)}, "fee_20": {"boiler_mw": mw, "gain_eur": gain},
            "zero_or_less": float(extra[PRICE <= 0].sum() / extra.sum()), "below_steam": float(extra[PRICE < STEAM].sum() / extra.sum()), "two_weeks": surplus(200, 76.0, TWO_WEEKS)[0]}
''','Cover of a steady need by wind power, and the value of the surplus','''    a.add_argument("--contract", type=float, help="MW of wind power in the contract")
    a.add_argument("--boiler", type=float, help="MW of the electric boiler, or leave it out for the best size")
    a.add_argument("--fee", type=float, default=0.0, help="EUR/MWh of fees on the power of the boiler")
''','contract','''        if a.contract <= 0 or a.fee < 0 or (a.boiler is not None and a.boiler < 0):
            raise SystemExit("contract must be positive, boiler and fee 0 or more")
        out = contract_of(a.contract, a.boiler, a.fee)
''',[price,('wind_2025.csv',ST/'c11-c15/data/weather_2025.csv',[('papenburg_wind_ms','wind_ms')])])
add('hydrogen-gas-network-blending','''How many homes must a town gas network have to take all the hydrogen from a solar plant?

The sun makes most hydrogen in summer, homes need most gas in winter. The model follows a tank hour by hour through 2025.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --limit 0.1 --tank 1000 --size 2
''','',''' SUN, TEMP = column("weather_2025.csv", "sun_wm2"), column("weather_2025.csv", "temp_c")   # W/m2 and degrees Celsius in Sestu, ERA5
PANELS, CELLS, TANK = 1.0, 0.5, 550.0                    # MW of panels, MW of electrolyzers, kg of hydrogen in the tank (public)
KWH = 54.0                                               # kWh of power per kg of hydrogen
H2_M3, GAS_M3, H2_KG = 10.8 / 3.6, 35.9 / 3.6, 33.33     # lower heating value: kWh per cubic metre of hydrogen and methane, kWh per kg of hydrogen
HOT, WARM = 250.0, 450.0                                 # BOUND: cubic metres of gas per home and year for hot water and cooking, and for heating
TWO_WEEKS = slice(4344, 4680)                            # July


def share(volume):
    """Share of the energy that comes from hydrogen if this share of the volume is hydrogen."""
    return volume * H2_M3 / (volume * H2_M3 + (1 - volume) * GAS_M3)


def made(size=1.0):
    """kg of hydrogen per hour. BOUND: 14 % losses of the panels, 0.4 % less per degree above 25 C. The electrolyzers follow the sun."""
    panels = np.maximum(0.86 * SUN / 1000 * (1 - 0.004 * (TEMP + 0.03 * SUN - 25)), 0)
    return size * np.minimum(PANELS * panels, CELLS) * 1000 / KWH


def home():
    """kWh of gas per home in every hour. BOUND: heating follows the degrees below 16 C of the day, from 6 to 22 h; hot water from 6 to 23 h."""
    h = np.arange(8760) % 24
    cold = np.repeat(np.maximum(16 - TEMP.reshape(-1, 24).mean(axis=1), 0), 24) * ((h >= 6) & (h < 22))
    hot = ((h >= 6) & (h < 23)).astype(float)
    return GAS_M3 * (HOT * hot / hot.sum() + WARM * cold / cold.sum())


def left_over(homes, limit, tank=TANK, size=1.0, hours=slice(None), years=2):
    """kg of hydrogen that find no place. The network takes as much as the limit allows, the rest waits in the tank. The last year counts."""
    kg, room = made(size)[hours], homes * home()[hours] * share(limit) / H2_KG
    level = lost = 0.0
    for _ in range(years):
        lost = 0.0
        for a, b in zip(kg, room, strict=True):
            level = max(level + a - b, 0.0)
            if level > tank:
                lost += level - tank
                level = tank
    return lost


def homes_needed(limit, tank=TANK, size=1.0):
    """Fewest homes that take all the hydrogen."""
    low, high = 0, 2**22
    while high - low > 1:
        mid = (low + high) // 2
        low, high = (low, mid) if left_over(mid, limit, tank, size) <= 1e-9 else (mid, high)
    return high


def homes_two_weeks(limit=0.2):
    """The same for two weeks in July that start with an empty tank, not rounded to whole homes."""
    low, high = 0.0, 1e6
    for _ in range(60):
        mid = (low + high) / 2
        low, high = (low, mid) if left_over(mid, limit, hours=TWO_WEEKS, years=1) <= 0 else (mid, high)
    return high


def results():
    kg, day = made().sum(), home().reshape(-1, 24).sum(axis=1)
    need = {str(v): homes_needed(v) for v in (0.05, 0.1, 0.2)}
    return {"kg": float(kg), "homes": need, "tank": {str(t): homes_needed(0.2, float(t)) for t in (0, 550, 2000)}, "homes_by_the_mean": float(kg / (day.sum() * share(0.2) / H2_KG)),
            "energy": {str(v): share(v) for v in (0.05, 0.1, 0.2)}, "less_energy_per_m3": 1 - (0.2 * 12.75 + 0.8 * 39.82) / 39.82, "lost_with_half": left_over(need["0.2"] // 2, 0.2) / float(kg),
            "summer": float(day[181:243].mean() / day.mean()), "winter": float(day[:59].mean() / day.mean()), "co2_t": float(kg * H2_KG / 1000 * 56.1 * 3.6 / 1000), "two_weeks": homes_two_weeks(),
            "month_kg": [float(x.sum()) for x in np.split(made(), np.cumsum([31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30])[:] * 24)],
            "month_gas": [float(x.sum() / day.sum()) for x in np.split(home(), np.cumsum([31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30]) * 24)]}
'''.replace(' SUN, TEMP','SUN, TEMP',1),'Homes that a gas network needs to take solar hydrogen','''    a.add_argument("--limit", type=float, help="highest share of hydrogen by volume, for example 0.1")
    a.add_argument("--tank", type=float, default=TANK, help="kg of hydrogen in the tank")
    a.add_argument("--size", type=float, default=1.0, help="size of the solar plant, 1 is the plant in Sestu")
''','limit','''        if not 0 < a.limit <= 1 or a.tank < 0 or a.size <= 0:
            raise SystemExit("limit must be between 0 and 1, tank 0 or more, size positive")
        out = {"hydrogen_kg": float(made(a.size).sum()), "share_of_the_energy": share(a.limit), "homes": homes_needed(a.limit, a.tank, a.size)}
''',[('weather_2025.csv',ST/'c16-c20/data/weather_2025.csv',[('sestu_temp_c','temp_c'),('sestu_sun_wm2','sun_wm2')])])
add('hydrogen-forklift-station-buffer','''How much does a store lower the peak load of a hydrogen station for forklifts, and how much CO2 does the power cause?

Linear programs for all 8,760 hours of 2025, solved with HiGHS. The CO2 of every hour comes from the measured German power generation.
Values marked BOUND are assumptions. Run: python model.py, or with your own values: python model.py --store 150 --vehicles 100
''','from scipy.optimize import brentq, linprog\nfrom scipy.sparse import diags_array, eye_array, hstack\n',P+'''GEN = {k: column("generation_2025.csv", f"{k}_mwh") for k in ("lignite", "hard_coal", "gas", "other_fossil", "other")}   # MWh per hour in Germany, SMARD.de
CO2 = {"lignite": 1119.0, "hard_coal": 860.0, "gas": 394.0, "other_fossil": 860.0}   # g per kWh, Umweltbundesamt 2026. BOUND: other fossil fuels like hard coal
GRID = sum(GEN[k] * f for k, f in CO2.items()) / sum(GEN.values())                   # g of CO2 per kWh in every hour, without imports
VEHICLES, KG = 230, 25 / 17                              # number of vehicles (public). BOUND: kg per vehicle and working day, 17 trucks of another fleet use 25 kg
KWH = 57.1                                               # kWh of power per kg: 54 for the electrolyzer and 3.1 for the compressor
GREY = 44.5 * 56.1 * 3.6 / 1000                          # kg of CO2 per kg of hydrogen from natural gas, BOUND: 44.5 kWh of gas per kg


def fills(vehicles=VEHICLES):
    """kg per hour. BOUND: two shifts on working days from 6 to 22 h, three times as many fills when a shift starts or ends. Hour 0 is midnight on Wednesday, 1 January 2025."""
    h = np.arange(8760)
    clock = h % 24
    weight = ((clock >= 6) & (clock < 22)) + 2.0 * np.isin(clock, (6, 13, 14, 21))
    return vehicles * KG * np.where((h // 24 + 2) % 7 < 5, weight, 0) / 24   # the weights of one day add up to 24


def week(vehicles=VEHICLES):
    return fills(vehicles)[120:288]                      # Monday to Sunday


def store_for(rate, use):
    """kg in the store that are needed if the plant can make rate kg per hour and the week repeats."""
    short = top = 0.0
    for u in np.r_[use, use]:
        short = max(0.0, short + u - rate)
        top = max(top, short)
    return top


def peak(store, vehicles=VEHICLES):
    """Smallest plant in MW for a store in kg."""
    use = week(vehicles)
    if store == 0:
        return float(use.max() * KWH / 1000)
    if store_for(use.mean() * (1 + 1e-9), use) <= store:
        return float(use.mean() * KWH / 1000)
    return float(brentq(lambda r: store_for(r, use) - store, use.mean() * (1 + 1e-9), use.max()) * KWH / 1000)


def plan(goal, store, mw, use):
    """kg per hour with the lowest sum of goal. The store starts and ends half full."""
    n = len(use)
    rhs = -use
    rhs[0] += store / 2
    r = linprog(np.r_[goal, np.zeros(n)], A_eq=hstack([-eye_array(n), diags_array([np.ones(n), -np.ones(n - 1)], offsets=[0, -1])]).tocsr(), b_eq=rhs,
                bounds=[(0, mw * 1000 / KWH)] * n + [(0, store)] * (n - 1) + [(store / 2, store / 2)], method="highs")
    if not r.success:
        raise RuntimeError(r.message)
    return r.x[:n]


def results():
    use, store = fills(), 300.0                          # BOUND: a store for 300 kg and a plant twice as large as the mean need
    mw = float(2 * week().mean() * KWH / 1000)
    runs = {"when it is used": use, "in the cheapest hours": plan(PRICE + 1e-3 * GRID, store, mw, use), "in the cleanest hours": plan(GRID + 1e-3 * PRICE, store, mw, use)}
    two = plan(PRICE[:336], store, mw, use[:336])
    return {"kg_day": VEHICLES * KG, "mean_mw": float(week().mean() * KWH / 1000), "peak": {str(s): peak(s) for s in (0, 50, 100, 200, 400)}, "mw": mw, "grey": GREY,
            "grid_mean": float(sum(GEN[k].sum() * f for k, f in CO2.items()) / sum(v.sum() for v in GEN.values())), "grid_low": float(np.percentile(GRID, 5)), "grid_high": float(np.percentile(GRID, 95)),
            "run": {k: {"co2": float(x @ GRID / x.sum() * KWH / 1000), "power_eur_kg": float(x @ PRICE / x.sum() * KWH / 1000)} for k, x in runs.items()}, "two_weeks": float(two @ PRICE[:336] * KWH / 1000)}
''','Smallest plant of a hydrogen station for forklifts','''    a.add_argument("--store", type=float, help="kg of hydrogen in the store")
    a.add_argument("--vehicles", type=int, default=VEHICLES, help="number of vehicles")
''','store','''        if a.store < 0 or a.vehicles <= 0:
            raise SystemExit("store must be 0 or more, vehicles positive")
        out = {"kg_per_working_day": a.vehicles * KG, "plant_mw": peak(a.store, a.vehicles), "mean_mw": float(week(a.vehicles).mean() * KWH / 1000)}
''',[price,('generation_2025.csv',ST/'c11-c15/data/generation_2025.csv',['lignite_mwh','hard_coal_mwh','gas_mwh','other_fossil_mwh','other_mwh'])])
for n,(t,data) in M.items():
    p=N/n
    for d in ('results','figures','tests','matlab','data','gams','.github/workflows'): (p/d).mkdir(parents=True,exist_ok=True)
    (p/'model.py').write_text(t)
    for f,src,cols in data:
        r=list(csv.DictReader(src.open())); cols=[c if isinstance(c,tuple) else (c,c) for c in cols]; k=next(x for x in r[0] if 'time' in x)
        (p/'data'/f).write_text('time_utc,'+','.join(c[1] for c in cols)+'\n'+''.join(x[k]+','+','.join(x[c[0]] for c in cols)+'\n' for x in r))
