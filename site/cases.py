"""Six case studies of public hydrogen projects in Germany and Italy.

These projects belong to other companies. The facts come from the linked pages, in own words, as of 31 December 2026.
"check" is a small calculation of my own with the published numbers. No logos, photos or copied text are used.
"""
from scenes import BOX, H2, HOT, INK, MUTE, T, WATER, an, box, during, flow, panel, pipe, sea, tank, text, turbine, turn

AS_OF = "31 December 2026"


def vapour(x, y, n=3):
    """Water vapour that rises and fades."""
    return "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="{MUTE}" opacity="0">{an("cy", f"{y};{y - 34}", dur=3, begin=-i)}{an("r", "4;11", dur=3, begin=-i)}{an("opacity", ".5;0", dur=3, begin=-i)}</circle>' for i in range(n))


def lingen():
    route = "M112 100H236"
    out = turbine(30, 44, .6, 3) + flow("M38 100H56", HOT, 2, 1.2, 3)
    for i, start in enumerate((0, 1 / 3, 2 / 3)):
        unit = box(56, 40 + i * 34, 56, 28, "100 MW", H2)
        out += unit if not i else during(unit, round(start, 3), 1)
    return out + pipe(route) + flow(route, H2, 6, 3.4) + box(236, 74, 66, 52, "Industry", MUTE) + text(174, 84, "about 120 km", 12, MUTE) + text(84, 164, "Lingen", 12.5) + text(269, 146, "Marl", 12.5)


def salcos():
    out = box(12, 96, 78, 40, "100 MW", H2) + text(51, 154, "Electrolyzer", 12, MUTE) + pipe("M90 116H132") + flow("M90 116H132", H2, 3, 1.6)
    out += f'<path d="M136 40H188L194 126L176 146H148L130 126Z" fill="{BOX}" stroke="{MUTE}" stroke-width="2" stroke-linejoin="round"/>' + text(162, 164, "Iron ore to iron", 12, MUTE)
    for i, x in enumerate((148, 162, 176)):
        out += f'<circle r="6" fill="#b4532a">{an("fill", "#b4532a;#b4532a;#94a3b8;#94a3b8", "0;.3;.75;1", begin=-i * 3)}<animateMotion path="M{x} 44L{x} 126" dur="{T}s" begin="{-i * 3}s" repeatCount="indefinite"/></circle>'
    out += vapour(162, 32) + text(206, 26, "Water vapour", 12, WATER, "start") + pipe("M194 126H232") + flow("M194 126H232", MUTE, 2, 2)
    return out + box(232, 84, 74, 52, "Electric", HOT) + text(269, 154, "furnace", 12, MUTE) + f'<path d="M269 84l-7 -13h8l-5 -13" fill="none" stroke="{HOT}" stroke-width="2.5">{an("opacity", "1;.2;1", dur=.9)}</path>'


def grid():
    old = ["M40 40L110 66L180 48L280 70", "M110 66L96 130L190 140", "M180 48L190 140"]
    new = ["M190 140L280 70", "M96 130L40 40"]
    out = "".join(f'<path d="{p}" fill="none" stroke="{MUTE}" stroke-width="6" opacity=".45" stroke-linejoin="round"/>' for p in old)
    out += during("".join(flow(p, H2, 5, 3.4) for p in old), .333, 1)
    out += during("".join(f'<path d="{p}" fill="none" stroke="{HOT}" stroke-width="6" stroke-dasharray="9 6"/>' + flow(p, H2, 4, 3) for p in new), .667, 1)
    out += "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="{BOX}" stroke="{INK}" stroke-width="2"/>' for x, y in ((40, 40), (110, 66), (180, 48), (280, 70), (96, 130), (190, 140)))
    return out + text(230, 26, "Old gas pipes 60 %", 12, MUTE) + during(text(262, 128, "New 40 %", 12.5, HOT), .667, 1) + text(66, 168, "9,040 km", 14)


def ammonia():
    ship = f'<g><path d="M0 0H76L64 20H10Z" fill="{BOX}" stroke="{INK}" stroke-width="1.8"/><circle cx="22" cy="-5" r="9" fill="{WATER}"/><circle cx="44" cy="-5" r="9" fill="{WATER}"/>{turn("-90 122;6 122;6 122;-90 122", "0;.25;.7;1")}</g>'
    out = sea(142) + ship + tank(98, 70, 40, 62, [.2, .2, .9, .45, .2], "0;.25;.6;.85;1", WATER) + text(118, 62, "Ammonia", 12, WATER)
    out += pipe("M138 100H164") + flow("M138 100H164", WATER, 2, 1.4) + box(164, 74, 64, 52, "Cracker", HOT) + flow("M196 74V28", MUTE, 3, 2.2, 4) + text(206, 40, "Nitrogen", 12, MUTE, "start")
    return out + pipe("M228 100H318") + flow("M228 100H318", H2, 5, 2.4) + text(272, 86, "Hydrogen", 12, H2) + text(272, 124, "to the grid", 12, MUTE)


def puglia():
    out = f'<circle cx="38" cy="32" r="12" fill="{HOT}">{an("r", "11;14;11", dur=3)}</circle>' + panel(14, 64) + panel(14, 104)
    for y, words, name in ((58, "60 MW", "Brindisi"), (106, "100 MW", "Taranto")):
        out += flow(f"M66 {y + 16}H104", HOT, 3, 1.4, 3) + box(104, y, 62, 32, words, H2) + pipe(f"M166 {y + 16}H226") + flow(f"M166 {y + 16}H226", H2, 4, 2.2) + text(196, y + 6, name, 11.5, MUTE)
    return out + box(226, 58, 74, 80, "Industry", MUTE) + text(170, 30, "Planned, permit in dispute", 12.5) + text(160, 166, "Two sites, 160 MW", 12.5, H2)


def lombardy():
    train = f'<g><path d="M0 0H92Q110 0 114 22V30H0Z" fill="{BOX}" stroke="{H2}" stroke-width="2"/><g fill="{H2}" opacity=".7"><rect x="10" y="7" width="16" height="10" rx="2"/><rect x="34" y="7" width="16" height="10" rx="2"/><rect x="58" y="7" width="16" height="10" rx="2"/></g><g fill="{MUTE}"><circle cx="20" cy="32" r="5"/><circle cx="44" cy="32" r="5"/><circle cx="92" cy="32" r="5"/></g>{turn("-130 124;60 124;60 124;340 124", "0;.33;.62;1")}</g>'
    hills = f'<path d="M0 108L46 52L84 96L128 38L176 100L214 66L262 108Z" fill="{WATER}" opacity=".18"/>'
    out = hills + f'<path d="M0 162H320" stroke="{MUTE}" stroke-width="3"/>' + box(14, 20, 92, 34, "Hydrogen", H2) + pipe("M106 37H132V112", 7) + during(flow("M106 37H132V112", H2, 4, 1.8), .333, .62)
    plane = f'<g><path d="M0 0L34 -3Q42 0 34 3L0 4L-8 -8H-4ZM14 0L4 14H10L24 0Z" fill="{INK}"/>{turn("190 86;190 86;330 20", "0;.6;1")}</g>'
    return out + train + plane + text(258, 104, "Malpensa", 12, MUTE) + f'<path d="M190 92H316" stroke="{MUTE}" stroke-width="2"/>'


RWE = "https://www.rwe.com/en/press/rwe-generation/2026-08-04-get-h2-nukleus-gains-momentum/"
SALZGITTER = "https://www.salzgitter-ag.com/fileadmin/finanzberichte/2026/h1/en/downloads/szag-h1-2026-en.pdf"
SALZGITTER_YEAR = "https://www.salzgitter-ag.com/fileadmin/finanzberichte/2025/gb2025/en/downloads/szag-ar2025-complete.pdf"
BNETZA = "https://www.bundesnetzagentur.de/SharedDocs/Pressemitteilungen/EN/2024/20241022_H2.html"
UNIPER = "https://www.uniper.energy/news/open-season-for-the-hydrogen-import-terminal-wilhelmshaven"
UNIPER_HUB = "https://www.uniper.energy/about-uniper/projects/energy-transformation-hub-northwest"
EDISON = "https://www.edison.it/en/hydrogen"
IPCEI = "https://observatory.clean-hydrogen.europa.eu/hy2infra/ws1-large-scale-electrolysis/pghyv-srl-apulia-green-hydrogen-valley-project-it49"
GAZZETTA = "https://www.lagazzettadelmezzogiorno.it/news/puglia/2264012/brindisi-un-altro-no-per-edison-salta-limpianto-di-idrogeno.html"
FNM = "https://www.fnmgroup.it/en/2026/06/22/h2iseo-ansfisa-grants-the-authorisation-to-enter-into-service-the-project-enters-the-decisive-phase-towards-commercial-operation/"
TH2 = "https://h2v.eu/hydrogen-valley-platform/hydrogen-valleys-glance/th2icino"

# id, short name, country, question, facts, own calculation, sources, own model that fits, drawing, three steps
CASES = [
    ("lingen", "Lingen and GET H2", "Germany", "How does hydrogen get from a power plant site to industry?",
     ["RWE is building 300 MW of electrolysis in Lingen in three steps of 100 MW.", "In August 2026 the first hydrogen reached the chemical park in Marl through about 120 km of pipelines.", "The plan is 200 MW by the end of 2026 and 300 MW from 2027. At full load that gives 5.6 t of hydrogen per hour."],
     "300 MW divided by 5.6 t/h is about 54 kWh per kg. My small alkaline plant model needs 53.2 at its best load.",
     [("RWE", RWE)], "alkaline-electrolysis-plant-balance", lingen(), ["The first 100 MW unit makes hydrogen.", "A second unit follows. The pipelines lead to Marl.", "The third unit brings the plant to 300 MW."]),
    ("salcos", "SALCOS in Salzgitter", "Germany", "Can a steel plant replace coal with hydrogen?",
     ["Salzgitter AG is building a plant that turns ore into about 2 million t of iron per year without a blast furnace.", "Its own 100 MW electrolyzer should make about 9,000 t of hydrogen per year.", "The start of the first stage is planned for the first half of 2027. The decision on further stages is planned for 2028/29."],
     "Iron oxide needs at least 54 kg of hydrogen per t of iron. So 9,000 t is enough for about 8 % of 2 million t. The rest needs other gas or bought hydrogen.",
     [("Half-year report 2026", SALZGITTER), ("Annual report 2025", SALZGITTER_YEAR)], "hydrogen-dri-steel-balance", salcos(), ["The electrolyzer makes hydrogen next to the steel plant.", "Hydrogen takes the oxygen out of the ore. Water vapour rises.", "An electric furnace melts the iron into steel."]),
    ("core-grid", "German hydrogen core grid", "Germany", "How do you build a hydrogen grid for a whole country?",
     ["The Bundesnetzagentur approved the grid in October 2024. It has 9,040 km of pipelines.", "About 60 % are existing gas pipelines that will be converted. About 40 % are new.", "The expected investment is 18.9 billion EUR. The grid should be finished step by step by 2032."],
     "18.9 billion EUR over 9,040 km is about 2.1 million EUR per km, with old and new pipelines mixed.",
     [("Bundesnetzagentur", BNETZA)], "hydrogen-pipeline-vs-onsite-germany", grid(), ["Germany already has many gas pipelines.", "About 60 % of the grid comes from converting them.", "New pipelines close the gaps."]),
    ("wilhelmshaven", "Ammonia for Wilhelmshaven", "Germany", "Can hydrogen arrive by ship as ammonia?",
     ["Uniper plans an import terminal for up to 2.6 million t of ammonia per year.", "A cracker would split it into about 350,000 t of hydrogen for the core grid.", "The project is in an early engineering phase. I found no final investment decision."],
     "Ammonia is 17.8 % hydrogen by mass, so 2.6 million t hold about 462,000 t. The planned 350,000 t are 76 % of that.",
     [("Uniper, capacity", UNIPER), ("Uniper, project status", UNIPER_HUB)], "compressed-hydrogen-bunkering", ammonia(), ["A ship brings liquid ammonia.", "The cracker splits it with heat into nitrogen and hydrogen.", "The hydrogen goes into the grid."]),
    ("puglia", "Puglia Green Hydrogen Valley", "Italy", "Can solar power in southern Italy supply industry with hydrogen?",
     ["Edison, Sosteneo and Saipem plan 60 MW of electrolysis in Brindisi and 100 MW in Taranto.", "Together they should make about 250 million m³ of hydrogen per year. An EU page names 2028 as the start.", "The region objected because of landscape protection. In December 2026 a newspaper reported a negative result of the permit procedure for Brindisi."],
     "250 million m³ are about 22,500 t. With 53.2 kWh per kg that means about 7,500 hours at full load per year, much more than solar panels alone can give.",
     [("Edison", EDISON), ("EU project page", IPCEI), ("Gazzetta del Mezzogiorno", GAZZETTA)], "solar-hydrogen-microgrid-sizing", puglia(), ["Renewable power runs the electrolyzers.", "Two sites are planned, Brindisi and Taranto.", "Industry nearby would use the hydrogen."]),
    ("lombardy", "TH2ICINO and H2iseO", "Italy", "What can a hydrogen valley do for trains and an airport?",
     ["H2iseO will replace all diesel trains between Brescia, Iseo and Edolo with 14 hydrogen trains. Service is planned from early 2027.", "The plants in Iseo and Edolo were finished in June 2026. Iseo uses steam reforming and can make 1,150 kg per day. Edolo uses electrolysis.", "TH2ICINO is an EU project around Malpensa airport. It aims at 500 t of hydrogen per year, and a feasibility study is done."],
     "500 t per year are about 1,370 kg per day. The invented valley in my own model uses 349 kg per day.",
     [("FNM Group, H2iseO", FNM), ("Hydrogen valley platform, TH2ICINO", TH2)], "italy-h2-valley-rail-refueling-opt", lombardy(), ["A hydrogen train comes down the valley.", "It fills up at the station.", "Further west, the airport plans its own hydrogen."]),
]


def table(unit, sliders, value, words, note):
    """The numbers behind the sliders of one case: a row for each step of the first slider, a column for each of the second."""
    second = sliders[1][2] if len(sliders) > 1 else [None]
    return {"y": unit, "s": sliders, "val": [[round(value(a, b), 3) for b in second] for a in sliders[0][2]],
            "text": [[words(a, b, value(a, b)) for b in second] for a in sliders[0][2]], "n": note}


IRON = 3 * 2.016 / (2 * 55.845)  # t of hydrogen per t of iron, from Fe2O3 + 3 H2
AMMONIA = 3 * 1.008 / 17.031  # share of hydrogen in the mass of ammonia
TRAIN_KG = list(range(40, 261, 20))

TOOLS = {
    "lingen": table("t of hydrogen per hour", [["Power", "MW", [50, 100, 150, 200, 250, 300], 5], ["Electricity need", "kWh/kg", [48, 50, 52, 54, 56, 58, 60], 3]],
                    lambda mw, need: mw / need, lambda mw, need, v: f"{v:.1f} t of hydrogen per hour", "RWE names 5.6 t per hour at 300 MW."),
    "salcos": table("% of 2 million t of iron", [["Hydrogen per year", "thousand t", [9, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110], 0]],
                    lambda h2, _: min(100, h2 / IRON / 2000 * 100), lambda h2, _, v: "Enough for all the iron" if v >= 100 else f"Enough for {v:.0f} % of the iron",
                    "This is the chemical minimum. A real plant needs more hydrogen."),
    "core-grid": table("million EUR per converted km", [["A new km costs", "times a converted km", [1, 2, 3, 4, 5, 6, 7, 8], 3]],
                       lambda ratio, _: 18900 / 9040 / (.6 + .4 * ratio), lambda ratio, _, v: f"About {v:.1f} million EUR per converted km and {v * ratio:.1f} per new km",
                       "The ratio is my free choice, not a published number. The total stays at 18.9 billion EUR for 9,040 km."),
    "wilhelmshaven": table("thousand t of hydrogen per year", [["Ammonia", "million t per year", [.2, .6, 1, 1.4, 1.8, 2.2, 2.6], 6], ["Hydrogen that arrives", "%", [60, 65, 70, 76, 80, 85, 90, 95, 100], 3]],
                           lambda nh3, share: nh3 * 1000 * AMMONIA * share / 100, lambda nh3, share, v: f"About {v:.0f},000 t of hydrogen per year", "76 % fits the numbers that Uniper publishes."),
    "puglia": table("thousand t of hydrogen per year", [["Hours at full load", "per year", list(range(1000, 8001, 500)), 13], ["Electricity need", "kWh/kg", [48, 50, 53, 56, 60], 2]],
                    lambda hours, need: 160 * hours / need / 1000, lambda hours, need, v: f"About {v:.1f} thousand t, or {v / .0899:.0f} million m³ per year", "For 160 MW in total. The plan is about 250 million m³ per year."),
    "lombardy": table("kg of hydrogen per day", [["Hydrogen per train and day", "kg", TRAIN_KG, 2], ["Trains", "", [1, 4, 7, 10, 14], 4]],
                      lambda kg, trains: kg * trains, lambda kg, trains, v: f"{v:,.0f} kg per day. The Iseo plant can make 1,150." + (" That is enough." if v <= 1150 else " More is needed."),
                      "The hydrogen per train is my free choice, not a published number."),
}

# what really ran on 30 and 31 December 2026, see CHECKS.md
SOFTWARE_USE = [
    ("Python", "Runs all 14 projects and builds this website, the sliders and the tests."),
    ("GAMS", "Solved 10 of the 14 projects again on 31 December, the sums of the case studies and 2 of the original 5 new models."),
    ("CPLEX, HiGHS and CBC", "Solved the same 8 linear and mixed-integer models, and 2 of the new ones. The lowest cost was the same each time."),
    ("SoPlex and IPOPT", "Solved 6 of the 8 and the 2 new ones again, with the same result."),
    ("CONOPT", "Solved the 2 nonlinear models 6 of the linear ones and 2 of the new ones."),
    ("SCIP", "Solved the hourly plan of the PEM plant, which has on and off decisions."),
    ("Octave", "Ran the MATLAB code of the case studies, of 3 new models, the hydrogen vessel and the iron model."),
    ("MATLAB", "Not part of this check. MATLAB results in the projects come from earlier runs."),
    ("JavaScript, SVG and CSS", "Draw the moving pictures, sliders and search on this page, without a framework."),
    ("Playwright", "Opens the pages at phone and laptop size and looks for errors and content that is too wide."),
]


# The size of the projects side by side: name, anchor, planned hydrogen in t per year, stage, where the number comes from.
# The core grid moves hydrogen and makes none, so it is not in the list.
IRON = 3 * 2.016 / (2 * 55.845)  # t of hydrogen per t of iron, from Fe2O3 + 3 H2
POWER = 53.2  # kWh per kg, best load of my alkaline plant model
SIZES = [
    ("Ammonia for Wilhelmshaven", "wilhelmshaven", 350_000, "early engineering", "published plan, hydrogen from imported ammonia"),
    ("Lingen", "lingen", 5.6 * 8760, "first hydrogen in 2026, value at full load all year", "5.6 t per hour for all 8,760 hours, so an upper limit"),
    ("Puglia", "puglia", 250e6 * 0.0899 / 1000, "in planning", "250 million m³ with 0.0899 kg per m³"),
    ("Salzgitter", "salcos", 9_000, "start planned for 2027", "published plan for the 100 MW electrolyzer"),
    ("TH2ICINO", "lombardy", 500, "feasibility study done", "published goal"),
]


def sizes():
    """Rows for the comparison: hydrogen in t, electricity in TWh and iron in t, all per year."""
    return [(name, anchor, t, t * POWER / 1e6, t / IRON, stage, source) for name, anchor, t, stage, source in SIZES]
