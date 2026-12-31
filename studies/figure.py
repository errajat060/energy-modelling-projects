"""Draws results.png from results.json. Run: python studies/figure.py"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).parent
R = json.loads((HERE / "results.json").read_text(encoding="utf-8"))
A, B, INK, MUTE = "#0F766E", "#B45309", "#0F172A", "#475569"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "text.color": INK, "axes.labelcolor": MUTE, "xtick.color": MUTE, "ytick.color": MUTE, "axes.edgecolor": "#CBD5E1", "axes.spines.top": False, "axes.spines.right": False})
col = lambda name, b, part=None: [v[R[name]["columns"].index(b)] if part is None else v[R[name]["columns"].index(b)][part] for v in R[name]["values"]]
fig, axes = plt.subplots(2, 3, figsize=(11, 6.2), dpi=180)
axes = axes.ravel()


def panel(ax, name, title, x, y, lines, top=None):
    for values, color, label, up, *at in lines:
        ax.plot(R[name]["rows"], values, color=color, lw=2, marker="o", ms=4, clip_on=False)
        i = at[0] if at else len(values) // 2
        ax.annotate(label, (R[name]["rows"][i], values[i]), xytext=(at[1] if len(at) > 1 else 4, up), textcoords="offset points", ha="right" if len(at) > 1 else "left", color=INK, fontsize=8.5)
    ax.set_title(title, loc="left", fontsize=10, fontweight="bold")
    ax.set_xlabel(x)
    ax.set_ylabel(y)
    ax.set_ylim(min(0, min(min(v[0]) for v in lines)), top)
    ax.grid(axis="y", color="#E2E8F0")
    ax.set_axisbelow(True)


panel(axes[0], "cavern", "Salt cavern", "working gas, t (need: 1 t per hour)", "electricity, EUR/kg", [(col("cavern", 2), A, "electrolyzer 2 x the need", 14)], 5.5)
panel(axes[1], "soec", "Solid oxide or PEM", "hours per year, the cheapest first", "energy, EUR/kg", [(col("soec", .25, 0), B, "solid oxide", -18, 5), (col("soec", .25, 1), A, "PEM", 5, 5, -6)], 5)
panel(axes[2], "carrier", "Liquid carrier", "distance, km", "energy, kWh/kg", [(col("carrier", 0, 0), B, "carrier, no waste heat", 6, 5, -8), (col("carrier", 0, 1), A, "compressed gas", 6, 5, -8), (col("carrier", 100, 0), "#0284C7", "carrier, all waste heat", -20, 4)], 19)
panel(axes[3], "methanol", "Methanol", "hydrogen buffer, hours", "electricity, EUR/t", [(col("methanol", 100), B, "reactor at full load", 10), (col("methanol", 25), A, "reactor down to 25 %", -16)], 1000)
panel(axes[4], "wind", "Wind power without a cable", "cable, % of the wind farm", "hydrogen, thousand t per year", [(col("wind", 10, 3), A, "electrolyzer 10 %", -16, 0), (col("wind", 30, 3), B, "electrolyzer 30 %", 8, 2)], 30)
axes[5].axis("off")
axes[5].text(0, .95, "First estimates with few inputs.\nInputs and limits: studies/README.md\n\nPower prices of 2025, DE-LU day-ahead:\nBundesnetzagentur | SMARD.de, CC BY 4.0\n\nCalculation: Rajat Kumar", va="top", fontsize=9, color=MUTE, linespacing=1.5)
fig.tight_layout(h_pad=2, w_pad=2)
fig.savefig(HERE / "results.png")
from PIL import Image  # noqa: E402
picture = Image.open(HERE / "results.png").convert("RGB")
picture.resize((1400, round(1400 * picture.height / picture.width))).save(HERE.parent / "docs" / "figures" / "studies.webp", quality=88)
