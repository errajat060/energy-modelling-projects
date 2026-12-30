"""Builds docs/index.html, the home page of all projects. Run: python site/build.py"""

import base64
import csv
import html
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
GIT = "https://github.com/errajat060/"
WEB = "https://errajat060.github.io/"
# topic, question, answer, repository, has a live page, has a paper
PROJECTS = [
    ("make", "What is a flexible electrolyzer worth on the German power market?", "The hydrogen cost falls from 6.24 to 5.84 EUR/kg at the prices of 2025.", "electrolyzer-day-ahead-market-2025", 1, 1),
    ("make", "Does high pressure in an AEM stack make hydrogen cheaper?", "Not in this model: 6.40 EUR/kg at 35 bar, 4.71 at 1.5 bar.", "high-pressure-aem-stack-design", 1, 1),
    ("make", "At which load does an alkaline electrolysis plant work best?", "At 53 % load, with 53.2 kWh/kg including the heater.", "alkaline-electrolysis-plant-balance", 1, 1),
    ("make", "How does a PEM electrolyzer behave, from the cell to the whole plant?", "Cell, stack and plant over time in Python and MATLAB, planned hour by hour.", "pem-electrolyzer-model", 0, 0),
    ("make", "Can an offshore wind plant make hydrogen and its own water?", "Yes, 320 kg in four example hours. The size of the desalination unit matters, its energy hardly does.", "offshore-wind-hydrogen-water", 0, 1),
    ("move", "Hydrogen by pipeline or made on site in Germany?", "5.49 against 9.40 EUR/kg with wind and solar power only.", "hydrogen-pipeline-vs-onsite-germany", 1, 1),
    ("move", "Can waste heat compress hydrogen without moving parts?", "On paper from 10 to 122 bar with heat at 100 °C.", "metal-hydride-compressor-screening", 1, 1),
    ("move", "Why does a hydrogen vessel get hot when it is filled?", "From 300 to 385 K at 350 bar, or 396 K with real gas properties.", "compressed-hydrogen-bunkering", 0, 1),
    ("use", "How much electricity does iron from hydrogen need?", "About 5 kWh per kg of iron if 70 % of the hydrogen reacts.", "hydrogen-dri-steel-balance", 0, 1),
    ("use", "Can the waste heat of an electrolyzer warm homes?", "In the example a heat pump lowers the operating cost by 21 %.", "electrolyzer-waste-heat-district-energy", 0, 1),
    ("use", "What does hydrogen for trains and buses cost for one day?", "771 EUR of operating cost for 349 kg, with invented data.", "italy-h2-valley-rail-refueling-opt", 0, 0),
    ("power", "What does it cost to avoid the worst case when demand is unknown?", "3.2 % more on average lowers the worst case by 3.7 %.", "risk-averse-investment-planner-gams", 0, 0),
    ("power", "Which power plants are built when CO2 gets a price?", "From 0 to 80 EUR/t, lignite disappears and emissions fall by 96 % (own example data).", "co2-price-investment-gams", 0, 0),
    ("power", "How big must a solar and hydrogen island grid be?", "31 kW of solar panels for a peak of 6 kW.", "solar-hydrogen-microgrid-sizing", 0, 1),
]
TOPICS = [("all", "All"), ("make", "Make hydrogen"), ("move", "Move and store"), ("use", "Use it"), ("power", "Power systems")]


def prices():
    with open(HERE / "prices_2025.csv", newline="") as f:
        return [float(r["price_eur_mwh"]) for r in csv.DictReader(f)]


def row(topic, question, answer, repo, page, paper):
    link = f'<a href="{{}}">{{}}<span class="sr"> for: {html.escape(question)}</span></a>'
    links = [link.format(f"{WEB}{repo}/", "Try it")] if page else []
    links.append(link.format(GIT + repo, "Code"))
    if paper:
        branch = "master" if repo == "offshore-wind-hydrogen-water" else "main"
        links.append(link.format(f"{GIT}{repo}/blob/{branch}/paper/paper.pdf", "Paper"))
    return (f'<li data-t="{topic}"><h3>{html.escape(question)}</h3><div><p>{html.escape(answer)}</p>'
            f'<p class="go">{"".join(links)}</p></div></li>')


def build():
    chips = "".join(f'<button type="button" data-f="{k}" aria-pressed="{str(k == "all").lower()}">{v}</button>' for k, v in TOPICS)
    page = (HERE / "template.html").read_text(encoding="utf-8")
    for key, value in {"@CHIPS": chips, "@ROWS": "\n".join(row(*p) for p in PROJECTS),
                       "@PRICES": json.dumps(prices(), separators=(",", ":")),
                       "@FONT": base64.b64encode((HERE / "archivo.woff2").read_bytes()).decode()}.items():
        page = page.replace(key, value)
    return page.replace(" %", "\u00a0%")


if __name__ == "__main__":
    out = HERE.parent / "docs" / "index.html"
    out.write_text(build(), encoding="utf-8")
    print(out.name, out.stat().st_size // 1000, "kB")
