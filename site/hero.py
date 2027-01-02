"""The slides at the top of the home page: one strong line, one result, a moving chart and a link for each project.

The numbers of the company, Germany and metal hydride studies come from their data files. The others are written here,
and tests/test_portfolio.py checks that each of them stands in the published result of the same project.
"""

import html
import json
from pathlib import Path

import batch
import hero_pa
import bubbles
from companies import companies
from companies2 import companies2
from companies3 import companies3
from companies4 import companies4
from companies5 import companies5
from companies6 import companies6
from companies7 import companies7
from companies8 import companies8
from germany import germany
from hero_words import SLIDES as SLIDES_IN
from hero_words import UI
from thermo import thermo

GIT = "https://github.com/errajat060/"
WEB = "https://errajat060.github.io/"
SECONDS = 8
SETS = {
    i: s for s in (companies, companies2, companies3, companies4, companies5, companies6, companies7, companies8, germany, thermo) for i in s.IDS
}
SITES = json.loads(
    (
        Path(__file__).parent.parent
        / "studies"
        / "p26-p30"
        / "data"
        / "p26_p30_results_python.json"
    ).read_text(encoding="utf-8")
)


def own(i, pick=None):
    """Chart rows of a study of a set: label, value, decimals, unit."""
    return [
        tuple(r[:4])
        for k, r in enumerate(SETS[i].bars(i, "en"))
        if pick is None or k in pick
    ]


# key of the project, topic, line, result (with the limit of the model), key figure with unit, title of the chart, rows, best row, drawing
SLIDES = [
    (
        "electrolyzer-day-ahead-market-2025",
        "Flexible electrolyzer",
        "Make hydrogen when power is cheap",
        "A tank and a larger electrolyzer cut the cost by 6.4 %. My model knows all German prices of 2025 in advance.",
        (5.84, 2, "EUR/kg"),
        "Cost of hydrogen, EUR/kg",
        [
            ("No tank", 6.24, 2, ""),
            ("Best tank", 5.84, 2, ""),
            ("Sold at any time", 5.60, 2, ""),
        ],
        1,
        "electrolyzer-day-ahead-market-2025",
    ),
    (
        "P35",
        "Storage in Germany",
        "Six hours of storage do most of the work",
        "A small store lets the electrolyzer wait for cheap hours. The cost of the store itself is not included.",
        (own("P35")[1][1], 2, "EUR/kg"),
        "Electricity cost, EUR/kg, by size of the store",
        own("P35", (0, 1, 3)),
        1,
        "electrolyzer-day-ahead-market-2025",
    ),
    (
        "study-cavern",
        "Salt cavern",
        "Let a salt cavern wait for cheap power",
        "A cavern for two weeks of use lowers the electricity cost, with an electrolyzer twice as large as the need. The price leaves out the cavern and the larger electrolyzer.",
        (2.94, 2, "EUR/kg"),
        "Electricity cost, EUR/kg",
        [("No cavern", 4.75, 2, ""), ("Two weeks", 2.94, 2, "")],
        1,
        "study-cavern",
    ),
    (
        "study-wind",
        "Offshore wind",
        "Turn stranded wind into hydrogen",
        "When the cable is full, an electrolyzer of 100 MW uses 52 % of the wind power that would be lost. My model has no costs.",
        (7600, 0, "t per year"),
        "Lost wind power that is used",
        [("100 MW", 52, 0, " %"), ("200 MW", 100, 0, " %")],
        0,
        "study-wind",
    ),
    (
        "offshore-wind-hydrogen-water",
        "Hydrogen at sea",
        "Make hydrogen at sea, and its water too",
        "Cleaning seawater takes only about 0.1 % of the power that the electrolyzer uses. The example covers four hours.",
        (320, 0, "kg in four hours"),
        "Hydrogen in four hours",
        [
            ("Small water unit", 280, 0, " kg"),
            ("With a tank", 300, 0, " kg"),
            ("Full size", 320, 0, " kg"),
        ],
        2,
        "offshore-wind-hydrogen-water",
    ),
    (
        "hydrogen-pipeline-vs-onsite-germany",
        "Pipeline or on site",
        "Make it where the wind blows, then pipe it",
        "For a user in south-west Germany the pipeline route is far cheaper, with wind and solar power only.",
        (5.49, 2, "EUR/kg"),
        "Cost of hydrogen, EUR/kg",
        [
            ("Made on site", 9.40, 2, ""),
            ("On site, cavern", 6.30, 2, ""),
            ("By pipeline", 5.49, 2, ""),
        ],
        2,
        "hydrogen-pipeline-vs-onsite-germany",
    ),
    (
        "C04",
        "Pipeline through Italy",
        "Move hydrogen 1,900 km for cents",
        "At 2 million t per year, transport through Italy costs about 15 cents per kg. My model is one straight pipe that is full all year.",
        (own("C04")[1][1], 2, "EUR/kg"),
        "Transport, EUR/kg, by million t per year",
        own("C04"),
        1,
        None,
    ),
    (
        "C15",
        "Solar hydrogen in Puglia",
        "Solar hydrogen needs more than the sun",
        "With extra renewable power from the grid, the plant stands still less often and hydrogen gets cheaper.",
        (own("C15")[4][1], 1, "EUR/kg"),
        "EUR/kg, by MW of panels per MW of electrolyzers",
        own("C15"),
        4,
        None,
    ),
    (
        "C05",
        "Surplus power in Italy",
        "Free power is not enough. Keep it running",
        "Made only from surplus power, hydrogen stays expensive. 3,000 more hours of grid power bring the cost down.",
        (own("C05")[2][1], 1, "EUR/kg"),
        "Cost of hydrogen, EUR/kg",
        own("C05"),
        2,
        None,
    ),
    (
        "C14",
        "Italian power grid",
        "Put electrolyzers where power gets stuck",
        "South of a full power line they can run on power that nobody else can use, once wind and solar power have grown.",
        (own("C14")[1][1], 0, "full hours per year"),
        "Full hours per year, by growth of wind and solar power",
        own("C14", (1, 2, 3, 4)),
        0,
        "study-wind",
    ),
    (
        "P29",
        "Five sites compared",
        "Southern Italy makes it for less",
        "Of five example sites it has the lowest power cost, because I assume a solar share of 70 % there.",
        (SITES["P29"]["eur_per_kg_power"], 2, "EUR/kg"),
        "Cost of power, EUR/kg",
        [
            (n, SITES[i]["eur_per_kg_power"], 2, "")
            for i, n in (
                ("P29", "Southern Italy"),
                ("P26", "Lausitz"),
                ("P28", "Cavern corridor"),
                ("P27", "Ruhr area"),
                ("P30", "Northern Italy"),
            )
        ],
        0,
        None,
    ),
    (
        "C01",
        "Wind power for industry",
        "Bridge the calm days with a store",
        "With a 600 MW wind farm, a 300 MW plant needs enough hydrogen in store for about 6 days. The order of the windy hours is made up.",
        (own("C01")[3][1], 0, "t in store"),
        "Store needed, by size of the wind farm",
        own("C01"),
        3,
        None,
    ),
    (
        "C12",
        "Hydrogen forklifts",
        "A small buffer shrinks the plant",
        "For a fleet of more than 230 vehicles, a buffer of 100 kg cuts the peak load by more than half.",
        (own("C12")[2][1], 1, "MW instead of 2.4"),
        "Smallest plant, by size of the buffer",
        own("C12"),
        2,
        None,
    ),
    (
        "study-soec",
        "Solid oxide or PEM",
        "Run hot, and use less power",
        "At 5,000 hours per year the solid oxide type has a lower energy cost than PEM. I assumed the electricity need of both, and stack prices are not included.",
        (2.81, 2, "EUR/kg"),
        "Energy cost at 5,000 hours, EUR/kg",
        [("PEM", 3.26, 2, ""), ("Solid oxide", 2.81, 2, "")],
        1,
        "study-soec",
    ),
    (
        "alkaline-electrolysis-plant-balance",
        "Alkaline plant",
        "Find the load that wastes the least",
        "A small alkaline plant works best at 53 % load. Below that it needs a heater to stay warm.",
        (53.2, 1, "kWh/kg"),
        "Electricity, kWh per kg",
        [("Full load", 58.9, 1, ""), ("53 % load", 53.2, 1, "")],
        1,
        "alkaline-electrolysis-plant-balance",
    ),
    (
        "high-pressure-aem-stack-design",
        "AEM stack",
        "High pressure is not free",
        "More pressure in the stack pushes hydrogen through the membrane. Low pressure and a compressor cost less in my model.",
        (4.71, 2, "EUR/kg"),
        "Delivered at 350 bar, EUR/kg",
        [("Stack at 35 bar", 6.40, 2, ""), ("Stack at 1.5 bar", 4.71, 2, "")],
        1,
        "high-pressure-aem-stack-design",
    ),
    (
        "P34",
        "Stack wear",
        "Count the wear before you bid",
        "A plant that includes stack wear in its bids runs fewer hours and earns more. My plan knows all prices of 2025 in advance.",
        (SETS["P34"].N["gain"][0], 1, "% more earned"),
        "Highest useful bid, EUR/MWh",
        [
            ("Wear ignored", SETS["P34"].N["bid0"][0], 1, ""),
            ("Wear counted", SETS["P34"].N["bid"][0], 1, ""),
        ],
        1,
        None,
    ),
    (
        "electrolyzer-waste-heat-district-energy",
        "Waste heat",
        "Heat homes while you make hydrogen",
        "A heat pump lifts the waste heat of the electrolyzer into the heating network. The operating cost of the example falls by 21 %.",
        (21, 0, "% lower cost"),
        "Operating cost of four hours, EUR",
        [("No heat pump", 1272, 0, ""), ("With heat pump", 1003, 0, "")],
        1,
        "electrolyzer-waste-heat-district-energy",
    ),
    (
        "metal-hydride-compressor-screening",
        "Metal hydrides",
        "Compress hydrogen with heat, not pistons",
        "On paper, heat at 100 °C lifts hydrogen from 10 to 122 bar. It only makes sense with heat that is otherwise wasted.",
        (122, 0, "bar"),
        "Outlet pressure, by temperature of the heat",
        [
            ("80 °C", 61, 0, " bar"),
            ("100 °C", 122, 0, " bar"),
            ("150 °C", 261, 0, " bar"),
        ],
        1,
        "metal-hydride-compressor-screening",
    ),
    (
        "TC-03",
        "Hydrogen tank",
        "Store hydrogen at room temperature",
        "A metal hydride fills quickly and needs no heater. Emptying it is slow, and graphite helps. I calculated this and did not build a tank.",
        (own("TC-03")[0][1], 0, "minutes to fill"),
        "Minutes to fill or empty a layer of 10 mm",
        own("TC-03"),
        0,
        None,
    ),
    (
        "study-hydrogen-compression-staging",
        "Compression",
        "Cool it in stages, and save power",
        "From 30 to 350 bar, three cooled stages need less electricity than one. Real hydrogen needs more than this ideal gas.",
        (1.27, 2, "kWh/kg"),
        "Electricity, kWh per kg",
        [
            ("One stage", 1.64, 2, ""),
            ("Three stages", 1.27, 2, ""),
            ("Six stages", 1.20, 2, ""),
        ],
        1,
        "study-hydrogen-compression-staging",
    ),
    (
        "study-battery-vs-hydrogen-storage",
        "Battery or hydrogen",
        "Store power for a day, and hydrogen wins",
        "For two hours a battery is much cheaper. For 24 hours hydrogen costs less, with my example costs.",
        (0.36, 2, "EUR/kWh"),
        "Storing for 24 hours, EUR/kWh",
        [("Battery", 0.67, 2, ""), ("Hydrogen", 0.36, 2, "")],
        1,
        "study-battery-vs-hydrogen-storage",
    ),
    (
        "solar-hydrogen-microgrid-sizing",
        "Solar island grid",
        "Carry the noon sun into the night",
        "Hydrogen can power an island after dark, but only 36 % of the electricity comes back. So the solar plant must be large.",
        (31.2, 1, "kW of solar panels"),
        "Size of the parts, kW",
        [
            ("Solar panels", 31.2, 1, ""),
            ("Electrolyzer", 18.4, 1, ""),
            ("Fuel cell", 6.0, 1, ""),
        ],
        0,
        "solar-hydrogen-microgrid-sizing",
    ),
    (
        "hydrogen-dri-steel-balance",
        "Iron from hydrogen",
        "Make iron, and leave water behind",
        "Hydrogen takes the oxygen out of iron ore. The more of it reacts, the less electricity one batch needs.",
        (5.0, 1, "kWh per kg of iron"),
        "kWh per batch, by share of hydrogen that reacts",
        [("50 %", 3905, 0, ""), ("70 %", 2980, 0, ""), ("90 %", 2466, 0, "")],
        1,
        "hydrogen-dri-steel-balance",
    ),
    (
        "italy-h2-valley-rail-refueling-opt",
        "Trains and buses",
        "A larger tank makes train fuel cheaper",
        "With a tank of 150 kg the station makes more of its hydrogen in good hours. All data of this example are invented.",
        (771, 0, "EUR per day"),
        "Operating cost of one day, EUR",
        [("50 kg tank", 1333, 0, ""), ("150 kg tank", 771, 0, "")],
        1,
        "italy-h2-valley-rail-refueling-opt",
    ),
    (
        "co2-price-investment-gams",
        "Power plants",
        "Price the CO₂, and lignite disappears",
        "At 80 EUR per t of CO₂ my example system builds no lignite plants, and its emissions fall by 96 %.",
        (96, 0, "% less CO₂"),
        "Lignite plants that are built, MW",
        [("0 EUR/t", 1335, 0, ""), ("80 EUR/t", 0, 0, "")],
        1,
        "co2-price-investment-gams",
    ),
    (
        "C16",
        "Hydrogen cavern",
        "A small store beats the big cavern",
        "A store for 3 days saves a hydrogen plant 70 million EUR of power costs per year. A cavern for 230 GWh saves hardly more. My model knows all prices of 2025 in advance.",
        (SETS["C16"].N["s3"][0], 0, "million EUR per year"),
        "EUR per year that each kg of storage earns",
        own("C16", (1, 2, 4, 5)),
        0,
        "study-cavern",
    ),
    (
        "C17",
        "German hydrogen network",
        "Same fee for all, so use it often",
        "All users of the German core network pay the same fee. One kg costs 0.98 EUR at 2,000 full hours per year, and only 0.33 EUR at 6,000 hours.",
        (own("C17")[1][1], 2, "EUR/kg"),
        "Entry and exit, EUR/kg, by full hours per year",
        own("C17", (0, 1, 2, 4)),
        1,
        "case-core-grid",
    ),
    (
        "C18",
        "Wind power and steam",
        "Turn surplus wind into steam",
        "A contract for 200 MW of wind power covers 62 % of a steady need of 100 MW in the same hour. An electric boiler can use the surplus. My wind data is from land, not from the sea.",
        (own("C18")[2][1], 0, "% covered in the same hour"),
        "Share of the need, by size of the contract",
        own("C18", (0, 2, 3, 4)),
        1,
        None,
    ),
    (
        "C19",
        "Hydrogen in town gas",
        "Summer sun, but homes heat in winter",
        "At a limit of 20 % by volume, about 5,800 homes must share the solar hydrogen of one site in Sardinia. How much gas a home uses is my assumption.",
        (SETS["C19"].N["n20"][0], 0, "homes needed"),
        "Homes that are needed, by limit for the mix",
        own("C19"),
        0,
        None,
    ),
    (
        "C20",
        "Gas turbine",
        "Hydrogen makes the turbine wait",
        "At the prices of 2025 the turbine runs about 5,900 hours with natural gas. With half the volume as hydrogen at 4 EUR/kg it runs only 2,200.",
        (SETS["C20"].N["h4"][0], 0, "hours per year"),
        "Hours in operation in 2025, by price of hydrogen",
        own("C20", (0, 1, 2, 3)),
        3,
        None,
    ),
    (
        "C21",
        "Electrolyzer and reformer",
        "Cheap power needs a fast partner",
        "Next to a gas reformer that changes only 1 % per hour, an electrolyzer saves 0.7 instead of 2.9 million EUR per year. My model knows all prices in advance.",
        (own("C21")[0][1], 1, "million EUR per year"),
        "Million EUR saved, by change of the reformer",
        own("C21"),
        0,
        "electrolyzer-day-ahead-market-2025",
    ),
    (
        "C22",
        "Factory power plant",
        "Burn only hydrogen? Watch the price",
        "At 2 EUR/kg a heat and power plant that burns only hydrogen pays in 4,254 hours of 2025. At 3 EUR/kg only 133 hours are left.",
        (own("C22")[1][1], 0, "hours per year"),
        "Hours in which the plant pays, by price of hydrogen",
        own("C22"),
        1,
        None,
    ),
    (
        "C23",
        "Hydrogen from ammonia",
        "Splitting ammonia eats hydrogen",
        "Splitting ammonia takes heat. If hydrogen is burned for it, at least 20 % is lost. Heat losses take even more, and I assumed their size.",
        (own("C23")[1][1], 1, "t left per day"),
        "Hydrogen from 28 t of ammonia, t per day",
        own("C23"),
        1,
        None,
    ),
    (
        "C24",
        "Refinery in Italy",
        "Wind and sun need a store to be steady",
        "Without a store, wind and solar power cover 61 % of the hydrogen that a refinery needs in every hour. A store for 1 day raises this to 83 %. My model has no costs.",
        (own("C24")[2][1], 0, "% covered"),
        "Share of the need, by size of the store",
        own("C24"),
        2,
        None,
    ),
    (
        "C25",
        "Long pipelines",
        "Fewer stations need more power",
        "With 200 km between the compressor stations instead of 100 km, a long pipeline needs 20 % more power. My model leaves out the building costs.",
        (own("C25")[3][1], 0, "MW per 1,000 km"),
        "Compressors, MW per 1,000 km, by distance",
        own("C25"),
        3,
        None,
    ),
]


def address(key, live, code="en"):
    """Where the button of a slide leads, and whether that page is in the language of the slide. It is the page of the study, its card on the English page, the page of the project or its code."""
    base = "" if code == "en" else "../"
    if key in SETS:
        return batch.url(SETS[key].SLUG, code, base) + "#" + key.lower(), True
    if key in batch.IDS:
        return batch.url(batch.SLUG[key], code, base), True
    if key.startswith("study-"):
        return f"{base}#{key}", code == "en"
    if live[key]:
        return batch.url(WEB + key, code, ""), True
    return GIT + key, code == "en"


def in_language(item, code):
    """The slide with its words in another language. The numbers stay the same."""
    if code == "en":
        return item
    key, _, _, _, (value, digits, _), _, rows, best, scene = item
    topic, line, text, unit, title, labels = SLIDES_IN[code][key]
    if labels is None:
        names = [r[0] for r in SETS[key].bars(key, "en")]
        translated = SETS[key].bars(key, code)
        labels = [translated[names.index(r[0])][0] for r in rows]
    return key, topic, line, text, (value, digits, unit), title, [(name, *r[1:]) for name, r in zip(labels, rows, strict=True)], best, scene


def slide(n, item, live, code="en"):
    key, topic, line, text, (value, digits, unit), title, rows, best, scene = in_language(item, code)
    words = UI[code]
    link, same = address(key, live, code)
    other = "" if same else ' hreflang="en"'
    folder = "scenes/" if code == "en" else f"../scenes/{code}/"
    top = max(r[1] for r in rows)
    bars = "".join(
        f'<li{" class=b" if k == best else ""}><span>{html.escape(r[0])}</span><i><u style="--w:{r[1] / top * 100:.1f}%"></u></i><b>{batch.num(r[1], code, r[2])}{html.escape(r[3])}</b></li>'
        for k, r in enumerate(rows)
    )
    shot = f'<img data-src="{folder}{scene}.svg" width="320" height="180" alt="" decoding="async">' if scene else ""
    tag = "h1" if n == 0 and code != "pa" else "h2"  # the Punjabi page has its own heading above the slides
    return (
        f'<li class="sl-hs{" on" if n == 0 else ""}" role="group" aria-roledescription="slide" aria-label="{n + 1} / {len(SLIDES)}"><div class="sl-ht"><p class="sl-hp">{html.escape(topic)}</p><{tag} class="sl-hl">{html.escape(line)}</{tag}>'
        f'<p class="lead">{html.escape(text)}</p><a class="sl-ho" href="{html.escape(link, quote=True)}"{other}>{words["open"]}{"" if same else words["english"]}<span class="sl-vh">: {html.escape(topic)}</span><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a></div>'
        f'<div class="sl-hc{"" if scene else " sl-big"}">{shot}<p class="sl-hk"><b data-v="{value:.{digits}f}" data-d="{digits}">{batch.num(value, code, digits)}</b> {html.escape(unit)}</p><p class="sl-hn">{html.escape(title)}</p><ul>{bars}</ul></div></li>'
    )


CSS = """<style>
#top{overflow-x:clip}
.sl-hx{position:relative;padding:4px 0 0}
.sl-hx ul{list-style:none;margin:0;padding:0}
.sl-hv{display:grid}
.sl-hs{grid-area:1/1;display:grid;grid-template-columns:minmax(0,1.35fr) minmax(300px,.9fr);gap:28px 56px;align-items:center;visibility:hidden;opacity:0;transition:opacity .35s,visibility .35s}
.sl-hs.on{visibility:visible;opacity:1}
.sl-hp{display:inline-block;margin:0 0 14px;padding:5px 13px;border:1px solid rgba(153,246,228,.45);border-radius:999px;color:#99F6E4;font-size:14px;font-weight:650}
.top .sl-hl{margin:0 0 0 -.03em;max-width:none;color:#F8FAFC;font-size:clamp(42px,5.9vw,88px);line-height:1;letter-spacing:-.05em;font-weight:700;text-wrap:balance}
.sl-hs .lead{color:#E2E8F0;margin-top:20px;max-width:36em;font-size:clamp(18px,1.5vw,21px)}
.sl-ho{display:inline-flex;align-items:center;gap:10px;min-height:48px;margin-top:22px;padding:0 21px;border-radius:24px;background:#5EEAD4;color:#06251F;font-weight:700;text-decoration:none}
.sl-ho:hover{background:#99F6E4}
.sl-ho:focus-visible,.sl-hq [data-a]:focus-visible{outline:3px solid #67E8F9;outline-offset:3px}
.sl-hc{padding:18px 20px 20px;border:1px solid rgba(148,163,184,.3);border-radius:24px;background:rgba(8,15,30,.62);color:#E2E8F0}
.sl-hc img{display:block;width:100%;height:auto;aspect-ratio:16/9;margin-bottom:14px;border-radius:14px;color-scheme:dark;background:#0B1222}
.sl-hk{font-size:18px;color:#CBD5E1}.sl-hk b{font-size:clamp(34px,3.3vw,48px);line-height:1.05;letter-spacing:-.03em;color:#5EEAD4;font-variant-numeric:tabular-nums}
.sl-hn{margin-top:8px;color:#B6C5D6;font-size:14px}
.sl-hc ul{margin-top:8px}
.sl-hc li{display:grid;grid-template-columns:minmax(92px,34%) 1fr auto;gap:10px;align-items:center;margin-top:7px;font-size:14px}
.sl-hc li span{min-width:0;hyphens:auto;overflow-wrap:anywhere;line-height:1.3}
.sl-hc i{display:block;height:11px;border-radius:6px;background:rgba(148,163,184,.18);overflow:hidden}
.sl-hc u{display:block;width:var(--w);height:100%;border-radius:6px;background:#64748B;transform-origin:left}
.sl-hc .b u{background:linear-gradient(90deg,#14B8A6,#5EEAD4)}.sl-hc li b{font-variant-numeric:tabular-nums}.sl-hc .b{color:#fff;font-weight:650}
.sl-hc.sl-big{padding:28px 26px}.sl-hc.sl-big li{margin-top:15px;font-size:16px}.sl-hc.sl-big i{height:17px;border-radius:9px}.sl-hc.sl-big u{border-radius:9px}
.sl-hq{display:flex;align-items:center;gap:8px;margin-top:24px}
.sl-hq[hidden]{display:none}
.sl-hq [data-a]{display:grid;place-items:center;width:46px;height:46px;padding:0;border:1px solid rgba(203,213,225,.4);border-radius:50%;background:rgba(255,255,255,.08);color:#F8FAFC;cursor:pointer}
.sl-hq [data-a]:hover{background:rgba(255,255,255,.18);border-color:#67E8F9}
.sl-hq .sl-pl{display:none}.sl-hx.sl-still .sl-pl{display:block}.sl-hx.sl-still .sl-pa{display:none}
.sl-hq output{margin-left:6px;color:#CBD5E1;font-size:15px;font-variant-numeric:tabular-nums;white-space:nowrap}
.sl-hb{flex:1;max-width:260px;height:4px;margin-left:8px;border-radius:2px;background:rgba(203,213,225,.22);overflow:hidden}
.sl-hb i{display:block;height:100%;background:#5EEAD4;transform-origin:left;transform:scaleX(0)}
@keyframes sl-hgrow{from{transform:scaleX(0)}}@keyframes sl-hup{from{opacity:0;transform:translateY(22px)}}@keyframes sl-hrun{to{transform:scaleX(1)}}
.sl-hs.sl-go .sl-hl{animation:sl-hup .6s cubic-bezier(.2,.8,.2,1) backwards}.sl-hs.sl-go .lead{animation:sl-hup .6s .1s cubic-bezier(.2,.8,.2,1) backwards}.sl-hs.sl-go .sl-hc{animation:sl-hup .6s .15s cubic-bezier(.2,.8,.2,1) backwards}
.sl-hs.sl-go .sl-hc u{animation:sl-hgrow .9s .35s cubic-bezier(.2,.8,.2,1) backwards}.sl-hs.sl-go .sl-hc li+li u{animation-delay:.5s}.sl-hs.sl-go .sl-hc li+li+li u{animation-delay:.65s}
.sl-hx.sl-run .sl-hb i{animation:sl-hrun @SECs linear forwards}.sl-hx.sl-hold .sl-hb i{animation-play-state:paused}
.sl-vh{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
@media(max-width:900px){.sl-hs{grid-template-columns:minmax(0,1fr);align-content:start;gap:22px}.top .sl-hl{font-size:clamp(38px,8.6vw,70px)}.sl-hc{max-width:560px;width:100%;box-sizing:border-box}}
@media(max-width:600px){.top .sl-hl{font-size:clamp(34px,10.6vw,52px)}.sl-hs .lead{margin-top:14px;font-size:17px;line-height:1.45}.sl-ho{margin-top:16px}.sl-hc,.sl-hc.sl-big{padding:14px 16px 16px;border-radius:20px}.sl-hc img{display:none}.sl-hc.sl-big li{margin-top:9px;font-size:14px}.sl-hc.sl-big i{height:12px}}
@media(prefers-reduced-motion:reduce){.sl-hs,.sl-hs.sl-go *{animation:none!important;transition:none!important}}
@media print{.sl-hq{display:none!important}}
</style>"""

# The order is shuffled at every visit, also the first slide. The slides run by themselves, also under the mouse. They stop while a part has the keyboard focus, when they are
# off the screen and after the pause button. Nobody who asked for less motion gets moving slides.
JS = """<script>(()=>{const x=document.getElementById('sl-hx'),S=[...x.querySelectorAll('.sl-hs')],q=x.querySelector('.sl-hq'),o=x.querySelector('output'),bar=x.querySelector('.sl-hb i'),less=matchMedia('(prefers-reduced-motion:reduce)').matches,N=S.length;
const R=S.map((_,i)=>i);for(let i=N-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[R[i],R[j]]=[R[j],R[i]]}
let k=0,play=!less,focus=false,seen=true,left=@SEC000,since=0,timer=0,count=0;
const load=s=>{const m=s.querySelector('img[data-src]');if(m&&getComputedStyle(m).display!='none'){m.src=m.dataset.src;m.removeAttribute('data-src')}};
function roll(s){const b=s.querySelector('.sl-hk b'),v=+b.dataset.v,d=+b.dataset.d,f=new Intl.NumberFormat('@NUMBERS',{minimumFractionDigits:d,maximumFractionDigits:d}),t0=performance.now();cancelAnimationFrame(count);if(less){b.textContent=f.format(v);return}
(function t(n){const p=Math.min(1,Math.max(0,(n-t0)/1100));b.textContent=f.format(v*(1-(1-p)**3));if(p<1)count=requestAnimationFrame(t)})(t0)}
const hold=()=>focus||!seen||document.hidden;
function tick(){clearTimeout(timer);x.classList.toggle('sl-hold',hold());if(!play||hold())return;since=performance.now();timer=setTimeout(()=>show(k+1),left)}
function rest(){if(since){left=Math.max(900,left-(performance.now()-since));since=0}tick()}
function show(n){const a=x.querySelector('.sl-hs.on'),b=a.querySelector('.sl-hk b');cancelAnimationFrame(count);b.textContent=new Intl.NumberFormat('@NUMBERS',{minimumFractionDigits:+b.dataset.d,maximumFractionDigits:+b.dataset.d}).format(b.dataset.v);a.classList.remove('on','sl-go');
k=(n%N+N)%N;const s=S[R[k]];load(s);load(S[R[(k+1)%N]]);s.classList.add('on','sl-go');roll(s);o.textContent=(k+1)+' / '+N;left=@SEC000;since=0;x.classList.remove('sl-run');void bar.offsetWidth;x.classList.toggle('sl-run',play);tick()}
function set(p){play=p;x.classList.toggle('sl-still',!p);x.querySelector('.sl-hv').setAttribute('aria-live',p?'off':'polite');const b=q.querySelector('[data-a=p]');b.setAttribute('aria-label',p?'@STOP':'@START');b.title=b.getAttribute('aria-label');if(p)show(k+1);else{clearTimeout(timer);x.classList.remove('sl-run')}}
q.hidden=false;q.onclick=e=>{const b=e.target.closest('[data-a]');if(!b)return;const a=b.dataset.a;a=='p'?set(!play):show(k+(a=='n'?1:-1))};
x.addEventListener('focusin',e=>{focus=e.target.matches(':focus-visible');rest()});x.addEventListener('focusout',()=>{focus=false;rest()});document.addEventListener('visibilitychange',rest);
new IntersectionObserver(r=>{seen=r[r.length-1].isIntersecting;rest()},{threshold:.25}).observe(x);
let X=0,Y=0;x.addEventListener('touchstart',e=>{X=e.touches[0].clientX;Y=e.touches[0].clientY},{passive:true});x.addEventListener('touchend',e=>{const d=e.changedTouches[0].clientX-X;if(Math.abs(d)>50&&Math.abs(d)>1.5*Math.abs(e.changedTouches[0].clientY-Y))show(k+(d<0?1:-1))},{passive:true});
x.classList.toggle('sl-still',!play);if(less){const b=q.querySelector('[data-a=p]');b.hidden=true}show(0)})()</script>"""


def hero(live, code="en"):
    """live: key of each project and whether it has its own website."""
    words = UI[code]
    # Numbers on the German and Italian pages look like 1 435 and 5,84. The browser writes them this way in French.
    script = JS.replace("@SEC", str(SECONDS)).replace("@NUMBERS", "en-GB" if code in ("en", "pa") else "fr-FR").replace("@STOP", words["stop"]).replace("@START", words["start"])
    sign = '<svg{} width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{}"/></svg>'
    return (
        CSS.replace("@SEC", str(SECONDS))
        + (hero_pa.CSS if code == "pa" else "")
        + '<section class="sl-hx" id="sl-hx" aria-roledescription="carousel" aria-label="' + words["results"] + '"><ul class="sl-hv" role="presentation" aria-live="off">'
        + "".join(slide(n, s, live, code) for n, s in enumerate(SLIDES))
        + '</ul><div class="sl-hq" hidden><button type="button" data-a="b" aria-label="' + words["back"] + '" title="' + words["back"] + '">'
        + sign.format("", "M15 5l-7 7 7 7")
        + '</button><button type="button" data-a="p" aria-label="' + words["stop"] + '" title="' + words["stop"] + '">'
        + sign.format(' class="sl-pa"', "M9 5v14M15 5v14")
        + sign.format(' class="sl-pl"', "M8 5l11 7-11 7Z")
        + '</button><button type="button" data-a="n" aria-label="' + words["next"] + '" title="' + words["next"] + '">'
        + sign.format("", "M9 5l7 7-7 7")
        + '</button><output></output><span class="sl-hb" aria-hidden="true"><i></i></span>' + (bubbles.button(code) if code != "pa" else "") + '</div></section>'
        + script
    )
