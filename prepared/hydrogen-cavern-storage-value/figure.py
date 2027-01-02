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


d, names = list(R["known"]), ["1 day", "3 days", "7 days", "30 days", "230 GWh"]
lines(a, names, [("all prices known", [R["known"][k]["saved"] / 1e6 for k in d], TEAL), ("only the prices of the day", [R["day_ahead"][k]["saved"] / 1e6 for k in d], AMBER)], "Saving of power costs", "size of the store", "million EUR per year")
a.axhline(R["plant_eur"] / 1e6, color=GREY, ls="--", lw=1.5)
a.text(4.1, R["plant_eur"] / 1e6 - 1.5, "cost of 250 MW more electrolyzers", ha="right", va="top", color=SOFT, fontsize=10)
a.legend(frameon=False, loc="lower right")
bars(b, [*names, "cost of\na cavern"], [*(R["known"][k]["left_per_kg"] for k in d), R["salt_eur_kg"]], [TEAL] * 5 + [GREY], lambda v: f"{v:.1f}", "What is left for each kg of storage", "EUR per kg of storage and year", "size of the store, all prices known")
b.tick_params(axis="x", labelsize=10)

fig.tight_layout(w_pad=4)
fig.savefig(HERE / "figures" / "result.png", dpi=150)
