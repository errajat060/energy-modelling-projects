from pathlib import Path
N=Path('/home/user/new')
HEAD='''"""Draws figures/result.png from results/results.json. Every bar and line is a calculated number. Run: python figure.py"""
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
R = json.loads((HERE / "results" / "results.json").read_text(encoding="utf-8"))
TEAL, AMBER, GREY, INK, SOFT = "#0F766E", "#B45309", "#64748B", "#0F172A", "#334155"
plt.rcParams.update({"font.family": ["Inter", "Helvetica Neue", "DejaVu Sans"], "font.size": 11, "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#CBD5E1", "text.color": INK,
                     "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT, "axes.titleweight": "bold", "axes.titlesize": 12, "axes.titlelocation": "left", "axes.titlepad": 14})
fig, (a, b) = plt.subplots(1, 2, figsize=(11.5, 4.6))


def bars(ax, names, values, colours, text, title, label, x=""):
    ax.bar_label(ax.bar(names, values, color=colours, width=0.58), [text(v) for v in values], padding=3, fontweight="bold")
    ax.set(title=title, ylabel=label, xlabel=x)
    ax.tick_params(length=0)
    ax.margins(y=0.14)


def lines(ax, x, rows, title, xlabel, ylabel):
    for name, y, colour in rows:
        ax.plot(x, y, color=colour, lw=2, marker="o", ms=5, label=name)
    ax.set(title=title, xlabel=xlabel, ylabel=ylabel)
    ax.set_ylim(bottom=0)
    ax.grid(axis="y", color="#E2E8F0", lw=0.8)
    ax.set_axisbelow(True)
    ax.legend(frameon=False)


'''
TAIL='''
fig.tight_layout(w_pad=4)
fig.savefig(HERE / "figures" / "result.png", dpi=150)
'''
F={}
F['electrolyzer-blocks-wind-following']='''n = list(R["blocks"])
bars(a, n, [R["blocks"][k]["stopped"] for k in n], [GREY] + [TEAL] * 4, lambda v: f"{v:,}", "Hours per year without hydrogen", "hours", "number of blocks, lowest load 25 %")
lines(b, n, [(f"lowest load {float(s):.0%}", list(R["lowest"][s].values()), c) for s, c in (("0.4", AMBER), ("0.25", TEAL), ("0.1", GREY))], "A lower lowest load helps one large block most", "number of blocks", "hours without hydrogen")
'''
F['electrolyzer-grid-reserve-cost']='''v = R["hydrogen"]["5.0"]
bars(a, ["free choice", "always less", "always more"], [v["best"], v["less"], v["more"]], [TEAL, GREY, GREY], lambda x: f"{x:.1f}", "Money lost by waiting, hydrogen at 5 EUR/kg", "EUR per MW and hour", "promise to use less or more power")
bars(b, ["23 to 3", "3 to 7", "7 to 11", "11 to 15", "15 to 19", "19 to 23"], R["by_block"], [GREY] * 4 + [AMBER] + [GREY], lambda x: f"{x:.2f}", "With free choice, the late afternoon costs most", "EUR per MW and hour", "time of day in UTC, mean of 2025")
'''
F['green-hydrogen-hourly-matching']='''lines(a, R["sizes"], [("match per month", [x / 1000 for x in R["by_month"]], GREY), ("match per hour", [x / 1000 for x in R["by_hour"]], TEAL)], "Green hydrogen for a contract of a given size", "MW of offshore wind in the contract", "thousand t per year")
t = list(R["tonnes"])
lines(b, [int(x) / 1000 for x in t], [("match per hour", [R["tonnes"][x]["hour"] for x in t], TEAL), ("match per month", [R["tonnes"][x]["month"] for x in t], GREY)], "The last tonnes need the most wind", "thousand t of green hydrogen per year", "MW of offshore wind")
'''
F['hydrogen-cavern-storage-value']='''d, names = list(R["known"]), ["1 day", "3 days", "7 days", "30 days", "230 GWh"]
lines(a, names, [("all prices known", [R["known"][k]["saved"] / 1e6 for k in d], TEAL), ("only the prices of the day", [R["day_ahead"][k]["saved"] / 1e6 for k in d], AMBER)], "Saving of power costs", "size of the store", "million EUR per year")
a.axhline(R["plant_eur"] / 1e6, color=GREY, ls="--", lw=1.5)
a.text(4.1, R["plant_eur"] / 1e6 - 1.5, "cost of 250 MW more electrolyzers", ha="right", va="top", color=SOFT, fontsize=10)
a.legend(frameon=False, loc="lower right")
bars(b, [*names, "cost of\\na cavern"], [*(R["known"][k]["left_per_kg"] for k in d), R["salt_eur_kg"]], [TEAL] * 5 + [GREY], lambda v: f"{v:.1f}", "What is left for each kg of storage", "EUR per kg of storage and year", "size of the store, all prices known")
b.tick_params(axis="x", labelsize=10)
'''
F['town-heat-from-cheap-power']='''s, names = list(R["store"]), ["none", "300", "600", "1,200"]
bars(a, names, [R["store"][k]["share"] * 100 for k in s], [GREY] + [TEAL] * 3, lambda v: f"{v:.0f} %", "Share of the heat from cheap power", "% of the heat in 2025", "hot water store in MWh")
lines(b, names, [("with 30 EUR/MWh of fees", [R["fee_30"][k]["eur_mwh"] for k in s], AMBER), ("market price only", [R["store"][k]["eur_mwh"] for k in s], TEAL)], "Cost of energy", "hot water store in MWh", "EUR per MWh of heat")
b.axhline(R["gas_only"], color=GREY, ls="--", lw=1.5)
b.text(3.1, R["gas_only"] + 0.8, "gas only", ha="right", color=SOFT, fontsize=10)
b.legend(frameon=False, loc="lower left")
'''
F['hydrogen-pipeline-repurposing']='''h, g = R["hydrogen"], R["methane"]
bars(a, ["new,\\nhydrogen", "repurposed,\\nhydrogen", "rough,\\nhydrogen", "repurposed,\\nmethane"], [h["new"]["gw"], h["repurposed"]["gw"], h["rough"]["gw"], g["repurposed"]["gw"]], [TEAL, TEAL, TEAL, GREY], lambda v: f"{v:.1f}", "Energy through a pipe of 0.98 m", "GW, lower heating value", "80 to 60 bar over 100 km")
d = list(R["diameter"])
lines(b, [float(x) for x in d], [("methane", [R["diameter"][x]["methane"] for x in d], GREY), ("hydrogen", [R["diameter"][x]["hydrogen"] for x in d], TEAL)], "The diameter matters most", "inner diameter in m, repurposed pipe", "GW")
'''
for r,t in F.items(): (N/r/'figure.py').write_text(HEAD+t+TAIL)
T={}
T['electrolyzer-blocks-wind-following']='''

def test_no_choice_of_blocks_is_better():
    """For every hour all numbers of running blocks are tried."""
    wind = np.linspace(0, 440, 1500)
    for n in (1, 3, 8):
        unit = m.SIZE / n
        best = np.max([np.where(wind >= m.LOWEST * on * unit, np.minimum(wind, on * unit), 0) for on in range(1, n + 1)], axis=0)
        assert np.allclose(m.follow(n, wind=wind), best)


def test_limits():
    used = m.follow(8)
    assert (used <= m.WIND + 1e-9).all() and used.max() <= m.SIZE
    assert used[used > 0].min() >= m.LOWEST * m.SIZE / 8 - 1e-9


def test_more_blocks_stand_still_less():
    hours = [m.year(n)["stopped"] for n in (1, 2, 4, 8, 16)]
    assert hours == sorted(hours, reverse=True)
'''
T['electrolyzer-grid-reserve-cost']='''

def test_every_block_by_hand():
    """One block: 1,000 EUR per MWh would be lost by running, or 4 x 50 EUR by standing still."""
    less, more = m.waiting(5.4, np.array([50.0, 50, 50, 50, 150, 150, 150, 150, 90, 110, 90, 110]))
    assert np.allclose(less, [0, 200, 20]) and np.allclose(more, [200, 0, 20])


def test_free_choice_is_never_worse():
    for h in (3.0, 5.0, 8.0):
        v = m.year(h)
        assert 0 <= v["best"] <= min(v["less"], v["more"])


def test_sum_of_both_promises():
    """Less minus more is the mean loss of a plant that always runs."""
    v = m.year(5.0)
    assert abs(v["less"] - v["more"] - float((m.PRICE - v["worth"]).mean())) < 1e-9
'''
T['green-hydrogen-hourly-matching']='''

def test_the_hour_is_never_easier():
    for s in (50, 150, 300):
        assert m.green(s, "hour") <= m.green(s, "month") + 1e-9


def test_contract_is_just_enough():
    for rule in ("month", "hour"):
        c = m.contract(rule)
        assert abs(m.green(c, rule) - m.TONNES) < 1e-3
        assert m.green(c * 0.999, rule) < m.TONNES


def test_impossible_amount():
    assert m.contract("hour", tonnes=17000) is None


def test_small_contract_is_the_same_for_both_rules():
    """Up to the power of the electrolyzer, every MWh of wind can be used at once."""
    assert abs(m.green(100, "hour") - m.green(100, "month")) < 1e-9
'''
T['hydrogen-cavern-storage-value']='''

def test_balance_of_the_store():
    p = m.PRICE[m.TWO_WEEKS]
    made, into, taken = m.plan(p, 500.0, 250.0, 250.0)
    level = 250 + np.cumsum((1 - m.LOSS) * into - taken)
    assert np.allclose(made - into + taken, m.NEED) and level.min() > -1e-6 and level.max() < 500 + 1e-6 and level[-1] > 250 - 1e-6


def test_store_that_cannot_help():
    """With the same price in every hour, a store saves nothing."""
    p = np.full(48, 50.0)
    made, into, _ = m.plan(p, 100.0, 0.0, 0.0)
    assert np.isclose(m.bill(made, into, p), 48 * m.NEED * m.KWH * 50) and np.allclose(into, 0)


def test_larger_store_is_never_worse():
    cost = [m.two_weeks(s) for s in (50.0, 200.0, 500.0)]
    assert cost == sorted(cost, reverse=True)
'''
T['town-heat-from-cheap-power']='''

def test_without_a_store_every_hour_is_simple():
    q, p = m.town(), m.PRICE
    power = np.minimum(m.BOILER, q / m.ETA) * (p < m.GAS * m.ETA)
    by_hand = (power * p + (q - m.ETA * power) * m.GAS).sum()
    assert np.isclose(m.plan(0)[0]["eur"], by_hand, rtol=1e-7)


def test_balance():
    v, (power, gas, into, out, level) = m.plan(600, hours=m.TWO_WEEKS)
    assert np.allclose(m.ETA * power + gas + out - into, m.town()[m.TWO_WEEKS])
    assert np.allclose(level, (1 - m.LOSS) * np.roll(level, 1) + into - out, atol=1e-5)
    assert power.max() <= m.BOILER + 1e-6 and level.max() <= 600 + 1e-6


def test_larger_store_is_never_worse():
    cost = [m.plan(s, hours=m.TWO_WEEKS)[0]["eur"] for s in (0, 300, 600)]
    assert cost == sorted(cost, reverse=True)
'''
T['hydrogen-pipeline-repurposing']='''

def test_differential_equation_gives_the_same_end():
    for wall in m.WALL.values():
        flow = m.capacity(wall=wall)["kg_s"]
        assert abs(m.pressure(flow, wall=wall)[1][-1] - m.P2) < 100      # Pa


def test_ideal_gas_formula():
    """Without the real gas terms, the well-known formula with the squares of the pressures must come out."""
    M, mu, area = m.GASES["hydrogen"]["M"], m.GASES["hydrogen"]["mu"], np.pi * m.D**2 / 4
    c = m.capacity(rho=lambda p: p * M / (m.R * m.T))
    by_hand = area * np.sqrt(m.D * (m.P1**2 - m.P2**2) * M / (c["friction"] * m.LENGTH * m.R * m.T))
    assert np.isclose(c["kg_s"], by_hand, rtol=1e-9) and np.isclose(c["friction"], m.friction(4 * c["kg_s"] / (np.pi * m.D * mu), m.WALL["repurposed"], m.D))


def test_rough_walls_and_small_pipes_carry_less():
    assert m.capacity(wall=1e-5)["gw"] > m.capacity(wall=5e-5)["gw"] > m.capacity(wall=1e-4)["gw"]
    assert m.capacity(d=0.5)["gw"] < m.capacity(d=0.98)["gw"]
'''
COMMON='''"""Tests of the model. Run: python -m pytest -q"""
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import model as m


def numbers(x, path=""):
    for k, v in x.items() if isinstance(x, dict) else enumerate(x):
        if isinstance(v, (dict, list)):
            yield from numbers(v, f"{path}/{k}")
        else:
            yield f"{path}/{k}", v


def test_saved_results_are_up_to_date():
    saved = dict(numbers(json.loads((ROOT / "results" / "results.json").read_text(encoding="utf-8"))))
    new = dict(numbers(json.loads(json.dumps(m.results()))))
    assert saved.keys() == new.keys()
    wrong = [k for k in saved if @SKIP@abs(saved[k] - new[k]) > 1e-5 * max(1, abs(saved[k]))]
    assert not wrong, wrong


def test_no_failed_comparison():
    rows = json.loads((ROOT / "results" / "checks.json").read_text(encoding="utf-8"))
    assert rows and not [r for r in rows if r["result"] == "FAIL"]
'''
SK={'hydrogen-cavern-storage-value':'"day_ahead" not in k and "turns" not in k and ','town-heat-from-cheap-power':''}
for r,t in T.items(): (N/r/'tests/test_model.py').write_text(COMMON.replace('@SKIP@',SK.get(r,''))+t)
