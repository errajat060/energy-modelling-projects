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


x, none, bat = zip(*R["curve"], strict=True)
a.plot(x, [v * 100 for v in none], color=GREY, lw=2.2, label="no battery")
a.plot(x, [v * 100 for v in bat], color=TEAL, lw=2.2, label="battery with 1,600 MWh")
a.set(title="Power that does not fit through the cable", xlabel="size of the plants (1 = 1,000 MW of wind, 1,500 MW of solar)", ylabel="% of the power", xlim=(0.5, 2.5), ylim=(0, 30))
a.grid(axis="y", color="#E2E8F0", lw=0.8)
a.set_axisbelow(True)
a.legend(frameon=False, loc="upper left")
d = R["four_days"]
h = range(len(d))
b.fill_between(h, [min(v, 1000) for v in d], color=TEAL, alpha=0.85, lw=0, label="through the cable")
b.fill_between(h, 1000, d, where=[v > 1000 for v in d], interpolate=True, color=AMBER, lw=0, label="too much for the cable")
b.axhline(1000, color=INK, lw=1.2, ls="--")
b.set(title="Four days in June, size 2", xlabel="hour", ylabel="MW from wind and sun", xlim=(0, 95), ylim=(0, max(d) * 1.3), xticks=range(0, 97, 24))
b.yaxis.set_major_formatter("{x:,.0f}")
b.legend(frameon=False, loc="upper left", ncols=2, fontsize=10)

fig.tight_layout(w_pad=4)
fig.savefig(HERE / "figures" / "result.png", dpi=150)
