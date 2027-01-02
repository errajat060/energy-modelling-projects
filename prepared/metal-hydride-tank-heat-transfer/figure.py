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


colours = {"plain bed, water": AMBER, "with graphite, water": TEAL}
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

fig.tight_layout(w_pad=4)
fig.savefig(HERE / "figures" / "result.png", dpi=150)
