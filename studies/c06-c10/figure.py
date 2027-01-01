"""Draws docs/figures/company_batch2_gate.png from data/results.json. Every bar is a calculated number."""
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).parent
R = json.loads((HERE/"data"/"results.json").read_text())
CHECKS = json.loads((HERE/"data"/"checks.json").read_text())
TEAL, AMBER, GREY, INK = "#0F766E", "#B45309", "#64748B", "#0F172A"
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "font.size": 10.5, "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#CBD5E1",
                     "text.color": INK, "axes.labelcolor": "#334155", "xtick.color": "#334155", "ytick.color": "#334155", "axes.titleweight": "bold", "axes.titlesize": 11.5, "axes.titlelocation": "left"})
fig, ax = plt.subplots(3, 2, figsize=(11, 12))


def bars(a, names, values, colours, text, title, label, x=""):
    b = a.bar(names, values, color=colours, width=.58)
    a.bar_label(b, [text(v) for v in values], padding=3, fontweight="bold")
    a.set_title(title, pad=12); a.set_ylabel(label); a.set_xlabel(x); a.tick_params(length=0); a.margins(y=.14)


v = R["C06"]["co2_saved"]
bars(ax[0, 0], [f"{float(k)*100:.0f} %" for k in v], [x*100 for x in v.values()], TEAL, lambda y: f"{y:.0f} %", "C06  CO₂ saved by mixing in hydrogen", "CO₂ saved in %", "share of hydrogen in the gas, by volume")
v = R["C07"]["routes_80"]
bars(ax[0, 1], list(v), list(v.values()), [TEAL, TEAL, GREY], lambda y: f"{y:.2f}", "C07  Three ways to make hydrogen", "EUR per kg, energy and CO₂ only", "power 80, gas 35 EUR/MWh, CO₂ 80 EUR/t")
v = R["C08"]["tank"]
bars(ax[1, 0], [f"{int(k)*22.9:.0f}" for k in v], [x["power"]/1000 for x in v.values()], TEAL, lambda y: f"{y:.0f}", "C08  A larger tank finds cheaper hours", "power costs in 1,000 EUR per year", "tank in kg of hydrogen, prices of 2025")
c = R["C09"]
bars(ax[1, 1], ["other feed", *(f"hydrogen\n{float(k):.1f} EUR/kg" for k in c["green"])], [c["first"], *c["green"].values()], [AMBER, TEAL, TEAL, TEAL], lambda y: f"{y:.0f}", "C09  Cost of saving CO₂ in a biorefinery", "EUR per t of CO₂")
c = R["C10"]
bars(ax[2, 0], ["as\nplanned", "1 year\nlate", "3 years\nlate", "30 %\nmore cost", "1 in 10 is\nworse than"], [c["base"], c["delay"]["1"], c["delay"]["3"], c["over"]["30"], c["monte_carlo"]["p90"]], [GREY, TEAL, TEAL, TEAL, AMBER], lambda y: f"{y:.2f}", "C10  Delay and higher costs of a pipeline", "EUR per kg, without electricity")
a = ax[2, 1]; a.axis("off")
n = {k: sum(r["result"] == k for r in CHECKS) for k in ("PASS", "FAIL", "SKIP")}
a.text(0, .93, "How to read this", fontweight="bold", fontsize=11.5, va="top")
a.text(0, .82, "Five small models by one student. Working paper, not peer reviewed.\n\nThe questions come from public projects.\nNo affiliation with any company and no endorsement.\nNo company data beyond public facts.\n\n"
       f"Second calculation with {'GAMS, GNU Octave, MATLAB and CoolProp' if any(r['program'] == 'MATLAB' and r['result'] == 'PASS' for r in CHECKS) else 'GAMS, GNU Octave and CoolProp'}:\n{n['PASS']} comparisons passed, {n['FAIL']} failed.\n\nAssumed inputs are listed with each study.", va="top", linespacing=1.55, color="#334155")
fig.tight_layout(h_pad=3, w_pad=3)
fig.savefig(HERE.parent.parent/"docs"/"figures"/"company_batch2_gate.png", dpi=150)
