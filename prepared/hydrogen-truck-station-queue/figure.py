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


d = R["dispensers"]
bars(a, ["3", "4", "5", "two stations\nwith 2 each"], [d[c]["minutes"] for c in ("3", "4", "5")] + [R["two_stations"]["minutes"]], [TEAL] * 3 + [GREY], lambda v: f"{v:.1f}", "Waiting time in the rush hour, 6 trucks per hour", "minutes in the queue, mean", "dispensers")
b.plot(range(25), R["level"], color=TEAL, lw=2)
b.fill_between(range(25), R["level"], color=TEAL, alpha=0.12)
b.axhline(R["store_kg"], color=GREY, ls="--", lw=1.2)
b.text(24, R["store_kg"] + 12, f'{R["store_kg"]:.0f} kg', ha="right", color=SOFT, fontweight="bold")
b.set(title="Hydrogen in the store over one day", xlabel="hour of the day", ylabel="kg", xlim=(0, 24), ylim=(0, 740), xticks=range(0, 25, 4))
b.grid(axis="y", color="#E2E8F0", lw=0.8)
b.set_axisbelow(True)

fig.tight_layout(w_pad=4)
fig.savefig(HERE / "figures" / "result.png", dpi=150)
