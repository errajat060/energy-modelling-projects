from pathlib import Path
N=Path('/home/user/new3'); OLD=Path('/home/user/new/town-heat-from-cheap-power')
t=(OLD/'figure.py').read_text(); HEAD=t[:t.index('s, names = ')]; TAIL='''
fig.tight_layout(w_pad=4)
fig.savefig(HERE / "figures" / "result.png", dpi=150)
'''
F={}
F['hydrogen-truck-liquid-or-gas']='''for key, colour in (("old", GREY), ("new", AMBER), ("liquid", TEAL)):
    a.plot(R["way"], R["cost"][key], color=colour, lw=2)
for km in R["km"]["10000"].values():
    a.plot(km, R["cost"]["liquid"][0] + 5 * km / 3500, "o", color=INK, ms=7, zorder=3)
    a.annotate(f"{km:,.0f} km", (km, R["cost"]["liquid"][0] + 5 * km / 3500), xytext=(12, -17), textcoords="offset points", ha="left", fontweight="bold")
a.set(title="Cost on the road, 10,000 kg per day", xlabel="km from the plant to the customer", ylabel="EUR per kg, without the hydrogen itself", xlim=(0, 1000), ylim=(0, 9))
a.grid(axis="y", color="#E2E8F0", lw=0.8)
a.set_axisbelow(True)
for x, y, text in ((565, 8.3, "compressed, 350 kg per truck"), (440, 1.75, "compressed, 1,000 kg per truck"), (335, 4.85, "liquid, 3,500 kg per truck")):
    a.text(x, y, text, color=SOFT, fontsize=10)
k = R["km"]
bars(b, ["350 kg,\\nsmall plant", "350 kg,\\nlarge plant", "1,000 kg,\\nsmall plant", "1,000 kg,\\nlarge plant"], [k["10000"]["old"], k["50000"]["old"], k["10000"]["new"], k["50000"]["new"]], [GREY, GREY, AMBER, AMBER], lambda v: f"{v:,.0f}",
     "Distance from which liquid hydrogen is cheaper", "km", "kg per truck; plant for 10,000 or 50,000 kg per day")
'''
F['electrolyzer-size-and-oxygen']='''k = list(R["size"])
power, plant = ([R["size"][x][y] for x in k] for y in ("power_eur_kg", "plant_eur_kg"))
a.bar(k, power, color=TEAL, width=0.58, label="power", edgecolor="white", lw=1)
a.bar(k, plant, bottom=power, color=AMBER, width=0.58, label="electrolyzer", edgecolor="white", lw=1)
for x, p, q in zip(k, power, plant, strict=True):
    a.text(x, p + q + 0.08, f"{p + q:.2f}", ha="center", fontweight="bold")
a.set(title="Cost of the same 2,900 t per year", xlabel="MW of electrolyzers", ylabel="EUR per kg of hydrogen", ylim=(0, 7.9))
a.tick_params(length=0)
a.legend(frameon=False, loc="upper left", ncols=2)
bars(b, ["cheaper hours\\nwith 30 MW", "cost of\\n10 MW more", "use of\\nthe oxygen"], [R["saved_by_size"], R["cost_of_size"], R["oxygen_eur_kg"]], [TEAL, GREY, TEAL], lambda v: f"{v:.2f}", "What each step is worth", "EUR per kg of hydrogen")
'''
F['offshore-wind-surplus-steam']='''c = R["contract"]
bars(a, list(c), [v["cover"] * 100 for v in c.values()], [TEAL] * 5, lambda v: f"{v:.0f} %", "Need of 100 MW covered in the same hour", "% of the need", "MW of wind power in the contract")
a.set_ylim(0, 100)
k = list(c)[1:]
x = range(len(k))
for shift, key, name, colour in ((-0.2, "market_eur_mwh", "market only", GREY), (0.2, "with_steam_eur_mwh", "market and steam", TEAL)):
    b.bar_label(b.bar([i + shift for i in x], [c[q][key] for q in k], width=0.38, color=colour, label=name), [f"{c[q][key]:.0f}" for q in k], padding=-18, fontweight="bold", color="white")
b.axhline(R["mean_price"], color=INK, ls="--", lw=1.2, label="mean price of 2025")
b.set(title="What the surplus is worth", ylabel="EUR per MWh of surplus", xlabel="MW of wind power in the contract", ylim=(0, 125))
b.set_xticks(list(x), k)
b.tick_params(length=0)
b.legend(frameon=False, loc="upper left", ncols=3, fontsize=9.5, columnspacing=1.2, handlelength=1.4)
'''
F['hydrogen-gas-network-blending']='''months = list("JFMAMJJASOND")
kg = [x / sum(R["month_kg"]) * 100 for x in R["month_kg"]]
a.plot(range(12), kg, color=TEAL, lw=2, marker="o", ms=5, label="hydrogen from the sun")
a.plot(range(12), [x * 100 for x in R["month_gas"]], color=AMBER, lw=2, marker="o", ms=5, label="gas used by homes")
a.set(title="Hydrogen and need do not meet", ylabel="% of the year", xlabel="month of 2025", ylim=(0, 24))
a.set_xticks(range(12), months)
a.grid(axis="y", color="#E2E8F0", lw=0.8)
a.set_axisbelow(True)
a.legend(frameon=False, loc="upper center")
h = R["homes"]
bars(b, ["by the mean\\nof the year", "20 %", "10 %", "5 %", "20 %,\\nno tank"], [R["homes_by_the_mean"], h["0.2"], h["0.1"], h["0.05"], R["tank"]["0"]], [GREY, TEAL, TEAL, TEAL, AMBER], lambda v: f"{v:,.0f}", "Homes that must be connected", "homes", "highest share of hydrogen by volume")
b.yaxis.set_major_formatter("{x:,.0f}")
'''
F['hydrogen-forklift-station-buffer']='''p = R["peak"]
bars(a, ["none", *list(p)[1:]], list(p.values()), [GREY] + [TEAL] * 4, lambda v: f"{v:.2f}", "Smallest plant for 230 vehicles", "MW", "store in kg of hydrogen")
r = R["run"]
bars(b, ["when it\\nis used", "cheapest\\nhours", "cleanest\\nhours", "from\\nnatural gas"], [v["co2"] for v in r.values()] + [R["grey"]], [TEAL] * 3 + [GREY], lambda v: f"{v:.1f}", "CO₂ with power from the German grid in 2025", "kg of CO₂ per kg of hydrogen")
'''
for n,x in F.items(): (N/n/'figure.py').write_text(HEAD+x+TAIL)
c=(OLD/'tests/test_model.py').read_text(); COMMON=c[:c.index('def test_without_a_store')]
T={}
T['hydrogen-truck-liquid-or-gas']='''def test_both_ways_cost_the_same_at_the_distance():
    for day in (10000.0, 50000.0):
        for truck in (350.0, 1000.0):
            km, (liquid, gas) = m.distance(day, truck), m.before(day)
            assert np.isclose(liquid + 2 * m.ROAD * km / m.LOAD["liquid"], gas + 2 * m.ROAD * km / truck)


def test_compressor_needs_more_than_the_ideal_machine():
    """No machine can use less power than compression at a constant temperature."""
    least = 4.1242 * 303.15 * np.log(500 / 30) / 3600
    assert least < m.squeeze() < 2.5 * least
    assert m.squeeze(stages=5) < m.squeeze(stages=3) < m.squeeze(stages=1)


def test_known_costs_of_the_liquefier():
    assert np.isclose(m.liquefier(6000), 50) and np.isclose(m.liquefier(200000), 800)


def test_direction():
    assert m.distance(50000, 1000) < m.distance(10000, 1000)
    assert m.distance(10000, 1000, road=3.0) < m.distance(10000, 1000, road=2.0)
'''
T['electrolyzer-size-and-oxygen']='''def test_a_plant_that_never_stops_pays_the_mean_price():
    assert np.isclose(m.mean_price(20.0, 20 * 8760 / m.KWH), m.PRICE.mean())


def test_small_case_by_hand():
    price = np.array([50.0, 10.0, 30.0, 20.0])
    need = 2.5 * 20 / m.KWH                               # two and a half hours with 20 MW
    assert np.isclose(m.mean_price(20.0, need, price), (10 + 20 + 0.5 * 30) / 2.5)


def test_both_sizes_cost_the_same_at_the_limit():
    limit = m.results()["limit_eur_kw"]
    assert np.isclose(m.compare(20.0, invest=limit)["total_eur_kg"], m.compare(30.0, invest=limit)["total_eur_kg"])


def test_larger_plant_finds_cheaper_hours():
    price = [m.mean_price(mw) for mw in (20, 25, 30, 40, 60)]
    assert price == sorted(price, reverse=True)


def test_mass_of_oxygen():
    """Water is 2.016 parts of hydrogen and 15.999 parts of oxygen."""
    assert np.isclose(m.OXYGEN, 15.999 / 2.016)


def test_too_small_plant_is_refused():
    try:
        m.mean_price(10.0)
    except ValueError:
        return
    raise AssertionError("10 MW cannot make 2,900 t per year")
'''
T['offshore-wind-surplus-steam']='''def test_full_hours_and_power_curve():
    assert np.isclose(m.SEA.sum(), m.HOURS)
    assert np.allclose(m.turbine(np.array([0.0, 3.0, 12.0, 25.0, 25.1])), [0, 0, 0.88, 0.88, 0])


def test_energy_balance():
    c = m.contract_of(200)
    assert np.isclose(c["cover"] * m.NEED * 8760 + c["surplus_gwh"] * 1000, 200 * m.SEA.sum())


def test_every_hour_takes_the_best_use():
    boiler = 76.0
    money, _, extra = m.surplus(200, boiler)
    by_hand = 0.0
    for p, e in zip(m.PRICE, extra, strict=True):
        by_hand += max(min(e, s) * m.STEAM + (e - min(e, s)) * max(p, 0.0) for s in (0.0, boiler))
    assert np.isclose(money, by_hand)


def test_best_boiler_is_better_than_its_neighbours():
    mw, gain = m.best_boiler(200)
    start = m.surplus(200, 0.0)[0]
    assert all(m.surplus(200, mw + d)[0] - start - (mw + d) * m.BOILER <= gain for d in (-5, -1, 1, 5))


def test_fees_make_the_boiler_worth_less():
    gain = [m.best_boiler(200, fee)[1] for fee in (0.0, 10.0, 20.0, 60.0)]
    assert gain == sorted(gain, reverse=True) and gain[-1] == 0
'''
T['hydrogen-gas-network-blending']='''def test_gas_of_one_home():
    assert np.isclose(m.home().sum(), (m.HOT + m.WARM) * m.GAS_M3)


def test_share_of_the_energy():
    assert m.share(0) == 0 and m.share(1) == 1
    assert np.isclose(m.share(0.2), 0.2 * 10.8 / (0.2 * 10.8 + 0.8 * 35.9))


def test_homes_are_the_smallest_number():
    need = m.homes_needed(0.2)
    assert m.left_over(need, 0.2) <= 1e-9 < m.left_over(need - 1, 0.2)


def test_without_homes_everything_is_left_over():
    assert np.isclose(m.left_over(0, 0.2), m.made().sum())


def test_without_a_tank_the_hardest_hour_decides():
    made, room = m.made(), m.home() * m.share(0.2) / m.H2_KG
    hours = made > 0
    assert np.all(room[hours] > 0)
    assert m.homes_needed(0.2, 0.0) == int(np.ceil((made[hours] / room[hours]).max() - 1e-9))


def test_more_homes_or_a_larger_tank_never_lose_more():
    assert m.left_over(3000, 0.2) >= m.left_over(4000, 0.2) >= m.left_over(4000, 0.2, tank=2000)
'''
T['hydrogen-forklift-station-buffer']='''def test_one_week_has_five_working_days():
    days = m.week().reshape(7, 24).sum(axis=1)
    assert np.allclose(days, [m.VEHICLES * m.KG] * 5 + [0, 0])


def test_store_never_runs_empty():
    """Plays four weeks with the smallest plant. The store starts full."""
    for store in (50, 100, 200, 400):
        level, rate = float(store), m.peak(store) * 1000 / m.KWH
        for u in np.tile(m.week(), 4):
            level = min(level + rate - u, store)
            assert level > -1e-6


def test_larger_store_needs_a_smaller_plant():
    size = [m.peak(s) for s in (0, 50, 100, 200, 400)]
    assert size == sorted(size, reverse=True) and size[-1] >= m.week().mean() * m.KWH / 1000
    assert np.isclose(m.peak(1e6), m.week().mean() * m.KWH / 1000)


def test_plan_keeps_the_limits_of_the_store():
    use, mw = m.fills()[:336], 1.2
    made = m.plan(m.PRICE[:336], 300.0, mw, use)
    level = 150 + np.cumsum(made - use)
    assert level.min() > -1e-6 and level.max() < 300 + 1e-6 and np.isclose(level[-1], 150)
    assert made.max() <= mw * 1000 / m.KWH + 1e-6


def test_cleanest_hours_cause_least():
    r = json.loads((ROOT / "results" / "results.json").read_text(encoding="utf-8"))["run"]
    assert r["in the cleanest hours"]["co2"] == min(v["co2"] for v in r.values())
    assert r["in the cheapest hours"]["power_eur_kg"] == min(v["power_eur_kg"] for v in r.values())
'''
for n,x in T.items(): (N/n/'tests/test_model.py').write_text(COMMON.replace('for k in saved if abs','for k in saved if saved[k] != new[k] and abs' if 'surplus' in n else 'for k in saved if abs')+x)
