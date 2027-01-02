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


y = R["years"]
a.plot(y, [v / 1000 for v in R["plan"]], color=TEAL, lw=2.2, label="all bookings by 2040")
a.plot(y, [v / 1000 for v in R["late"]], color=AMBER, lw=2.2, label="five years later")
a.axhline(0, color=INK, lw=1)
a.annotate(f'{R["left_late"] / 1000:.1f}', (2055, R["left_late"] / 1000), xytext=(-4, 10), textcoords="offset points", ha="right", fontweight="bold")
a.set(title="Account of the network", ylabel="billion EUR", xlim=(2025, 2055), ylim=(-15, 2))
a.grid(axis="y", color="#E2E8F0", lw=0.8)
a.set_axisbelow(True)
a.legend(frameon=False, loc="lower left")
k = R["eur_kg"]
bars(b, [f"{int(h):,}" for h in k], list(k.values()), [TEAL] * 5, lambda v: f"{v:.2f}", "Fee for one entry and one exit", "EUR per kg of hydrogen", "full hours per year")

fig.tight_layout(w_pad=4)
fig.savefig(HERE / "figures" / "result.png", dpi=150)
