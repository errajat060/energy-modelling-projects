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


c = R["contract"]
bars(a, list(c), [v["cover"] * 100 for v in c.values()], [TEAL] * 5, lambda v: f"{v:.0f} %", "Need of 100 MW covered in the same hour", "% of the need", "MW of wind power in the contract")
a.set_ylim(0, 100)
k = list(c)[1:]
x = range(len(k))
for shift, key, name, colour in ((-0.2, "market_eur_mwh", "market only", GREY), (0.2, "with_steam_eur_mwh", "market and steam", TEAL)):
    b.bar_label(b.bar([i + shift for i in x], [c[q][key] for q in k], width=0.38, color=colour, label=name), [f"{c[q][key]:.0f}" for q in k], padding=-18, fontweight="bold", color="white")
b.axhline(R["mean_price"], color=INK, ls="--", lw=1.2, label="mean price of 2025")
b.set(title="What the surplus is worth", ylabel="EUR per MWh of surplus", xlabel="MW of wind power in the contract", ylim=(0, 125))
b.set_xticks(list(x), k)
b.tick_params(length=0)
b.legend(frameon=False, loc="upper left", ncols=3, fontsize=9.5, columnspacing=1.2, handlelength=1.4)

fig.tight_layout(w_pad=4)
fig.savefig(HERE / "figures" / "result.png", dpi=150)
