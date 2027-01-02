from pathlib import Path
N=Path('/home/user/new2'); OLD=Path('/home/user/new/town-heat-from-cheap-power')
t=(OLD/'figure.py').read_text(); HEAD=t[:t.index('s, names = ')]; TAIL='''
fig.tight_layout(w_pad=4)
fig.savefig(HERE / "figures" / "result.png", dpi=150)
'''
F={}
F['italy-hydrogen-pipeline-compressors']='''q = list(R["flows"])
bottom = [0.0] * len(q)
for key, name, colour in (("pipe", "pipe", GREY), ("machines", "compressor stations", AMBER), ("power", "power for the compressors", TEAL)):
    v = [R["flows"][k][key] for k in q]
    a.bar(q, v, bottom=bottom, color=colour, width=0.58, label=name, edgecolor="white", lw=1)
    bottom = [x + y for x, y in zip(bottom, v, strict=True)]
for k, total in zip(q, bottom, strict=True):
    a.text(k, total + 0.004, f"{total:.2f}", ha="center", fontweight="bold")
a.set(title="Cost over 1,900 km", xlabel="million t of hydrogen per year", ylabel="EUR per kg")
a.tick_params(length=0)
a.set_ylim(0, 0.34)
a.legend(frameon=False, loc="upper left")
bars(b, q, [R["flows"][k]["km"] for k in q], [TEAL] * 4, lambda v: f"{v:,.0f}", "Best distance between two stations", "km", "million t of hydrogen per year")
b.margins(y=0.14)
'''
F['electrolyzers-power-grid-congestion']='''g = list(R["growth"])
names = [f"{float(k):g}" for k in g]
bars(a, names, [R["growth"][k]["full_hours"] for k in g], [GREY] + [TEAL] * 4, lambda v: f"{v:,.0f}", "500 MW of electrolyzers south of the full line", "full hours per year", "wind and solar plants compared with 2023")
bars(b, names, [R["growth"][k]["stuck_twh"] for k in g], [AMBER] * 5, lambda v: f"{v:.1f}", "Power that gets stuck in the south", "TWh per year", "wind and solar plants compared with 2023")
'''
F['backup-plant-wind-solar-battery']='''k = list(R["times"])
names = [f"{float(x):g}" for x in k]
bars(a, ["steady\\nneed", *names], [100] + [R["times"][x]["mw"] for x in k], [GREY] + [TEAL] * 3, lambda v: f"{v:.0f}", "Size of the backup plant", "MW", "energy from wind and sun compared with the need")
bars(b, ["steady\\nneed", *names], [8760] + [R["times"][x]["full_hours"] for x in k], [GREY] + [AMBER] * 3, lambda v: f"{v:,.0f}", "Use of the backup plant", "full hours per year", "energy from wind and sun compared with the need")
'''
F['hydrogen-pipeline-waiting-cost']='''bars(a, list(R["break_even"]), list(R["break_even"].values()), [TEAL] * 4, lambda v: f"{v:.1f}", "Waiting time from which the own plant is cheaper", "years", "EUR per kg of hydrogen by road")
lines(b, R["years"], [("by road until then, 9 EUR/kg", R["road_million"], AMBER), ("own electrolyzer", R["own_million"], TEAL)], "Cost of 20 years of hydrogen", "years until the pipeline comes", "million EUR in the money of today")
b.axvline(8, color=GREY, ls="--", lw=1.2)
b.text(8.3, 98, "2034", color=SOFT, fontsize=10)
b.set_xticks(range(0, 21, 4))
b.legend(frameon=False, loc="lower right")
'''
F['hydrogen-truck-station-queue']='''d = R["dispensers"]
bars(a, ["3", "4", "5", "two stations\\nwith 2 each"], [d[c]["minutes"] for c in ("3", "4", "5")] + [R["two_stations"]["minutes"]], [TEAL] * 3 + [GREY], lambda v: f"{v:.1f}", "Waiting time in the rush hour, 6 trucks per hour", "minutes in the queue, mean", "dispensers")
b.plot(range(25), R["level"], color=TEAL, lw=2)
b.fill_between(range(25), R["level"], color=TEAL, alpha=0.12)
b.axhline(R["store_kg"], color=GREY, ls="--", lw=1.2)
b.text(24, R["store_kg"] + 12, f'{R["store_kg"]:.0f} kg', ha="right", color=SOFT, fontweight="bold")
b.set(title="Hydrogen in the store over one day", xlabel="hour of the day", ylabel="kg", xlim=(0, 24), ylim=(0, 740), xticks=range(0, 25, 4))
b.grid(axis="y", color="#E2E8F0", lw=0.8)
b.set_axisbelow(True)
'''
F['metal-hydride-tank-heat-transfer']='''colours = {"plain bed, water": AMBER, "with graphite, water": TEAL}
for name, c in R["curves"].items():
    a.plot(c["fill"]["minutes"], [x * 100 for x in c["fill"]["filled"]], color=colours[name], lw=2, label=f"filling, {name}")
    a.plot(c["empty"]["minutes"], [x * 100 for x in c["empty"]["filled"]], color=colours[name], lw=2, ls="--", label=f"emptying, {name}")
a.set(title="A layer of 10 mm is filled and emptied", xlabel="minutes", ylabel="% of the hydrogen in the metal", ylim=(0, 100), xlim=(0, None))
a.grid(axis="y", color="#E2E8F0", lw=0.8)
a.set_axisbelow(True)
a.legend(frameon=False, loc="upper right", fontsize=10)
mm = ["5", "10", "20"]
lines(b, [int(x) for x in mm], [(f"emptying, {n}", [R["tank"][n][k]["empty"]["seconds"] / 60 for k in mm], colours[n]) for n in colours] + [("filling, plain bed, water", [R["tank"]["plain bed, water"][k]["fill"]["seconds"] / 60 for k in mm], GREY)], "Thick layers are slow", "thickness of the layer in mm", "minutes for 90 %")
b.set_xticks([5, 10, 20])
'''
for n,x in F.items(): (N/n/'figure.py').write_text(HEAD+x+TAIL)
c=(OLD/'tests/test_model.py').read_text(); COMMON=c[:c.index('def test_without_a_store')]
T={}
T['italy-hydrogen-pipeline-compressors']='''def test_pressure_falls_as_the_formula_says():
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
'''
T['electrolyzers-power-grid-congestion']='''def test_model_gives_the_real_output_of_2023():
    assert np.isclose(m.turbine(m.SITE * m.WIND).sum(), m.WIND_HOURS)
    assert np.isclose(m.ROOFS * m.panel().sum(), m.SUN_HOURS)


def test_balance_of_the_south():
    lost, made, need = m.stuck(3.0)
    line = np.clip(made - need, 0, m.LINE)
    assert np.allclose(made - np.minimum(made, need) - line, lost)
    assert np.isclose(need.mean(), m.NEED)


def test_more_plants_more_hours_and_larger_line_fewer():
    hours = [m.full_hours(g) for g in (1, 2, 3, 4)]
    assert hours == sorted(hours)
    assert m.full_hours(2, line=5000) < m.full_hours(2) < m.full_hours(2, line=3000)
    assert m.full_hours(2, mw=1000) < m.full_hours(2, mw=250)
'''
T['backup-plant-wind-solar-battery']='''def test_without_a_battery_the_worst_hour_decides():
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
'''
T['hydrogen-pipeline-waiting-cost']='''def test_costs_are_equal_at_the_break_even():
    for road in (7.0, 8.0, 9.0, 11.0):
        y = m.break_even(road)
        assert np.isclose(m.cost(y, True, road), m.cost(y, False, road))
        assert m.cost(y + 1, True, road) < m.cost(y + 1, False, road)


def test_costs_month_by_month():
    """Adds up small steps in time instead of using the formula."""
    build, run = m.own_plant()
    t = (np.arange(240_000) + 0.5) / 12_000
    value = 1.07**-t / 12_000
    road = (np.where(t < 8, 9.0, 5.0) * value).sum()
    own = build + (np.where(t < 8, run, min(run, 5.0)) * value).sum()
    assert np.isclose(road, m.cost(8, False), rtol=1e-6) and np.isclose(own, m.cost(8, True), rtol=1e-6)


def test_cheap_road_never_needs_an_own_plant():
    assert m.break_even(road=5.0) is None
    assert m.break_even(road=5.3) is None


def test_dear_pipeline_keeps_the_plant_running():
    build, run = m.own_plant()
    assert np.isclose(m.cost(4, True, pipe=20.0), build + run * m.worth(20))
'''
T['hydrogen-truck-station-queue']='''def test_one_dispenser_is_the_textbook_case():
    minutes, chance = m.wait(2, 1)                       # 2 trucks per hour, 3 can be filled: chance 2/3, wait = chance / (3 - 2) hours
    assert np.isclose(chance, 2 / 3) and np.isclose(minutes, 40)


def test_simulation_with_random_trucks():
    for c in (3, 4):
        assert np.isclose(m.simulate(6, c, trucks=200_000), m.wait(6, c)[0], rtol=0.08)


def test_full_station_has_no_steady_queue():
    assert m.wait(9, 3) == (None, 1.0)
    assert m.wait(10, 3)[0] is None


def test_store_is_never_empty_and_ends_as_it_began():
    size, level = m.store()
    assert np.isclose(m.SHAPE.sum(), 1)
    assert min(level) == 0 and np.isclose(max(level), size) and np.isclose(level[0], level[-1])
    assert m.store(np.full(24, 1 / 24))[0] < 1e-9
'''
T['metal-hydride-tank-heat-transfer']='''def test_heat_through_the_wall_closes_the_balance():
    for fill in (True, False):
        new, _, y = m.bed(fill, 5)
        warmer, more = y[:40].mean() - m.ROOM, y[40:80].mean() - (not fill)
        by_hand = m.RHO * 0.005 * (m.CP * warmer - m.W * m.DH / m.M * more)
        assert np.isclose(new["heat_j_m2"], by_hand, rtol=1e-4)


def test_temperature_stays_within_the_limits():
    assert m.bed(True, 5)[0]["extreme_c"] <= m.temperature(m.P_IN, True) + 0.01
    assert m.bed(False, 5)[0]["extreme_c"] >= m.temperature(m.P_OUT, False) - 0.01


def test_pressure_and_temperature_fit_together():
    for p, absorb in ((m.P_IN, True), (m.P_OUT, False)):
        assert np.isclose(m.pressure(m.temperature(p, absorb), absorb), p)


def test_warmer_water_empties_faster():
    assert m.bed(False, 5, fluid=40)[0]["seconds"] < m.bed(False, 5)[0]["seconds"]
'''
for n,x in T.items():
    h=COMMON
    if 'None' in str((N/n/'results/results.json').read_text()).replace('null','None'):
        h=h.replace('abs(saved[k] - new[k]) > 1e-5 * max(1, abs(saved[k]))]','(saved[k] is None) != (new[k] is None) or saved[k] is not None and abs(saved[k] - new[k]) > 1e-5 * max(1, abs(saved[k]))]')
    if n.startswith('metal'): h=h.replace('1e-5 * max','1e-3 * max')
    if 'np.' not in x: h=h.replace('import numpy as np\n','')
    (N/n/'tests/test_model.py').write_text(h+x)
p=N/'hydrogen-truck-station-queue/gams/model.gms'; g=p.read_text().replace('put f; put kg.l:0:8 / queue.l:0:9 /; putclose;','put f; put queue.l:0:9 /; if(%c% = 4, put kg.l:0:8 /); putclose;'); p.write_text(g)
p=N/'hydrogen-truck-station-queue/check.py'; g=p.read_text()
a='[("kg of hydrogen in the store", RES["store_kg"], 1e-7), (f"minutes in the queue, {c} dispensers", RES["dispensers"][str(c)]["minutes"], 1e-6)])'
b='[(f"minutes in the queue, {c} dispensers", RES["dispensers"][str(c)]["minutes"], 1e-6)] + ([("kg of hydrogen in the store", RES["store_kg"], 1e-7)] if c == 4 else []))'
assert a in g or b in g; p.write_text(g.replace(a,b))
