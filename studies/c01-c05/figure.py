"""Draws docs/figures/company_batch1_gate.png from data/results.json. Every bar is a calculated number."""
import json
from pathlib import Path
import matplotlib
import numpy as np
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).parent
R = json.loads((HERE/"data"/"results.json").read_text())
CHECKS = json.loads((HERE/"data"/"checks.json").read_text())
TEAL, AMBER, GREY, INK = "#0F766E", "#B45309", "#64748B", "#0F172A"
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 10.5, "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#CBD5E1",
                     "text.color": INK, "axes.labelcolor": "#334155", "xtick.color": "#334155", "ytick.color": "#334155", "axes.titleweight": "bold", "axes.titlesize": 11.5, "axes.titlelocation": "left"})
fig, ax = plt.subplots(3, 2, figsize=(11, 12))


def bars(a, names, values, colours, text, title, label, x=""):
    b = a.bar(names, values, color=colours, width=.58)
    a.bar_label(b, [text(v) for v in values], padding=3, fontweight="bold")
    a.set_title(title, pad=12); a.set_ylabel(label); a.set_xlabel(x); a.tick_params(length=0); a.margins(y=.14)


a, f = ax[0, 0], R["C01"]["farms"]
mid = [v["median_t"] for v in f.values()]
a.bar(list(f), mid, color=TEAL, width=.58)
a.errorbar(range(len(f)), mid, [[m - v["low_t"] for m, v in zip(mid, f.values())], [v["high_t"] - m for m, v in zip(mid, f.values())]], fmt="none", ecolor=INK, capsize=4, lw=1.2)
for i, v in enumerate(mid): a.annotate(f"{v:.0f}", (i, 28), ha="center", va="center", color="white", fontweight="bold")
a.set_title("C01  Store for a steady 2 t of hydrogen per hour", pad=12); a.set_ylabel("t of hydrogen, 20 made-up wind years"); a.set_xlabel("wind farm in MW, electrolyzer 300 MW"); a.tick_params(length=0)
a, s = ax[0, 1], R["C02"]["steady"]
names = [f"{float(k)*100:.0f} %" for k in s]; power = [v["power"] for v in s.values()]; wear = [v["total"] - v["power"] for v in s.values()]
a.bar(names, power, color=TEAL, width=.58, edgecolor="white", lw=2, label="electricity"); a.bar(names, wear, bottom=power, color=AMBER, width=.58, edgecolor="white", lw=2, label="stack wear")
for i, v in enumerate(s.values()): a.annotate(f"{v['total']:.2f}", (i, v["total"]), (0, 4), textcoords="offset points", ha="center", fontweight="bold")
a.set_title("C02  Full load or part load, power at 60 EUR/MWh", pad=12); a.set_ylabel("EUR per kg, electricity and stack only"); a.set_xlabel("load of a 280 MW plant"); a.tick_params(length=0); a.set_ylim(0, 6.6); a.legend(frameon=False, ncol=2, loc="upper right")
b = R["C03"]["breakeven_co2"]
bars(ax[1, 0], [f"{k} EUR/kg" for k in b], list(b.values()), TEAL, lambda v: f"{v:.0f}", "C03  CO₂ price at which hydrogen equals natural gas", "EUR per t of CO₂", "price of hydrogen, gas at 35 EUR/MWh")
a, f = ax[1, 1], R["C04"]["flows"]
low = np.zeros(4)
for k, c, n in (("pipe", TEAL, "pipe"), ("machines", GREY, "compressor stations"), ("power", AMBER, "electricity")):
    v = np.array([x[k] for x in f.values()]); a.bar(list(f), v, bottom=low, color=c, width=.58, edgecolor="white", lw=2, label=n); low += v
for i, v in enumerate(low): a.annotate(f"{v:.2f}", (i, v), (0, 4), textcoords="offset points", ha="center", fontweight="bold")
a.set_title("C04  Moving hydrogen over 1,900 km", pad=12); a.set_ylabel("EUR per kg"); a.set_xlabel("million t of hydrogen per year"); a.tick_params(length=0); a.set_ylim(0, .32); a.legend(frameon=False, loc="upper right")
g = R["C05"]["grid"]
bars(ax[2, 0], ["surplus only", "+1,000 h", "+3,000 h", "+5,000 h"], [g[f"80|{x}"] for x in (0, 1000, 3000, 5000)], [AMBER, TEAL, TEAL, TEAL], lambda v: f"{v:.1f}", "C05  Surplus power plus grid power at 80 EUR/MWh", "EUR per kg of hydrogen", "extra hours per year with power from the grid")
a = ax[2, 1]; a.axis("off")
n = {k: sum(r["result"] == k for r in CHECKS) for k in ("PASS", "FAIL", "SKIP")}
a.text(0, .93, "How to read this", fontweight="bold", fontsize=11.5, va="top")
a.text(0, .82, "Five small models by one student. Working paper, not peer reviewed.\n\nThe questions come from public hydrogen projects.\nNo affiliation with any company and no endorsement.\nNo company data beyond public facts.\n\n"
       f"Second calculation with {'GAMS, GNU Octave, MATLAB and CoolProp' if any(r['program'] == 'MATLAB' and r['result'] == 'PASS' for r in CHECKS) else 'GAMS, GNU Octave and CoolProp'}:\n{n['PASS']} comparisons passed, {n['FAIL']} failed.\n\nAssumed inputs are listed with each study.", va="top", linespacing=1.55, color="#334155")
fig.tight_layout(h_pad=3, w_pad=3)
fig.savefig(HERE.parent.parent/"docs"/"figures"/"company_batch1_gate.png", dpi=150)
