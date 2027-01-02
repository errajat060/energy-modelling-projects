"""Draws docs/figures/company_batch5_gate.png from data/results.json. Every bar is a calculated number."""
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


v = R["C21"]["ramps"]
bars(ax[0, 0], ["at once", "5 %", "2 %", "1 %"], [x["saved"] / 1e6 for x in v.values()], [GREY, TEAL, TEAL, TEAL], lambda y: f"{y:.1f}", "C21  A slow reformer wastes cheap power", "million EUR saved per year", "change of the reformer per hour")
v = R["C22"]["hours"]
bars(ax[0, 1], [f"{float(k):g}" for k in v], list(v.values()), TEAL, lambda y: f"{y:,.0f}", "C22  A plant that burns only hydrogen", "hours in 2025", "price of hydrogen in EUR/kg")
c = R["C23"]
bars(ax[1, 0], ["in the\nammonia", "best\ncase", "assumed\nlosses", "high\nlosses"], [c["inside"], *(c["left"][k] for k in ("ideal", "usual", "poor"))], [GREY, TEAL, TEAL, AMBER], lambda y: f"{y:.1f}", "C23  Hydrogen from 28 t of ammonia", "t of hydrogen per day", "left after burning some for heat")
v = R["C24"]["mix"]
bars(ax[1, 1], ["none", "12 h", "1 day", "1 week"], [x * 100 for x in v.values()], [GREY, TEAL, TEAL, TEAL], lambda y: f"{y:.0f} %", "C24  A steady need on wind and sun", "share of the need covered", "store, in time of the mean need")
v = R["C25"]["km"]
bars(ax[2, 0], [f"{k} km" for k in v], [x["mw_1000km"] for x in v.values()], TEAL, lambda y: f"{y:.0f}", "C25  Compressors for a long pipe", "MW per 1,000 km", "distance between the stations")
a = ax[2, 1]
a.axis("off")
n = {k: sum(r["result"] == k for r in CHECKS) for k in ("PASS", "FAIL", "SKIP")}
passed = [p for p in ("GAMS", "GNU Octave", "MATLAB") if any(r["program"].startswith(p) and r["result"] == "PASS" for r in CHECKS)]
a.text(0, .93, "How to read this", fontweight="bold", fontsize=11.5, va="top")
a.text(0, .82, "Five small models by one student.\nWorking paper, not peer reviewed.\n\nThe questions come from public projects.\nNo affiliation with any company and no endorsement.\nNo company data beyond public facts.\n\n"
       f"Second calculation with {', '.join([*passed, 'Python'])}:\n{n['PASS']} comparisons passed, {n['FAIL']} failed.\n\nAssumed inputs are listed with each study.\nWeather: ERA5, Open-Meteo.com. Power prices: SMARD.de.", va="top", linespacing=1.55, color="#334155")
fig.tight_layout(h_pad=3, w_pad=3)
fig.savefig(HERE.parent.parent / "docs" / "figures" / "company_batch5_gate.png", dpi=150)
