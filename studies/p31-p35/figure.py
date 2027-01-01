"""Draws the five results of data/results.json. Nothing is typed in by hand here."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).parent
d = json.loads((HERE / "data" / "results.json").read_text())
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 15, "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#94A3B8", "text.color": "#0F172A"})
fig, ax = plt.subplots(3, 2, figsize=(13, 15.5), dpi=130); ax = ax.ravel(); TEAL = "#0F766E"


def bars(a, title, note, labels, values, fmt, colors=None):
    a.barh(labels[::-1], values[::-1], color=(colors or [TEAL] * len(values))[::-1], height=.62)
    for k, v in enumerate(values[::-1]):
        a.text(v + max(values) * .02, k, fmt % v, va="center")
    a.set_xlim(0, max(values) * 1.2); a.set_xticks([]); a.spines["bottom"].set_visible(False); a.tick_params(length=0)
    a.set_title(title, loc="left", fontsize=17, fontweight="bold", pad=34); a.text(0, 1.03, note, transform=a.transAxes, color="#475569", fontsize=13.5)


hours = ("2000", "4000", "6000", "8760")
bars(ax[0], "P31  Core network tariff, EUR/kg", "Entry and exit, 2027 tariff, by hours of use a year", [f"{int(h):,} h" for h in hours], [d["P31"]["per_kg"][h]["HHV"] for h in hours], "%.2f")
bars(ax[1], "P32  Hydrogen made from power, %", "By gas price, CO2 at 80 EUR/t, power prices of 2025", [f"{g} EUR/MWh" for g in (20, 30, 40, 50, 60)], [100 * d["P32"][f"{g}|80"]["power_share"] for g in (20, 30, 40, 50, 60)], "%.0f %%")
c = d["P33"]["cases"]
bars(ax[2], "P33  Energy through one pipe, GW", "100 km, 0.98 m wide, 80 to 60 bar", ["new, coated", "repurposed", "repurposed,\nrough", "methane,\nrepurposed"], [c["new, coated inside"]["GW"], c["repurposed"]["GW"], c["repurposed, rough"]["GW"], d["P33"]["methane"]["repurposed"]["GW"]], "%.1f", [TEAL] * 3 + ["#94A3B8"])
bars(ax[3], "P34  Running hours in 2025", "By value of hydrogen, stack wear counted", [f"{v} EUR/kg" for v in (3, 4, 5, 6)], [d["P34"][str(v)]["aware"]["hours"] for v in (3, 4, 5, 6)], "%.0f h")
bars(ax[4], "P35  Electricity cost, EUR/kg", "Steady offtake, by size of the store, prices of 2025", [f"{h} h" if h else "no store" for h in (0, 6, 12, 24, 168)], [d["P35"]["year"][f"{h}|1.5"] for h in (0, 6, 12, 24, 168)], "%.2f")
x = (0, 6, 12, 24, 48); m = d["P35"]["saving_mc"]; a = ax[5]
a.fill_between(x, [100 * m[str(h)]["p10"] for h in x], [100 * m[str(h)]["p90"] for h in x], color="#99F6E4", lw=0); a.plot(x, [100 * m[str(h)]["p50"] for h in x], color=TEAL, lw=3)
a.text(25, 100 * m["24"]["p50"] + 2, "middle case"); a.text(20, 100 * m["24"]["p90"] - 7, "8 of 10 cases"); a.set_ylim(0, 65); a.set_xlim(0, 48); a.set_xticks(x); a.set_xlabel("Store in hours of offtake"); a.grid(axis="y", color="#E2E8F0"); a.set_axisbelow(True)
a.set_title("P35  Saving with a store, %", loc="left", fontsize=17, fontweight="bold", pad=34); a.text(0, 1.03, "200 random cases, eight weeks each", transform=a.transAxes, color="#475569", fontsize=13.5)
fig.tight_layout(h_pad=3, w_pad=3, rect=(0, .035, 1, 1))
fig.text(.02, .008, "Working paper, not peer reviewed. Power prices: Bundesnetzagentur, SMARD.de, CC BY 4.0. Running costs only.", color="#475569", fontsize=13)
fig.savefig(HERE.parent.parent / "docs" / "figures" / "p31_p35_provenance_gate.png")
