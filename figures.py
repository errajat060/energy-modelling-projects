"""Draws the figures of the paper and the README from results/results.json. Needs matplotlib."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter

from model import read_data
from reading_page import load
from run_all import HORIZONS, TANKS

FIG = Path(__file__).resolve().parent / "figures"
BLUE, ORANGE, GREEN, GREY = "#1f5fa8", "#d9730d", "#2e8b57", "#7a7a7a"
plt.rcParams.update({"font.size": 11, "legend.fontsize": 10, "lines.linewidth": 2, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": "#dde4ec", "axes.axisbelow": True})
r = load()
cost = lambda h, tank=120, value=0.0: r[tank, h, value]["cost_eur"] / 1000


def horizon():
    fig, ax = plt.subplots(figsize=(6.4, 4), layout="constrained")
    ax.plot(HORIZONS, [cost(h) for h in HORIZONS], "o-", color=BLUE, label="Leftover hydrogen has no value")
    ax.plot(HORIZONS, [cost(h, value=6.0) for h in HORIZONS], "s-", color=ORANGE, label="Leftover hydrogen is worth 6 EUR/kg")
    ax.axhline(cost(0), color=GREY, ls="--", label="Whole year known")
    ax.set(xlabel="Hours the plant can see", ylabel="Power bill, thousand EUR per year", ylim=(0, 255), xticks=[1, 6, 12, 18, 24, 36, 48])
    ax.legend(frameon=False, loc="lower right")
    fig.savefig(FIG / "fig1_horizon.png", dpi=200)


def tank():
    fig, ax = plt.subplots(figsize=(6.4, 4), layout="constrained")
    for h, c, m in ((1, BLUE, "o"), (6, ORANGE, "s"), (24, GREEN, "^")):
        ax.plot(TANKS, [cost(h, t) for t in TANKS], m + "-", color=c, label=f"{h} hour" + "s" * (h > 1))
    ax.plot(TANKS, [cost(0, t) for t in TANKS], "--", color=GREY, label="Whole year known")
    ax.set(xlabel="Size of the hydrogen tank, kg", ylabel="Power bill, thousand EUR per year", ylim=(0, 255), xticks=TANKS[1:], xlim=(0, 500))
    ax.legend(frameon=False, loc="lower right", ncols=2)
    fig.savefig(FIG / "fig2_tank.png", dpi=200)


def week():
    price = read_data()[0][3840:4008]
    days = [k / 24 for k in range(168)]
    short, long = r[120, 3, 0.0]["week"], r[120, 24, 0.0]["week"]
    fig, axes = plt.subplots(3, 1, figsize=(9, 5.8), sharex=True, layout="constrained")
    rows = [(axes[0], [(price, ORANGE, None)], "EUR per MWh", (min(price) - 15, max(price) + 15)),
            (axes[1], [(short["electrolyzer"], GREY, "sees 3 hours"), (long["electrolyzer"], BLUE, "sees 24 hours")], "Electrolyzer, kW", (0, 540)),
            (axes[2], [(short["tank"], GREY, "sees 3 hours"), (long["tank"], BLUE, "sees 24 hours")], "Tank, kg", (0, 130))]
    moving = []
    for ax, series, label, limits in rows:
        ax.set(ylabel=label, ylim=limits, xlim=(0, 7))
        for values, color, name in series:
            curve, = ax.plot([], [], color=color, label=name, drawstyle="steps-post" if "kW" in label else "default")
            moving.append((curve, values))
    axes[0].axhline(0, color="black", lw=0.8)
    axes[1].legend(frameon=False, ncols=2, loc="lower left", bbox_to_anchor=(0, 0.98), borderaxespad=0.1)
    axes[2].set_xlabel("Days from 10 June 2025")
    title = axes[0].set_title("Power price now: 000 EUR per MWh")
    fig.canvas.draw()
    fig.set_layout_engine("none")
    steps = [*range(2, 169, 2), *[168] * 14]

    def draw(k):
        for curve, values in moving:
            curve.set_data(days[:steps[k]], values[:steps[k]])
        title.set_text(f"Power price now: {price[steps[k] - 1]:.0f} EUR per MWh")
    FuncAnimation(fig, draw, frames=len(steps), init_func=lambda: None).save(FIG / "animation.gif", writer=PillowWriter(fps=12), dpi=90)


if __name__ == "__main__":
    FIG.mkdir(exist_ok=True)
    horizon()
    tank()
    week()
