"""Draws figures/result.png from results/results.json. Every bar and line is a calculated number. Run: python figure.py"""
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

HERE = Path(__file__).resolve().parent
R = json.loads((HERE / "results" / "results.json").read_text(encoding="utf-8"))
TEAL, AMBER, GREY, INK, SOFT = "#0F766E", "#B45309", "#64748B", "#0F172A", "#334155"
INSTALLED = {f.name for f in font_manager.fontManager.ttflist}
plt.rcParams.update({"font.family": [x for x in ("Inter", "Helvetica Neue") if x in INSTALLED] + ["DejaVu Sans"], "font.size": 11, "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#CBD5E1", "text.color": INK,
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


p = R["price"]
bars(a, ["natural\ngas", *[f"{float(k):g}" for k in p]], [R["gas"]["hours"]] + [v["hours"] for v in p.values()], [GREY] + [TEAL] * 4, lambda v: f"{v:,.0f}", "Hours in operation, half hydrogen by volume", "hours in 2025", "price of hydrogen in EUR per kg")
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

fig.tight_layout(w_pad=4)
fig.savefig(HERE / "figures" / "result.png", dpi=150)
