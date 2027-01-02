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


for key, colour in (("old", GREY), ("new", AMBER), ("liquid", TEAL)):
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
bars(b, ["350 kg,\nsmall plant", "350 kg,\nlarge plant", "1,000 kg,\nsmall plant", "1,000 kg,\nlarge plant"], [k["10000"]["old"], k["50000"]["old"], k["10000"]["new"], k["50000"]["new"]], [GREY, GREY, AMBER, AMBER], lambda v: f"{v:,.0f}",
     "Distance from which liquid hydrogen is cheaper", "km", "kg per truck; plant for 10,000 or 50,000 kg per day")

fig.tight_layout(w_pad=4)
fig.savefig(HERE / "figures" / "result.png", dpi=150)
