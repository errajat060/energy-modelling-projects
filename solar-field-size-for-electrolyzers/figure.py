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


x, y = zip(*R["curve"], strict=True)
a.plot(x, y, color=TEAL, lw=2)
top = R["ratio"]["best"]
a.plot(top["ratio"], top["eur_kg"], "o", color=INK, ms=8, zorder=3)
a.annotate(f'{top["eur_kg"]:.2f} EUR/kg at {top["ratio"]:.2f}', (top["ratio"], top["eur_kg"]), xytext=(0, -22), textcoords="offset points", ha="center", fontweight="bold")
a.set(title="Solar power only", xlabel="MW of panels per MW of electrolyzers", ylabel="EUR per kg of hydrogen", ylim=(0, 13), xlim=(1, 5))
a.grid(axis="y", color="#E2E8F0", lw=0.8)
a.set_axisbelow(True)
r = R["ratio"]
bars(b, ["1", "1.7", "2.25", "4", "1.7 and\ngrid", "grid\nonly"], [r[k]["eur_kg"] for k in ("1", "plan", "best", "4")] + [R["with_grid"]["eur_kg"], R["only_grid"]], [TEAL] * 4 + [AMBER, GREY], lambda v: f"{v:.2f}", "With power from the grid, the plant stands still less", "EUR per kg of hydrogen", "MW of panels per MW of electrolyzers")

fig.tight_layout(w_pad=4)
fig.savefig(HERE / "figures" / "result.png", dpi=150)
