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


g, k = R["large"], list(R["large"])
at = range(len(k))
for shift, rows, colour, name in ((-0.2, R["large"], TEAL, "ships with 30,000 t"), (0.2, R["small"], AMBER, "ships with 15,000 t")):
    v = [rows[x]["tank_t"] / 1000 for x in k]
    a.bar_label(a.bar([i + shift for i in at], v, width=0.37, color=colour, label=name), [f"{x:.1f}" for x in v], padding=3, fontsize=10, fontweight="bold")
a.set(title="Smallest tank", xlabel="days that a ship can be late", ylabel="thousand t of ammonia", ylim=(0, 66))
a.set_xticks(list(at), k)
a.tick_params(length=0)
a.legend(frameon=False, loc="upper left")
b.plot(R["days"], [v / 1000 for v in R["on_time"]], color=GREY, lw=1.6, label="all ships on time")
b.plot(R["days"], [v / 1000 for v in R["one_late"]], color=TEAL, lw=2.2, label="fourth ship 10 days late")
b.set(title="The reserve is just enough", xlabel="day", ylabel="thousand t in the tank", xlim=(0, 100), ylim=(0, 62))
b.grid(axis="y", color="#E2E8F0", lw=0.8)
b.set_axisbelow(True)
b.legend(frameon=False, loc="upper left", ncols=2, fontsize=10)

fig.tight_layout(w_pad=4)
fig.savefig(HERE / "figures" / "result.png", dpi=150)
