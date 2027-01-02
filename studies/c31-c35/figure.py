"""Draws docs/figures/company_batch7_dispatch.png from data/results.json. Every bar is a calculated number."""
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


v = R["C31"]
bars(ax[0, 0], ["cheaper\nconnection", "250 free\nhours", "500 free\nhours", "1,000 free\nhours", "way through\nthe network"], [v["bonus"], *(v["gain"][k] for k in ("250", "500", "1000")), v["way"]], [AMBER, TEAL, TEAL, TEAL, GREY], lambda y: f"{y:.2f}", "C31  What steers an electrolyzer", "EUR per kg of hydrogen")
v = R["C32"]["cost"]
bars(ax[0, 1], ["normal", "hot, steam\nfrom gas", "hot, with heat\nof the reactor"], [v[k] for k in ("cold", "hot", "both")], [GREY, TEAL, TEAL], lambda y: f"{y:.0f}", "C32  Steam from the methanol reactor", "EUR of energy per t of methanol", "electrolyzer")
v = R["C33"]
bars(ax[1, 0], ["0 days", "7 days", "14 days", "7 days,\nsmall ships"], [*v["tank"].values(), v["small"]["7"]], [TEAL, TEAL, TEAL, GREY], lambda y: f"{y:,.0f}", "C33  One ammonia tank and late ships", "t of tank", "delay of a ship")
v = R["C34"]
bars(ax[1, 1], ["earned in 2025", "cost per year"], [v["earned"], v["fixed"]], [TEAL, GREY], lambda y: f"{y:.0f}", "C34  Hydrogen for 2 % at the border", "EUR per kW of electrolyzer")
v = R["C35"]
bars(ax[2, 0], ["3", "4", "5", "two stations\nwith 2"], [*v["wait"].values(), v["two"]], [TEAL, TEAL, TEAL, GREY], lambda y: f"{y:.1f}", "C35  Trucks at a hydrogen station", "minutes in the queue", "dispensers")
a = ax[2, 1]
a.axis("off")
n = {k: sum(r["result"] == k for r in CHECKS) for k in ("PASS", "FAIL", "SKIP")}
passed = [p for p in ("GAMS", "GNU Octave", "MATLAB", "CoolProp") if any(r["program"].startswith(p) and r["result"] == "PASS" for r in CHECKS)]
a.text(0, .93, "How to read this", fontweight="bold", fontsize=11.5, va="top")
a.text(0, .82, "Five small models by one student.\nWorking paper, not peer reviewed.\n\nThe questions come from public projects.\nNo affiliation with any company and no endorsement.\nNo company data beyond public facts.\n\n"
       f"Second calculation with {', '.join(passed)}:\n{n['PASS']} comparisons passed, {n['FAIL']} failed.\n\nAssumed inputs are listed with each study.\nWeather: ERA5, Open-Meteo.com. Power prices: SMARD.de.", va="top", linespacing=1.55, color="#334155")
fig.tight_layout(h_pad=3, w_pad=3)
fig.savefig(HERE.parent.parent / "docs" / "figures" / "company_batch7_dispatch.png", dpi=150)
