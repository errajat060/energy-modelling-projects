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


c = R["cost"]
bars(a, ["normal\nelectrolyzer", "hot, steam\nfrom gas", "hot, with heat\nof the reactor"], list(c.values()), [GREY, AMBER, TEAL], lambda v: f"{v:.0f}", "Energy cost at the mean power price of 2025", "EUR per t of methanol")
p = R["by_power"]
x = [float(k) for k in p]
b.plot(x, [v["normal"] for v in p.values()], color=GREY, lw=2.2, label="normal electrolyzer")
b.plot(x, [v["best"] for v in p.values()], color=TEAL, lw=2.2, label="best mix with a hot one")
e = R["steam_limit"]
b.axvline(e, ymax=0.72, color=INK, ls="--", lw=1.2)
b.text(e + 2, 60, f"steam from gas pays off\nabove {e:.0f} EUR/MWh", fontsize=10)
b.set(title="The dearer the power, the more it helps", xlabel="EUR per MWh of power", ylabel="EUR per t of methanol", xlim=(0, 120), ylim=(0, 1350))
b.yaxis.set_major_formatter("{x:,.0f}")
b.grid(axis="y", color="#E2E8F0", lw=0.8)
b.set_axisbelow(True)
b.legend(frameon=False, loc="upper left")

fig.tight_layout(w_pad=4)
fig.savefig(HERE / "figures" / "result.png", dpi=150)
