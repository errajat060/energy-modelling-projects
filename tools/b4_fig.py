from pathlib import Path
N=Path('/home/user/new4'); OLD=Path('/home/user/new/town-heat-from-cheap-power')
t=(OLD/'figure.py').read_text(); HEAD=t[:t.index('s, names = ')]; TAIL='''
fig.tight_layout(w_pad=4)
fig.savefig(HERE / "figures" / "result.png", dpi=150)
'''
F={}
F['electrolyzer-beside-gas-reformer']='''r = R["ramp"]
bars(a, ["at once", *[f"{float(k):.0%}" for k in list(r)[1:]]], [v["saved_eur"] / 1e6 for v in r.values()], [GREY] + [TEAL] * 4, lambda v: f"{v:.2f}", "What a 54 MW electrolyzer saves in 2025", "million EUR per year", "change of the reformer per hour")
d = R["four_days"]
b.step(range(96), d["1.0"], where="post", color=GREY, lw=1.6, label="reformer changes at once")
b.step(range(96), d["0.02"], where="post", color=TEAL, lw=2.2, label="2 % per hour")
b.set(title="Four days in May", xlabel="hour", ylabel="t of hydrogen per hour, electrolyzer", xlim=(0, 96), ylim=(0, 1.35), xticks=range(0, 97, 24))
b.grid(axis="y", color="#E2E8F0", lw=0.8)
b.set_axisbelow(True)
b.legend(frameon=False, loc="upper left", ncols=2, fontsize=10)
'''
F['ammonia-cracking-hydrogen-yield']='''c = R["cases"]
bars(a, ["in the\\nammonia", "no\\nlosses", "good", "usual", "poor"], [R["inside_t_day"]] + [v["left_t_day"] for v in c.values()], [GREY] + [TEAL] * 4, lambda v: f"{v:.2f}", "Hydrogen from 28 t of ammonia per day", "t per day", "quality of the plant, assumed")
p = R["parts_mj_kg"]
bars(b, ["boil and\\nwarm up", "split the\\nammonia", "gases leave\\nat 150 °C"], list(p.values()), [AMBER] * 3, lambda v: f"{v:.2f}", "Where the heat goes", "MJ per kg of ammonia")
'''
F['steady-hydrogen-from-wind-and-sun']='''s = R["store"]
bars(a, ["none", "6 h", "12 h", "1 day", "2 days", "1 week"], [v * 100 for v in s.values()], [GREY] + [TEAL] * 5, lambda v: f"{v:.0f} %", "Need covered, half wind and half sun", "% of the need", "size of the store")
a.set_ylim(0, 100)
q = R["sun_part"]
lines(b, [float(k) * 100 for k in q], [("store for one day", [v["24"] * 100 for v in q.values()], TEAL), ("no store", [v["0"] * 100 for v in q.values()], GREY)], "Wind and sun together do better", "% of the power from the sun", "% of the need")
b.set_ylim(0, 100)
b.set_xticks(range(0, 101, 25))
'''
F['hydrogen-gas-turbine-dispatch']='''p = R["price"]
bars(a, ["natural\\ngas", *[f"{float(k):g}" for k in p]], [R["gas"]["hours"]] + [v["hours"] for v in p.values()], [GREY] + [TEAL] * 4, lambda v: f"{v:,.0f}", "Hours in operation, half hydrogen by volume", "hours in 2025", "price of hydrogen in EUR per kg")
a.yaxis.set_major_formatter("{x:,.0f}")
x, y = zip(*R["curve"], strict=True)
b.plot([v * 100 for v in x], [v * 100 for v in y], color=TEAL, lw=2)
b.plot([0, 100], [0, 100], color=GREY, ls="--", lw=1.2)
for k, v in R["energy"].items():
    b.plot(float(k) * 100, v * 100, "o", color=TEAL, ms=6)
    b.annotate(f"{v:.0%}", (float(k) * 100, v * 100), xytext=(-8, 7), textcoords="offset points", ha="right", fontweight="bold")
b.set(title="Half of the volume is not half of the energy", xlabel="% of hydrogen by volume", ylabel="% of hydrogen by energy", xlim=(0, 103))
b.grid(axis="y", color="#E2E8F0", lw=0.8)
b.set_axisbelow(True)
b.set_ylim(0, 112)
'''
F['battery-for-steady-wind-power']='''s = R["battery"]
bars(a, ["none", *list(s)[1:]], [v["covered"] * 100 for v in s.values()], [GREY] + [TEAL] * 6, lambda v: f"{v:.0f} %", "Need covered in the same hour", "% of the need", "battery in hours of the need")
a.set_ylim(0, 100)
k = list(s)[1:]
bars(b, k, [s[x]["eur_mwh_lost"] for x in k], [AMBER] * 6, lambda v: f"{v:.0f}", "Cost of each MWh that the battery adds", "EUR per MWh", "battery in hours of the need")
b.axhline(R["mean_price"], color=INK, ls="--", lw=1.2, label="mean market price of 2025")
b.legend(frameon=False, loc="upper left")
'''
F['solar-field-size-for-electrolyzers']='''x, y = zip(*R["curve"], strict=True)
a.plot(x, y, color=TEAL, lw=2)
top = R["ratio"]["best"]
a.plot(top["ratio"], top["eur_kg"], "o", color=INK, ms=8, zorder=3)
a.annotate(f'{top["eur_kg"]:.2f} EUR/kg at {top["ratio"]:.2f}', (top["ratio"], top["eur_kg"]), xytext=(0, -22), textcoords="offset points", ha="center", fontweight="bold")
a.set(title="Solar power only", xlabel="MW of panels per MW of electrolyzers", ylabel="EUR per kg of hydrogen", ylim=(0, 13), xlim=(1, 5))
a.grid(axis="y", color="#E2E8F0", lw=0.8)
a.set_axisbelow(True)
r = R["ratio"]
bars(b, ["1", "1.7", "2.25", "4", "1.7 and\\ngrid", "grid\\nonly"], [r[k]["eur_kg"] for k in ("1", "plan", "best", "4")] + [R["with_grid"]["eur_kg"], R["only_grid"]], [TEAL] * 4 + [AMBER, GREY], lambda v: f"{v:.2f}", "With power from the grid, the plant stands still less", "EUR per kg of hydrogen", "MW of panels per MW of electrolyzers")
'''
for n,x in F.items(): (N/n/'figure.py').write_text(HEAD+x+TAIL)
c=(OLD/'tests/test_model.py').read_text(); COMMON=c[:c.index('def test_without_a_store')]
T={}
T['electrolyzer-beside-gas-reformer']='''def test_fast_reformer_every_hour_stands_alone():
    gain = m.GAS_KWH * m.GAS_ALL - m.KWH * m.PRICE
    assert np.isclose(m.plan(1.0)[1], np.maximum(gain, 0).sum())


def test_reformer_keeps_its_speed():
    for ramp in (0.05, 0.02):
        made = m.plan(ramp, hours=m.TWO_WEEKS)[0]
        assert np.abs(np.diff(m.NEED - made)).max() <= ramp * m.REFORMER + 1e-7
        assert made.min() > -1e-9 and made.max() < m.CELLS + 1e-9


def test_slower_reformer_never_saves_more():
    saved = [m.plan(r, hours=m.TWO_WEEKS)[1] for r in (1.0, 0.1, 0.05, 0.02, 0.01, 0.0)]
    assert saved == sorted(saved, reverse=True) and saved[-1] >= 0


def test_reformer_that_cannot_change():
    """The electrolyzer then runs all the time or never."""
    gain = m.GAS_KWH * m.GAS_ALL - m.KWH * m.PRICE[m.TWO_WEEKS]
    assert np.isclose(m.plan(0.0, hours=m.TWO_WEEKS)[1], max(gain.sum(), 0), atol=1e-4)
'''
T['ammonia-cracking-hydrogen-yield']='''def test_mass_of_hydrogen_in_ammonia():
    """NH3: 14.007 parts of nitrogen and three times 1.008 parts of hydrogen."""
    assert np.isclose(m.YIELD, 3 * 1.008 / (14.007 + 3 * 1.008), atol=1e-4)


def test_heat_capacity_near_room_temperature():
    """Close to 25 C: 29.1 J/(mol K) for nitrogen and 28.8 for hydrogen."""
    for gas, known in (("N2", 29.1), ("H2", 28.8)):
        assert abs((m.warm(gas, 35) - m.warm(gas, 25)) * 100 - known) < 0.2


def test_ideal_loss_by_hand():
    by_hand = (1.370 + 0.122 + 45.90 / 17.031) / (m.YIELD * m.LHV)
    assert np.isclose(m.burned(25, 0), by_hand)


def test_store_follows_the_season():
    """The sum of a cosine: swing * 365 / pi days."""
    assert np.isclose(m.store(m.season(0.4)), 0.4 * 365 / np.pi, rtol=1e-3)
    assert m.store(np.ones(365)) < 1e-9


def test_worse_plants_leave_less():
    left = [v["left_t_day"] for v in m.results()["cases"].values()]
    assert left == sorted(left, reverse=True)
'''
T['steady-hydrogen-from-wind-and-sun']='''def test_plants_make_what_the_need_takes():
    for part in (0.0, 0.3, 1.0):
        assert np.isclose(m.made(part, size=1e9).mean(), 1)


def test_without_a_store():
    for part in (0.0, 0.5, 1.0):
        assert np.isclose(m.covered(part, 0), np.minimum(m.made(part), 1).mean())


def test_never_more_than_is_made():
    for hours in (0, 24, 168, 1e6):
        assert m.covered(0.5, hours) <= min(1, m.made(0.5).mean()) + 1e-9


def test_larger_store_covers_more():
    x = [m.covered(0.5, h) for h in (0, 6, 24, 168)]
    assert x == sorted(x)


def test_night_has_no_sun():
    assert m.solar().reshape(-1, 24)[:, 0].max() == 0 and m.solar().min() == 0
'''
T['hydrogen-gas-turbine-dispatch']='''def test_plan_is_the_best_of_all_plans():
    """Tries every way to switch the plant on and off in ten hours."""
    price = np.array([40, 95, 30, 120, 90, 60, 20, 150, 10, 99.0])
    cost = m.fuel_price(0.0, 0.0)
    best = 0.0
    for k in range(2**10):
        on = np.array([(k >> i) & 1 for i in range(10)])
        gain = np.maximum(*(m.POWER * x * (price - m.OM) - m.fuel(x) * cost for x in (m.LEAST, 1.0)))
        best = max(best, float((gain * on).sum() - m.START * m.POWER * (np.diff(np.r_[0, on]) == 1).sum()))
    assert np.isclose(m.dispatch(price, cost)[1], best)


def test_money_of_the_plan():
    cost = m.fuel_price(0.5, 3.0)
    load, earned = m.dispatch(m.PRICE, cost)
    on = load > 0
    by_hand = (m.POWER * load * (m.PRICE - m.OM) - np.where(on, m.fuel(load), 0) * cost).sum() - m.START * m.POWER * (np.diff(np.r_[0, on]) == 1).sum()
    assert np.isclose(earned, by_hand)
    assert set(np.unique(load)) <= {0.0, m.LEAST, 1.0}


def test_efficiency():
    assert np.isclose(m.POWER / m.fuel(1.0), m.ETA)
    assert np.isclose(0.5 * m.POWER / m.fuel(0.5), m.ETA * m.HALF)


def test_pure_fuels():
    assert m.share(0) == 0 and m.share(1) == 1
    assert np.isclose(m.fuel_price(0.5, m.results()["even_eur_kg"]), m.fuel_price(0.0, 0.0))


def test_dear_fuel_never_helps():
    earned = [m.year(0.5, h)["earned_eur"] for h in (2, 3, 4, 6)]
    assert earned == sorted(earned, reverse=True)
'''
T['battery-for-steady-wind-power']='''def test_small_case_by_hand():
    """5 MWh of surplus, 88 % come back, and only 1 MW can go in and out of a 4 MWh battery."""
    out, level = m.battery(np.array([6.0, 6.0, 0.0, 0.0]), 1.0, 4.0)
    assert np.allclose(level, [0.88, 1.76, 0.76, 0.0]) and np.allclose(out, [0, 0, 1, 0.76])


def test_battery_keeps_its_limits():
    power = m.FARM * m.wind()
    size = 4 * power.mean()
    out, level = m.battery(power, power.mean(), size)
    assert level.min() >= -1e-9 and level.max() <= size + 1e-6 and out.max() <= size / m.LONG + 1e-9
    assert np.all(out[power > power.mean()] == 0)


def test_covered_share():
    power = m.FARM * m.wind()
    assert np.isclose(m.user(0)["covered"], np.minimum(power / power.mean(), 1).mean())
    x = [m.user(h)["covered"] for h in (0, 4, 12, 48)]
    assert x == sorted(x) and x[-1] < 1


def test_size_of_the_farm_does_not_change_the_share():
    assert np.isclose(m.user(4, farm=10)["covered"], m.user(4, farm=500)["covered"])
'''
T['solar-field-size-for-electrolyzers']='''def test_best_ratio_is_better_than_its_neighbours():
    r = m.best()
    assert all(m.plant(r)["eur_kg"] <= m.plant(r + d)["eur_kg"] for d in (-0.5, -0.1, 0.1, 0.5))


def test_small_field_by_hand():
    """One MW of panels never makes more than one MW, so nothing is cut off."""
    assert m.solar().max() < 1
    assert np.isclose(m.plant(1.0)["sun_hours"], m.solar().sum())


def test_hours_that_the_plan_needs():
    """260 million cubic metres with 0.08988 kg each, 54 kWh per kg, 160 MW."""
    assert np.isclose(m.NEED_HOURS, 260e6 * 0.08988 * 54 / 1000 / 160)
    assert m.plant(4.0)["sun_hours"] < m.NEED_HOURS


def test_dear_electrolyzers_want_more_panels():
    x = [m.best(c) for c in (1000, 2000, 3000)]
    assert x == sorted(x)


def test_grid_only():
    cost = (m.PLANT * 1000 * (m.RENT + 0.03) + m.NEED_HOURS * m.GRID) * 0.054 / m.NEED_HOURS
    assert np.isclose(m.results()["only_grid"], cost)
'''
for n,x in T.items(): (N/n/'tests/test_model.py').write_text(COMMON.replace('for k in saved if abs','for k in saved if saved[k] != new[k] and abs' if 'battery' in n else 'for k in saved if abs')+x)
