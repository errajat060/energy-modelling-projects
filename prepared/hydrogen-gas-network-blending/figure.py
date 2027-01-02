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


months = list("JFMAMJJASOND")
kg = [x / sum(R["month_kg"]) * 100 for x in R["month_kg"]]
a.plot(range(12), kg, color=TEAL, lw=2, marker="o", ms=5, label="hydrogen from the sun")
a.plot(range(12), [x * 100 for x in R["month_gas"]], color=AMBER, lw=2, marker="o", ms=5, label="gas used by homes")
a.set(title="Hydrogen and need do not meet", ylabel="% of the year", xlabel="month of 2025", ylim=(0, 24))
a.set_xticks(range(12), months)
a.grid(axis="y", color="#E2E8F0", lw=0.8)
a.set_axisbelow(True)
a.legend(frameon=False, loc="upper center")
h = R["homes"]
bars(b, ["by the mean\nof the year", "20 %", "10 %", "5 %", "20 %,\nno tank"], [R["homes_by_the_mean"], h["0.2"], h["0.1"], h["0.05"], R["tank"]["0"]], [GREY, TEAL, TEAL, TEAL, AMBER], lambda v: f"{v:,.0f}", "Homes that must be connected", "homes", "highest share of hydrogen by volume")
b.yaxis.set_major_formatter("{x:,.0f}")

fig.tight_layout(w_pad=4)
fig.savefig(HERE / "figures" / "result.png", dpi=150)
