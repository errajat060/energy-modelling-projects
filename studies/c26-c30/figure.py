"""Draws docs/figures/company_batch6_lusatia.png from data/results.json. Every bar is a calculated number."""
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


v = R["C26"]["times"]
bars(ax[0, 0], ["need", *(f"{float(k):g} times" for k in v)], [100, *(x["mw"] for x in v.values())], [GREY, TEAL, TEAL, TEAL], lambda y: f"{y:.0f}", "C26  Backup for a steady need", "MW of backup", "energy from wind and sun over the need")
v = R["C27"]["stores"]
bars(ax[0, 1], ["none", "300", "600", "1,200"], [x["share_power"] * 100 for x in v.values()], [GREY, TEAL, TEAL, TEAL], lambda y: f"{y:.0f} %", "C27  Heat from cheap power", "share of the heat", "store in MWh")
v = R["C28"]["break_even"]
bars(ax[1, 0], [f"{float(k):g}" for k in v], list(v.values()), [AMBER, TEAL, TEAL, TEAL], lambda y: f"{y:.1f}", "C28  When an own plant pays off", "years without a pipeline", "hydrogen by road in EUR/kg")
ax[1, 0].axhline(8, color=GREY, lw=1.2, ls="--")
ax[1, 0].text(3.4, 8.15, "pipeline in 2034", ha="right", color="#334155")
v = R["C29"]["sizes"]["2.0"]
bars(ax[1, 1], ["nothing", "battery", "battery and\nelectrolyzers"], [v[k] * 100 for k in ("no_battery", "battery", "both")], [GREY, TEAL, TEAL], lambda y: f"{y:.0f} %", "C29  Power that finds no way out", "share of the power", "behind the grid connection, twice the plants")
v = R["C30"]["pay"]
bars(ax[2, 0], [f"{float(k) * 100:.0f} %" for k in v], list(v.values()), TEAL, lambda y: f"{y:.0f}", "C30  Saving for 1,000 million EUR of work", "million EUR per year", "return above inflation")
a = ax[2, 1]
a.axis("off")
n = {k: sum(r["result"] == k for r in CHECKS) for k in ("PASS", "FAIL", "SKIP")}
passed = [p for p in ("GAMS", "GNU Octave", "MATLAB") if any(r["program"].startswith(p) and r["result"] == "PASS" for r in CHECKS)]
a.text(0, .93, "How to read this", fontweight="bold", fontsize=11.5, va="top")
a.text(0, .82, "Five small models by one student.\nWorking paper, not peer reviewed.\n\nThe questions come from public projects in Lusatia.\nNo affiliation with any company and no endorsement.\nNo company data beyond public facts.\n\n"
       f"Second calculation with {' and '.join(passed)}:\n{n['PASS']} comparisons passed, {n['FAIL']} failed.\n\nAssumed inputs are listed with each study.\nWeather: ERA5, Open-Meteo.com. Power prices: SMARD.de.", va="top", linespacing=1.55, color="#334155")
fig.tight_layout(h_pad=3, w_pad=3)
fig.savefig(HERE.parent.parent / "docs" / "figures" / "company_batch6_lusatia.png", dpi=150)
