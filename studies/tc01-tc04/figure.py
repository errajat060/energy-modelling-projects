"""Draws docs/figures/thermochemical_h2_gate.png from data/results.json."""
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).parent
R = json.loads((HERE/"data"/"results.json").read_text())
TEAL, AMBER, GREY, INK = "#0F766E", "#B45309", "#64748B", "#0F172A"
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 10.5, "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#CBD5E1",
                     "text.color": INK, "axes.labelcolor": "#334155", "xtick.color": "#334155", "ytick.color": "#334155", "axes.titleweight": "bold", "axes.titlesize": 11.5, "axes.titlelocation": "left"})
fig, ax = plt.subplots(2, 2, figsize=(11, 8.4))


def bars(a, names, values, colours, text, title, label):
    b = a.bar(names, values, color=colours, width=.58)
    a.bar_label(b, [text(v) for v in values], padding=3, fontweight="bold")
    a.set_title(title, pad=12); a.set_ylabel(label); a.tick_params(length=0); a.margins(y=.14)


a, mix = ax[0, 0], R["TC-01"]["mix"]
for y, c, name, at, pos in (("0.8", TEAL, "80 % hydrogen in the feed", (10, 103), (-20, 0)), ("0.5", AMBER, "50 % hydrogen in the feed", (20, 90.1), (14, -22))):
    v = [mix[f"{y}|{p}"]["recovery"]*100 for p in (10, 20, 30)]
    a.plot((10, 20, 30), v, "o-", color=c, lw=2, ms=8)
    for p, q in zip((10, 20, 30), v): a.annotate(f"{q:.0f} %", (p, q), (0, 9), textcoords="offset points", ha="center", fontweight="bold")
    a.annotate(name, at, pos, textcoords="offset points", ha="left", color=c, fontweight="bold")
a.set(xticks=(10, 20, 30), ylim=(70, 107), yticks=range(70, 101, 5), xlim=(8, 32), xlabel="feed pressure in bar", ylabel="hydrogen recovered in %"); a.set_title("TC-01  Purification, product 99.97 % pure", pad=12)
a, c = ax[0, 1], R["TC-02"]["hot100"]
bars(a, [f"{p} bar" for p in c], [v["cycle"]/60 for v in c.values()], TEAL, lambda v: f"{v:.0f}", "TC-02  Compression from 5 bar with 100 °C heat", "minutes per cycle")
a, t = ax[1, 0], R["TC-03"]["tank"]
v = [t["plain|10"]["charge"]/60, t["plain|10"]["release"]/60, t["graphite|10"]["release"]/60, t["air|10"]["release"]/60]
names = ["charge, water", "release, water", "release, water, graphite", "release, air"]
a.scatter(v, names, color=[TEAL, AMBER, AMBER, AMBER], s=110, zorder=3); a.set_ylim(3.5, -.6); a.set_xscale("log"); a.set_xlim(3, 2500); a.grid(axis="x", color="#E2E8F0")
a.set_xticks((5, 15, 60, 300, 1440), ("5 min", "15 min", "1 h", "5 h", "24 h")); a.minorticks_off(); a.tick_params(length=0)
a.set_title("TC-03  Tank at 20 °C, layer of 10 mm", pad=12); a.set_xlabel("time, logarithmic scale")
for i, q in enumerate(v): a.annotate(f"{q:.0f} min" if q < 100 else f"{q/60:.1f} h", (q, i), (0, 11), textcoords="offset points", ha="center", fontweight="bold")
a = ax[1, 1]
bars(a, ["calculated\n35 °C outside", "calculated\n45 °C outside", "measured\nPark 2002", "measured\nJana 2024"], [R["TC-04"]["15|35"]["TiFe"]["cop"], R["TC-04"]["15|45"]["TiFe"]["cop"], 1.8, .95], [TEAL, TEAL, GREY, GREY], lambda v: f"{v:.2g}", "TC-04  Cooling with a hydrogen compressor", "cooling per electricity (COP)")
fig.text(.01, .012, "Small models, working paper, not peer reviewed. Not COMSOL results and not own lab data. The measured systems had other alloys and conditions.", color="#475569", fontsize=9.5)
fig.tight_layout(rect=(0, .035, 1, 1), h_pad=3, w_pad=3)
out = HERE.parent.parent/"docs"/"figures"/"thermochemical_h2_gate.png"
fig.savefig(out, dpi=150)
