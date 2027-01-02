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


x, p, s = zip(*R["curve"], strict=True)
x = [v * 100 for v in x]
a.stackplot(x, p, s, colors=[TEAL, AMBER], labels=["power at 60 EUR/MWh", "wear of the stack"], alpha=0.9, edgecolor="white", lw=1.5)
a.set(title="Slow is cheap in power, but dear in wear", xlabel="load in %", ylabel="EUR per kg of hydrogen", xlim=(20, 100), ylim=(0, 7.5))
a.legend(frameon=False, loc="upper right")
b_ = R["best_load"]
bars(b, [f"{float(k):g}" for k in b_], [v * 100 for v in b_.values()], [TEAL] * 3, lambda v: f"{v:.0f} %", "Best steady load", "% of full load", "price of a new stack in EUR per kW")

fig.tight_layout(w_pad=4)
fig.savefig(HERE / "figures" / "result.png", dpi=150)
