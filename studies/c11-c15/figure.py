"""Draws docs/figures/company_batch3_gate.png from data/results.json. Every bar is a calculated number."""
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).parent
R = json.loads((HERE / "data" / "results.json").read_text())
CHECKS = json.loads((HERE / "data" / "checks.json").read_text())
TEAL, AMBER, GREY, INK = "#0F766E", "#B45309", "#64748B", "#0F172A"
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 10.5, "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#CBD5E1",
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


c = R["C11"]
bars(ax[0, 0], ["no fees", "20\nEUR/MWh", "40\nEUR/MWh", "without\nplant costs"], [*c["h2_needed"].values(), c["same_running"]], [TEAL, TEAL, TEAL, GREY], lambda y: f"{y:.1f}", "C11  Hydrogen must earn as much as heat", "EUR per kg of hydrogen", "fees on the power")
v = R["C12"]["peak"]
bars(ax[0, 1], ["none" if k == "0" else f"{k} kg" for k in v], list(v.values()), TEAL, lambda y: f"{y:.1f}", "C12  A buffer makes the plant smaller", "smallest plant in MW", "buffer for 230 forklifts and tugger trains")
c = R["C13"]
bars(ax[1, 0], ["none", *(f"{h} h" for h in ("4", "12", "24", "48"))], [c["direct"] * 100, *(c["size"][h]["match"] * 100 for h in ("4", "12", "24", "48"))], [GREY, TEAL, TEAL, TEAL, TEAL], lambda y: f"{y:.0f} %", "C13  Wind power in the hour of the demand", "share of a steady demand in %", "battery, in hours of the demand")
v = R["C14"]["growth"]
bars(ax[1, 1], [f"{float(k):g}x" for k in v], [x["hours"] for x in v.values()], TEAL, lambda y: f"{y:,.0f}", "C14  Electrolyzers in front of a full line", "full hours per year, 500 MW", "wind and solar power, 2023 = 1")
r, c = R["C15"]["ratio"], R["C15"]
bars(ax[2, 0], ["1.0", f"{c['plan_ratio']:.1f}", f"{c['best']:.3g}", "4.0", "1.7 and\ngrid power"], [*(x["eur_kg"] for x in r.values()), c["bought"]["eur_kg"]], [TEAL, TEAL, TEAL, TEAL, AMBER], lambda y: f"{y:.1f}", "C15  Solar hydrogen in Puglia", "EUR per kg", "MW of panels per MW of electrolyzers")
a = ax[2, 1]
a.axis("off")
n = {k: sum(r["result"] == k for r in CHECKS) for k in ("PASS", "FAIL", "SKIP")}
passed = [p for p in ("GAMS", "GNU Octave", "MATLAB") if any(r["program"].startswith(p) and r["result"] == "PASS" for r in CHECKS)]
a.text(0, .93, "How to read this", fontweight="bold", fontsize=11.5, va="top")
a.text(0, .82, "Five small models by one student.\nWorking paper, not peer reviewed.\n\nThe questions come from public projects.\nNo affiliation with any company and no endorsement.\nNo company data beyond public facts.\n\n"
       f"Second calculation with {', '.join([*passed, 'Python'])}:\n{n['PASS']} comparisons passed, {n['FAIL']} failed.\n\nAssumed inputs are listed with each study.\nWeather: ERA5, Open-Meteo.com. Power data: SMARD.de.", va="top", linespacing=1.55, color="#334155")
fig.tight_layout(h_pad=3, w_pad=3)
fig.savefig(HERE.parent.parent / "docs" / "figures" / "company_batch3_gate.png", dpi=150)
