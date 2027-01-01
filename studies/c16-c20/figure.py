"""Draws docs/figures/company_batch4_gate.png from data/results.json. Every bar is a calculated number."""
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


c = R["C16"]
bars(ax[0, 0], ["1 day", "3 days", "7 days", "30 days", "230 GWh", "cost of\na cavern"], [*(x["left_kg"] for x in c["store"].values()), c["salt_kg"]], [TEAL] * 5 + [GREY], lambda y: f"{y:.1f}", "C16  What a hydrogen cavern earns", "EUR per kg of storage and year", "size of the store, after paying the extra electrolyzers")
v = R["C17"]["hours"]
bars(ax[0, 1], [f"{int(k):,}" for k in v], list(v.values()), TEAL, lambda y: f"{y:.2f}", "C17  One fee for the whole hydrogen network", "EUR per kg, one entry and one exit", "full hours per year")
v = R["C18"]["contract"]
bars(ax[1, 0], list(v), [x["cover"] * 100 for x in v.values()], TEAL, lambda y: f"{y:.0f} %", "C18  Wind contract for a steady need of 100 MW", "covered in the same hour in %", "MW of wind power at sea")
c = R["C19"]
bars(ax[1, 1], ["20 %", "10 %", "5 %", "20 %,\nno tank"], [*(c["need"][k] for k in ("0.2", "0.1", "0.05")), c["no_tank"]], [TEAL, TEAL, TEAL, GREY], lambda y: f"{y:,.0f}", "C19  Solar hydrogen in a town gas network", "homes that are needed", "limit for hydrogen in the gas, by volume")
c = R["C20"]
bars(ax[2, 0], ["natural\ngas", *(f"{float(k):g}\nEUR/kg" for k in c["mix"])], [c["gas"]["on"], *(x["on"] for x in c["mix"].values())], [GREY, TEAL, TEAL, TEAL, TEAL], lambda y: f"{y:,.0f}", "C20  A gas turbine with hydrogen", "hours in operation in 2025", "50 % hydrogen by volume, by price of hydrogen")
a = ax[2, 1]
a.axis("off")
n = {k: sum(r["result"] == k for r in CHECKS) for k in ("PASS", "FAIL", "SKIP")}
passed = [p for p in ("GAMS", "GNU Octave", "MATLAB") if any(r["program"].startswith(p) and r["result"] == "PASS" for r in CHECKS)]
a.text(0, .93, "How to read this", fontweight="bold", fontsize=11.5, va="top")
a.text(0, .82, "Five small models by one student.\nWorking paper, not peer reviewed.\n\nThe questions come from public projects.\nNo affiliation with any company and no endorsement.\nNo company data beyond public facts.\n\n"
       f"Second calculation with {', '.join([*passed, 'Python'])}:\n{n['PASS']} comparisons passed, {n['FAIL']} failed.\n\nAssumed inputs are listed with each study.\nWeather: ERA5, Open-Meteo.com. Power prices: SMARD.de.", va="top", linespacing=1.55, color="#334155")
fig.tight_layout(h_pad=3, w_pad=3)
fig.savefig(HERE.parent.parent / "docs" / "figures" / "company_batch4_gate.png", dpi=150)
