"""Five small models, solved on 31 December 2026. The numbers come from studies/results.json, see studies/README.md.
Same fields as the case studies in cases.py. The last sentence of each one names what the model leaves out."""
import json
import sys
from dataclasses import replace
from pathlib import Path

from cases import table
from scenes import BOX, H2, HOT, INK, MUTE, T, WATER, an, box, during, flow, pipe, sea, tank, text, turbine, turn

R = json.loads((Path(__file__).parent.parent / "studies" / "results.json").read_text(encoding="utf-8"))
MODEL_ROOT = Path(__file__).parent.parent / "studies"
for model in ("green-hydrogen-cost-sensitivity", "hydrogen-compression-staging", "battery-vs-hydrogen-storage", "italy-hydrogen"):
    sys.path.insert(0, str(MODEL_ROOT / model))
from lcoh import Plant, lcoh
from compression import isothermal_limit, work
from storage import BATTERY, HYDROGEN, cost_per_kwh
from italy_hydrogen import solar_hydrogen, rail_demand, bus_demand, vessel_hydrogen, water_need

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


def lcoh_scene():
    out = box(12, 72, 82, 44, "Electricity", HOT) + pipe("M94 94H132") + flow("M94 94H132", HOT, 4, 1.5)
    out += box(132, 62, 76, 64, "Electrolyzer", H2) + pipe("M208 94H246") + flow("M208 94H246", H2, 4, 1.5)
    out += box(246, 72, 62, 44, "H₂", H2) + text(160, 34, "52 kWh/kg", 13, MUTE)
    out += during(text(160, 156, "Power price sets the largest share", 12.5, HOT), 0, .5)
    return out + during(text(160, 156, "Base case: 4.64 EUR/kg", 12.5, H2), .5, 1)


def compression_scene():
    out = box(12, 70, 56, 42, "30 bar", MUTE) + flow("M68 91H94", H2, 3, 1.2)
    for i, x in enumerate((94, 164, 234)):
        out += box(x, 68, 54, 46, f"Stage {i + 1}", H2 if i == 2 else HOT)
        if i < 2:
            out += flow(f"M{x + 54} 91H{x + 70}", H2, 3, 1)
            out += text(x + 62, 126, "cool", 10, WATER)
    out += flow("M288 91H309", H2, 3, 1)
    return out + text(160, 156, "More stages, less electricity", 13, MUTE)


def storage_scene():
    out = box(18, 58, 112, 58, "Battery", H2) + box(190, 58, 112, 58, "H₂ tank + fuel cell", HOT)
    out += during(flow("M130 88H190", H2, 4, 1.4), 0, .4)
    out += during(flow("M190 98H130", HOT, 4, 1.4), .4, 1)
    return out + text(74, 144, "Short storage", 12, MUTE) + text(246, 144, "Long storage", 12, MUTE) + text(160, 26, "Discharge duration changes the cost", 12.5)


def italy_scene(left, right, label):
    return (box(16, 62, 115, 52, left, H2) + flow("M131 88H189", H2, 4, 1.5)
            + box(189, 62, 115, 52, right, WATER) + text(160, 150, label, 12, MUTE))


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
    "green-hydrogen-cost-sensitivity": table(
        "EUR/kg", [["Power price", "EUR/MWh", [30, 45, 60, 75, 90], 2], ["Full-load hours", "h/year", [2000, 4000, 6000, 8000], 1]],
        lambda price, hours: lcoh(replace(Plant(), power_price=price, hours=hours))["total"],
        lambda price, hours, value: f"LCOH {value:.2f} EUR/kg at {price} EUR/MWh and {hours:,} hours",
        "Illustrative inputs only. The model excludes taxes, network fees and project-specific financing."),
    "hydrogen-compression-staging": table(
        "kWh/kg", [["Inlet pressure", "bar", [1, 10, 30, 50], 2], ["Compression stages", "", [1, 2, 3, 4, 6], 2]],
        lambda inlet, stages: work(inlet, 350, stages),
        lambda inlet, stages, value: f"{value:.2f} kWh/kg, versus {isothermal_limit(inlet, 350):.2f} kWh/kg isothermal limit",
        "Ideal-gas estimate at 300 K and 75 % efficiency; it underestimates high-pressure real-gas work."),
    "battery-vs-hydrogen-storage": table(
        "EUR/kWh delivered", [["Discharge time", "h", [2, 4, 8, 24, 100, 500], 2], ["Cycles per year", "", [10, 50, 100, 200], 1]],
        lambda hours, cycles: cost_per_kwh(HYDROGEN, hours, cycles),
        lambda hours, cycles, value: f"Hydrogen {value:.2f}; battery {cost_per_kwh(BATTERY, hours, cycles):.2f} EUR/kWh delivered",
        "Illustrative storage costs and efficiencies, not supplier quotes."),
    "italy-solar": table("t H2/year (upper bound)", [["Solar yield", "kWh/kW/year", [1000, 1250, 1500, 1750, 2000], 2], ["Electrolyzer hours", "h/year", [2000, 3000, 4000, 5000, 6000], 2]],
        lambda yield_, hours: solar_hydrogen(13, yield_, 10, hours), lambda a, b, v: f"At most {v:.1f} t H2/year", "Assumes perfect timing; no storage or losses are modeled."),
    "italy-rail": table("t H2/year", [["Distance per train", "km/day", [100, 200, 300, 400, 500], 2], ["Operating days", "days/year", [200, 250, 300, 330, 365], 3]],
        lambda km, days: rail_demand(14, km, .22, days), lambda a, b, v: f"{v:.1f} t H2/year for 14 trains", "Invented route and consumption assumptions; not a fleet forecast."),
    "italy-bus": table("kg H2/day", [["Distance per bus", "km/day", [100, 150, 200, 250, 300], 3], ["Consumption", "kg/100 km", [6, 7, 8, 9, 10], 2]],
        lambda km, rate: bus_demand(6, km, rate), lambda a, b, v: f"{v:.1f} kg H2/day for six buses", "Invented daily distances and consumption; no station design."),
    "italy-vessel": table("kg H2/day", [["Electric propulsion", "kWh/day", [200, 400, 600, 800, 1000], 2], ["Fuel-cell efficiency", "%", [40, 45, 50, 55, 60], 2]],
        lambda energy, eff: vessel_hydrogen(energy, eff / 100), lambda a, b, v: f"{v:.1f} kg H2/day", "Illustrative vessel load and efficiency; excludes auxiliary loads and storage."),
    "italy-water": table("m3 water/year", [["Electrolyzer hours", "h/year", [2000, 3000, 4000, 5000, 6000], 2], ["Gross process water", "L/kg H2", [9, 10, 12, 15, 20], 2]],
        lambda hours, water: water_need(160, hours, water), lambda a, b, v: f"{v:,.0f} m3/year", "Illustrative gross process water factor; excludes site-specific treatment and cooling."),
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
    ("green-hydrogen-cost-sensitivity", "Green hydrogen cost sensitivity", "Python, standard library", "What drives the cost of green hydrogen?",
     ["The illustrative base case is 4.64 EUR/kg: 1.13 capital, 0.39 operation and 3.12 electricity.",
      "Raising electricity use by 20 % increases cost by 0.93 EUR/kg; raising the power price by 20 % adds 0.62 EUR/kg.",
      "At 2,000 full-load hours the cost is 6.17 EUR/kg; at 8,000 hours it is 3.88 EUR/kg."],
     "An educational estimate with illustrative inputs, not plant data. Taxes, network fees and project-specific financing are excluded.",
     [("Model inputs and equations", "https://github.com/errajat060/energy-modelling-projects/tree/main/studies/green-hydrogen-cost-sensitivity")], "electrolyzer-day-ahead-market-2025", lcoh_scene(),
     ["Capital, operation and electricity make up the hydrogen cost.", "The power price and electricity use have a strong effect.", "More full-load hours spread the fixed plant cost over more hydrogen."]),
    ("hydrogen-compression-staging", "Hydrogen compression in stages", "Python, standard library", "How much electricity does staged hydrogen compression use?",
     ["From 30 to 350 bar the ideal-gas estimate is 1.64 kWh/kg in one stage and 1.27 in three.",
      "Six cooled stages use 1.20 kWh/kg, approaching the 1.13 kWh/kg isothermal limit.",
      "At 350 bar real hydrogen is non-ideal, so this ideal-gas model underestimates work."],
     "A screening calculation at 300 K and 75 % efficiency. It is not a compressor design and does not model real-gas properties.",
     [("Model equations and code", "https://github.com/errajat060/energy-modelling-projects/tree/main/studies/hydrogen-compression-staging")], "compressed-hydrogen-bunkering", compression_scene(),
     ["A compressor raises the hydrogen pressure.", "Cooling between stages reduces the work and outlet temperature.", "The ideal-gas estimate is a lower bound at high pressure."]),
    ("battery-vs-hydrogen-storage", "Battery or hydrogen storage", "Python, standard library", "When is hydrogen storage cheaper than a battery?",
     ["With the illustrative inputs, a 2-hour store costs 0.78 EUR/kWh delivered for a battery and 2.82 for hydrogen.",
      "At 24 hours the estimates are 0.67 EUR/kWh for a battery and 0.36 for hydrogen.",
      "At 50 cycles a year, hydrogen becomes cheaper above about 10 hours of discharge."],
     "Illustrative costs and efficiencies, not supplier quotes. Charging and discharging cycles are capped to fit in a year.",
     [("Model inputs and equations", "https://github.com/errajat060/energy-modelling-projects/tree/main/studies/battery-vs-hydrogen-storage")], "solar-hydrogen-microgrid-sizing", storage_scene(),
     ["Batteries have low power-system cost and high energy capacity cost.", "Hydrogen has higher conversion loss but stores energy cheaply.", "Longer discharge times can shift the cost balance toward hydrogen."]),
    ("italy-solar", "Mantova solar hydrogen", "Python", "How much hydrogen could solar electricity support?",
     ["An illustrative 13 MW solar plant and 10 MW electrolyzer yield at most 375 t of hydrogen per year.",
      "The example assumes 1,500 kWh/kW/year of solar electricity and 52 kWh/kg.",
      "A 4,000-hour electrolyzer ceiling allows more energy than the solar plant supplies."],
     "An upper bound with perfect timing; no storage or losses. The operating assumptions are illustrative, not project data.",
     [("European Commission: HyMantoValley", "https://managenergy.ec.europa.eu/managenergy-discover/managenergy-news/hymantovalley-building-green-hydrogen-ecosystem-po-valley-2024-11-12_en")], "italy-h2-valley-rail-refueling-opt", italy_scene("Solar", "Electrolyzer", "Annual energy upper bound"),
     ["Solar panels generate electricity.", "An electrolyzer uses the electricity.", "The smaller annual energy limit sets the upper bound."]),
    ("italy-rail", "Valcamonica hydrogen trains", "Python", "How much hydrogen might 14 trains need?",
     ["With illustrative assumptions, 14 trains need 304.9 t of hydrogen per year.",
      "Each train travels an assumed 300 km per day for 330 days.",
      "The assumed hydrogen consumption is 0.22 kg per km."],
     "Distance, operating days and consumption are invented; this is not a forecast of the actual fleet.",
     [("Italian Ministry of Transport: H2iseO", "https://mit.gov.it/comunicazione/news/trasporti-presentato-il-primo-treno-italiano-idrogeno-che-viaggera-valcamonica")], "italy-h2-valley-rail-refueling-opt", italy_scene("Hydrogen", "Trains", "Fleet demand"),
     ["Choose train distance and operating days.", "Multiply by the assumed hydrogen consumption.", "Add the fuel required by 14 trains."]),
    ("italy-bus", "Mantova hydrogen buses", "Python", "What is the daily fuel demand for six buses?",
     ["With illustrative assumptions, six buses need 120 kg of hydrogen per day.",
      "The example assumes 250 km per bus per day and 8 kg per 100 km.",
      "Different distances and consumption change daily demand."],
     "This is not actual route or station data; refueling capacity and storage are not designed.",
     [("European Commission: HyMantoValley", "https://managenergy.ec.europa.eu/managenergy-discover/managenergy-news/hymantovalley-building-green-hydrogen-ecosystem-po-valley-2024-11-12_en")], "italy-h2-valley-rail-refueling-opt", italy_scene("Station", "Buses", "Daily fuel demand"),
     ["Choose daily distance per bus.", "Apply an assumed consumption per 100 km.", "Add the requirements of six buses."]),
    ("italy-vessel", "Mantova-inspired hydrogen vessel", "Python", "How much hydrogen might a river vessel use?",
     ["An illustrative vessel needs about 36.0 kg of hydrogen per day for propulsion.",
      "The example assumes 600 kWh/day of electric propulsion and 50 % fuel-cell efficiency.",
      "Hydrogen is valued at a lower heating value of 33.33 kWh/kg."],
     "Hypothetical vessel load and efficiency, not measured project data; auxiliary loads and storage are excluded.",
     [("European Commission: HyMantoValley", "https://managenergy.ec.europa.eu/managenergy-discover/managenergy-news/hymantovalley-building-green-hydrogen-ecosystem-po-valley-2024-11-12_en")], "italy-h2-valley-rail-refueling-opt", italy_scene("Fuel cell", "Vessel", "Propulsion energy"),
     ["Choose the electric propulsion demand.", "The fuel cell converts hydrogen energy to electricity.", "Efficiency determines how much hydrogen is needed."]),
    ("italy-water", "Puglia electrolysis water", "Python", "How much process water might 160 MW of electrolysis need?",
     ["With illustrative assumptions, 160 MW of electrolysis needs about 147,692 m3 of process water per year.",
      "The example assumes 4,000 full-load hours and 52 kWh per kg of hydrogen.",
      "An assumed 12 litres of gross process water are used per kg of hydrogen."],
     "Hours and water factor are assumptions; cooling, treatment design, source and local water availability are not modeled.",
     [("European Hydrogen Observatory: Apulia", "https://observatory.clean-hydrogen.europa.eu/hy2infra/ws1-large-scale-electrolysis/pghyv-srl-apulia-green-hydrogen-valley-project-it49")], "offshore-wind-hydrogen-water", italy_scene("Water", "Electrolyzer", "Annual process water"),
     ["Choose annual operating hours.", "Calculate hydrogen from the assumed electricity use.", "Apply an assumed gross water factor."]),
]
