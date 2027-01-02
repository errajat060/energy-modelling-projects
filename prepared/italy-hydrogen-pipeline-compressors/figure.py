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


q = list(R["flows"])
bottom = [0.0] * len(q)
for key, name, colour in (("pipe", "pipe", GREY), ("machines", "compressor stations", AMBER), ("power", "power for the compressors", TEAL)):
    v = [R["flows"][k][key] for k in q]
    a.bar(q, v, bottom=bottom, color=colour, width=0.58, label=name, edgecolor="white", lw=1)
    bottom = [x + y for x, y in zip(bottom, v, strict=True)]
for k, total in zip(q, bottom, strict=True):
    a.text(k, total + 0.004, f"{total:.2f}", ha="center", fontweight="bold")
a.set(title="Cost over 1,900 km", xlabel="million t of hydrogen per year", ylabel="EUR per kg")
a.tick_params(length=0)
a.set_ylim(0, 0.34)
a.legend(frameon=False, loc="upper left")
bars(b, q, [R["flows"][k]["km"] for k in q], [TEAL] * 4, lambda v: f"{v:,.0f}", "Best distance between two stations", "km", "million t of hydrogen per year")
b.margins(y=0.14)

fig.tight_layout(w_pad=4)
fig.savefig(HERE / "figures" / "result.png", dpi=150)
