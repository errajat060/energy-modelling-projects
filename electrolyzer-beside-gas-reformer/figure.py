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


r = R["ramp"]
bars(a, ["at once", *[f"{float(k):.0%}" for k in list(r)[1:]]], [v["saved_eur"] / 1e6 for v in r.values()], [GREY] + [TEAL] * 4, lambda v: f"{v:.2f}", "What a 54 MW electrolyzer saves in 2025", "million EUR per year", "change of the reformer per hour")
d = R["four_days"]
b.step(range(96), d["1.0"], where="post", color=GREY, lw=1.6, label="reformer changes at once")
b.step(range(96), d["0.02"], where="post", color=TEAL, lw=2.2, label="2 % per hour")
b.set(title="Four days in May", xlabel="hour", ylabel="t of hydrogen per hour, electrolyzer", xlim=(0, 96), ylim=(0, 1.35), xticks=range(0, 97, 24))
b.grid(axis="y", color="#E2E8F0", lw=0.8)
b.set_axisbelow(True)
b.legend(frameon=False, loc="upper left", ncols=2, fontsize=10)

fig.tight_layout(w_pad=4)
fig.savefig(HERE / "figures" / "result.png", dpi=150)
