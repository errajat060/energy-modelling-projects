"""Five small models, solved on 31 December 2026. The numbers come from studies/results.json, see studies/README.md.
Same fields as the case studies in cases.py. The last sentence of each one names what the model leaves out."""
import json
from pathlib import Path

from cases import table
from scenes import BOX, H2, HOT, INK, MUTE, T, WATER, an, box, during, flow, pipe, sea, tank, text, turbine, turn

R = json.loads((Path(__file__).parent.parent / "studies" / "results.json").read_text(encoding="utf-8"))
SMARD = ("Prices: Bundesnetzagentur, SMARD.de, CC BY 4.0", "https://www.smard.de/en")


def cavern():
    out = f'<path d="M0 62H320" stroke="{MUTE}" stroke-width="2"/>' + box(14, 18, 84, 32, "Electrolyzer", H2) + box(226, 18, 80, 32, "Industry", MUTE)
    out += pipe("M98 34H226") + flow("M98 34H226", H2, 5, 3) + pipe("M160 38V84")
    out += during(flow("M160 38V84", H2, 3, 1.4), 0, .333) + during(flow("M160 84V38", H2, 3, 1.4), .667, 1)
    return out + tank(126, 84, 68, 84, (.4, .92, .92, .4), "0;.333;.667;1") + text(72, 104, "Salt", 12.5, MUTE) + during(text(254, 104, "Power is cheap", 12.5, H2), 0, .333) + during(text(254, 104, "Full cavern", 12.5), .333, .667) + during(text(254, 104, "Power is costly", 12.5, HOT), .667, 1)


def soec():
    out = box(20, 44, 118, 64, "", HOT) + box(182, 44, 118, 64, "", H2) + text(79, 72, "Solid oxide", 13, HOT) + text(79, 92, "about 800 °C", 12) + text(241, 72, "PEM", 13, H2) + text(241, 92, "about 60 °C", 12)
    out += during(flow("M79 40V8", H2, 3, 1.4) + flow("M241 40V8", H2, 3, 1.4), 0, .667)
    out += f'<path d="M20 150H300" stroke="{MUTE}" stroke-width="2"/>'
    out += during(flow("M79 146V112", HOT, 3, 1.6), 0, .667) + during(flow("M241 146V112", HOT, 4, 1.2), 0, .667) + during(flow("M79 146V112", HOT, 1, 1.8), .667, 1)
    return out + during(text(160, 170, "Electricity", 12, MUTE), 0, .667) + during(text(79, 170, "kept warm", 12, HOT) + text(241, 170, "off", 12, MUTE), .667, 1)


def carrier():
    truck = lambda full, path: (f'<g><rect x="0" y="0" width="46" height="18" rx="8" fill="{H2 if full else BOX}" stroke="{INK}" stroke-width="1.6"/><path d="M48 4H60L64 11V18H48Z" fill="{BOX}" stroke="{INK}" stroke-width="1.6"/>'
                                f'<circle cx="12" cy="21" r="4.5" fill="{MUTE}"/><circle cx="34" cy="21" r="4.5" fill="{MUTE}"/><circle cx="56" cy="21" r="4.5" fill="{MUTE}"/>{path}</g>')
    out = box(10, 62, 62, 52, "Load", H2) + box(248, 62, 62, 52, "Unload", HOT) + f'<path d="M76 58H244M76 140H244" stroke="{MUTE}" stroke-width="2"/>'
    out += truck(True, turn("76 31;180 31", dur=T / 3)) + truck(False, turn("180 113;76 113", dur=T / 3))
    return out + text(160, 86, "Hydrogen in oil", 12.5, H2) + text(142, 158, "Empty oil goes back", 12, MUTE) + flow("M279 172V118", HOT, 3, 1.5) + text(270, 173, "Heat", 12, HOT, "end")


def methanol():
    out = box(10, 30, 80, 38, "Electrolyzer", H2) + pipe("M90 49H122") + flow("M90 49H122", H2, 2, 1.2) + tank(122, 20, 44, 60, (.25, .9, .9, .25), "0;.333;.667;1") + text(144, 98, "Buffer", 12, MUTE)
    out += pipe("M166 49H206") + flow("M166 49H206", H2, 2, 1.6) + box(206, 26, 88, 50, "Reactor", MUTE) + f'<path d="M250 156V80" stroke="{MUTE}" stroke-width="0"/>'
    out += flow("M40 130H190V62H206", MUTE, 5, 3.4, 5) + text(40, 118, "CO₂", 13, MUTE) + flow("M250 78V140", WATER, 3, 1.6, 5) + text(250, 164, "Methanol", 13, WATER)
    return out


def wind():
    out = sea(146) + turbine(36, 62, 1, 3) + turbine(84, 70, .9, 3.4) + turbine(128, 62, 1, 2.8)
    out += pipe("M144 128H292") + flow("M144 128H292", HOT, 5, 2.4) + text(236, 148, "Cable is full", 12, HOT)
    return out + during(pipe("M144 84H196") + flow("M144 84H196", HOT, 3, 1.4) + box(196, 62, 104, 42, "Electrolyzer", H2) + flow("M248 58V10", H2, 3, 1.5) + text(262, 32, "Hydrogen", 12, H2, "start"), .333, 1)


def grid(name, sliders, words, note, unit, value=lambda v: v):
    g = R[name]
    rows, columns = g["rows"], g["columns"]
    at = lambda a, b: g["values"][rows.index(a)][columns.index(b)]
    return table(unit, sliders, lambda a, b: value(at(a, b)), lambda a, b, v: words(a, b, at(a, b)), note)


TOOLS = {
    "cavern": grid("cavern", [["Working gas in the cavern", "t", R["cavern"]["rows"], 4], ["Electrolyzer size", "times the need", R["cavern"]["columns"], 1]],
                   lambda a, b, v: f"{v:.2f} EUR/kg for electricity", "The need is 1 t of hydrogen per hour, so 336 t last two weeks. The cavern itself costs extra.", "EUR of electricity per kg"),
    "soec": grid("soec", [["Hours of operation", "per year", R["soec"]["rows"], 4], ["Wear of the hot stack", "% per 1000 h", R["soec"]["columns"], 1]],
                 lambda a, b, v: f"Solid oxide {v[0]:.2f}, PEM {v[1]:.2f} EUR/kg", "The line shows the solid oxide type. Both run in the cheapest hours of 2025. Stacks cost extra.".replace("%", "%"), "EUR of energy per kg", lambda v: v[0]),
    "carrier": grid("carrier", [["Distance", "km", R["carrier"]["rows"], 3], ["Heat that is waste heat", "%", R["carrier"]["columns"], 0]],
                    lambda a, b, v: f"Liquid carrier {v[0]:.1f}, compressed gas {v[1]:.1f} kWh/kg", "The line shows the liquid carrier. The way back is included.", "kWh of energy per kg", lambda v: v[0]),
    "methanol": grid("methanol", [["Hydrogen buffer", "hours", R["methanol"]["rows"], 3], ["Lowest reactor load", "%", R["methanol"]["columns"], 0]],
                     lambda a, b, v: f"{v:.0f} EUR per t of methanol for electricity", "Below 100 % the reactor may also run up to 120 %. Plant and CO₂ cost extra.", "EUR of electricity per t"),
    "wind": grid("wind", [["Cable", "% of the wind farm", R["wind"]["rows"], 3], ["Electrolyzer", "% of the wind farm", R["wind"]["columns"], 1]],
                 lambda a, b, v: (f"{v[3]:.1f} thousand t per year from {v[2] / v[1] * 100:.0f} % of the lost power" if v[1] else "The cable carries everything"), "For 1000 MW of turbines.", "thousand t of hydrogen per year", lambda v: v[3]),
}

# id, short name, label, question, three results, limits, sources, project that fits, drawing, three steps
STUDIES = [
    ("cavern", "Salt cavern for hydrogen", "Python and GAMS", "How much does a salt cavern save when power prices swing?",
     ["A cavern for two weeks of use lowers the electricity cost from 4.75 to 2.94 EUR/kg, with an electrolyzer twice as large as the need.",
      "A store for one day saves only 0.15 EUR/kg. The pressure may change by 10 bar per day at most, and that slows a small cavern down.",
      "About 35 % of the hydrogen has to stay in the cavern as cushion gas, for 60 to 180 bar."],
     "All prices of 2025 are known in advance. The cost of the cavern, the cushion gas and the larger electrolyzer is not included.",
     [SMARD, ("DEEP.KBB on 10 bar per day", "https://smri.memberclicks.net/assets/docs/Abstracts/2023/Spring/MP2023S_Hasanpour%202.pdf")], "electrolyzer-day-ahead-market-2025", cavern(),
     ["When power is cheap, the electrolyzer makes more hydrogen than needed.", "The rest goes into a cavern in the salt.", "When power is costly, the cavern feeds the industry."]),
    ("soec", "Solid oxide or PEM", "Python and Octave", "When is a hot electrolyzer cheaper to run than PEM?",
     ["From about 3,300 hours per year the solid oxide type has the lower energy cost, with 0.25 % wear per 1000 hours.",
      "At 5,000 hours it needs 2.81 EUR/kg for energy, PEM 3.26 EUR/kg.",
      "Below that PEM wins. It can switch off, while the hot stack has to stay warm. In the 500 cheapest hours of 2025 power even had a price below zero."],
     "Steam is bought for 30 EUR/MWh. Stack prices are not included, and the electricity need of both types is my assumption.",
     [SMARD, ("US Department of Energy, wear and stack targets", "https://www.energy.gov/node/4827231")], "high-pressure-aem-stack-design", soec(),
     ["Both types make hydrogen. The hot one needs less electricity, because steam brings part of the energy.", "With time both stacks wear out and need more electricity.", "When power is costly, PEM switches off. The hot stack still needs power to stay warm."]),
    ("carrier", "Hydrogen in a liquid carrier", "Python and Octave", "Does a liquid carrier save energy on the road?",
     ["Not without waste heat. Setting the hydrogen free takes 10.0 kWh/kg of heat, and that is more than all the diesel for 300 km.",
      "Over 300 km the carrier needs 11.6 kWh/kg and compressed gas 5.1 kWh/kg.",
      "If waste heat covers about 65 % of the heat, both are equal at 300 km."],
     "Truck load, diesel use and compression are my assumptions. The energy for loading the carrier, and all costs, are left out.",
     [("Capacity and heat of the carrier, in US patent 12,209,018", "https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12209018")], "electrolyzer-waste-heat-district-energy", carrier(),
     ["The hydrogen is bound to an oil and travels like a normal liquid.", "At the goal, heat of about 300 °C sets it free again.", "The oil is not used up. It has to go back."]),
    ("methanol", "Methanol from hydrogen", "Python and GAMS", "How large should the hydrogen buffer of a methanol plant be?",
     ["A buffer of 12 hours lowers the electricity cost from 897 to 615 EUR per t of methanol, with a reactor that always runs at full load.",
      "From 12 to 96 hours it falls by only 50 EUR more.",
      "If the reactor may go down to 50 % load, a buffer of 12 hours is enough for 573 EUR per t."],
     "All prices of 2025 are known in advance. The load limits of the reactor are my assumption. CO₂, plant and heat are not included.",
     [SMARD, ("Related study: Mucci, Mitsos and Bongartz, 2023", "https://arxiv.org/abs/2305.18338")], "solar-hydrogen-microgrid-sizing", methanol(),
     ["When power is cheap, the electrolyzer fills the buffer.", "The reactor turns hydrogen and CO₂ into methanol and water.", "When power is costly, the reactor uses the buffer."]),
    ("wind", "Wind power without a cable", "Python and Octave", "What can hydrogen do with wind power that the cable cannot carry?",
     ["A 1000 MW wind farm with a 700 MW cable loses about 777 GWh per year, 16 % of its power.",
      "An electrolyzer of 100 MW uses 52 % of it and makes about 7,600 t of hydrogen per year.",
      "Twice the size catches everything in this case, but it gives only 1.9 times the hydrogen."],
     "All turbines see the same wind, so the model gives more power at full load than a real wind farm. No costs.",
     [("BSH, wind at FINO1", "https://digitale-bibliothek.bsh.bund.de/viewer/fulltext/189920/9/")], "offshore-wind-hydrogen-water", wind(),
     ["In strong wind the farm makes more power than the cable can carry.", "An electrolyzer at sea takes the rest.", "It turns this power into hydrogen."]),
]
