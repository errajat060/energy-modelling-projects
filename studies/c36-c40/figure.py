"""Draws docs/figures/company_batch8_dispatch.png from data/results.json. Every bar is a calculated number."""
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).parent
R = json.loads((HERE / "data" / "results.json").read_text())
CHECKS = json.loads((HERE / "data" / "checks.json").read_text())
TEAL, AMBER, GREY, INK = "#0F766E", "#B45309", "#64748B", "#0F172A"
plt.rcParams.update({"font.family": ["Inter", "Helvetica Neue", "DejaVu Sans"], "font.size": 10.5, "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#CBD5E1",
                     "text.color": INK, "axes.labelcolor": "#334155", "xtick.color": "#334155", "ytick.color": "#334155", "axes.titleweight": "bold", "axes.titlesize": 11.5, "axes.titlelocation": "left"})
fig, ax = plt.subplots(3, 2, figsize=(11, 12))


def bars(a, names, values, colours, text, title, label, x=""):
    b = a.bar(names, values, color=colours, width=.58)
    a.bar_label(b, [text(v) for v in values], padding=3, fontweight="bold")
    a.set_title(title, pad=12)
    a.set_ylabel(label)
    a.set_xlabel(x)
    a.tick_params(length=0)
    a.margins(y=.14)


v = R["C36"]["blocks"]
bars(ax[0, 0], list(v), [x["stopped"] for x in v.values()], [GREY, TEAL, TEAL, TEAL], lambda y: f"{y:,.0f}", "C36  One large block or many small ones", "hours per year without hydrogen", "blocks")
v = R["C37"]["5.0"]
bars(ax[0, 1], ["free choice", "always less", "always more"], [v["best"], v["less"], v["more"]], [TEAL, GREY, GREY], lambda y: f"{y:.1f}", "C37  What a reserve for the grid costs", "EUR per MW and hour", "promise to use less or more power")
v = R["C38"]
bars(ax[1, 0], ["every month", "every hour"], [v["month"], v["hour"]], [GREY, TEAL], lambda y: f"{y:.0f}", "C38  Wind for 11,000 t of green hydrogen", "MW of offshore wind", "matching rule")
v = R["C39"]
ax[1, 1].spines[["top", "right"]].set_visible(False)
for k, name, c in (("liquid", "liquid", TEAL), ("new", "new trailers, 1,000 kg", AMBER), ("old", "old trailers, 350 kg", GREY)):
    ax[1, 1].plot(v["way"], v["eur"][k], color=c, lw=2, label=name)
ax[1, 1].set(xlim=(0, 1000), ylim=(0, 15), xlabel="km to the customer", ylabel="EUR per kg of hydrogen")
ax[1, 1].set_title("C39  Liquid or compressed on the road", loc="left", fontweight="bold", fontsize=11.5, pad=12)
ax[1, 1].legend(frameon=False, loc="upper left")
v = R["C40"]
bars(ax[2, 0], ["oxygen\nsaves", "cheaper hours\nsave", "10 MW more\ncost"], [v["oxygen_eur"], v["cheaper"], v["extra"]], [AMBER, TEAL, GREY], lambda y: f"{y:.2f}", "C40  Oxygen or a larger plant", "EUR per kg of hydrogen")
a = ax[2, 1]
a.axis("off")
n = {k: sum(r["result"] == k for r in CHECKS) for k in ("PASS", "FAIL", "SKIP")}
passed = [p for p in ("GAMS", "GNU Octave", "MATLAB", "CoolProp") if any(r["program"].startswith(p) and r["result"] == "PASS" for r in CHECKS)]
a.text(0, .93, "How to read this", fontweight="bold", fontsize=11.5, va="top")
a.text(0, .82, "Five small models by one student.\nWorking paper, not peer reviewed.\n\nThe questions come from public projects.\nNo affiliation with any company and no endorsement.\nNo company data beyond public facts.\n\n"
       f"Second calculation with {', '.join(passed)}:\n{n['PASS']} comparisons passed, {n['FAIL']} failed.\n\nAssumed inputs are listed with each study.\nWeather: ERA5, Open-Meteo.com. Power prices: SMARD.de.", va="top", linespacing=1.55, color="#334155")
fig.tight_layout(h_pad=3, w_pad=3)
fig.savefig(HERE.parent.parent / "docs" / "figures" / "company_batch8_dispatch.png", dpi=150)
