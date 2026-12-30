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
    ("hydrogen", "What is a flexible electrolyzer worth on the German power market?", "The hydrogen cost falls from 6.24 to 5.84 EUR/kg at the prices of 2025.", "electrolyzer-day-ahead-market-2025", 1, 1),
    ("hydrogen", "Does high pressure in an AEM stack make hydrogen cheaper?", "Not in this model: 6.40 EUR/kg at 35 bar, 4.71 at 1.5 bar.", "high-pressure-aem-stack-design", 1, 1),
    ("hydrogen", "How does a PEM electrolyzer behave, from the cell to the whole plant?", "Cell, stack and plant over time in Python and MATLAB, planned hour by hour.", "pem-electrolyzer-model", 0, 0),
    ("hydrogen", "Can an offshore wind plant make hydrogen and its own water?", "Yes, 320 kg in four example hours. The size of the desalination unit matters, its energy hardly does.", "offshore-wind-hydrogen-water", 0, 1),
    ("hydrogen", "Hydrogen by pipeline or made on site in Germany?", "5.49 against 9.40 EUR/kg with wind and solar power only.", "hydrogen-pipeline-vs-onsite-germany", 1, 1),
    ("hydrogen", "How much electricity does iron from hydrogen need?", "About 5 kWh per kg of iron if 70 % of the hydrogen reacts.", "hydrogen-dri-steel-balance", 0, 1),
    ("hydrogen", "What does hydrogen for trains and buses cost for one day?", "771 EUR of operating cost for 349 kg, with invented data.", "italy-h2-valley-rail-refueling-opt", 0, 0),
    ("thermal", "Can the waste heat of an electrolyzer warm homes?", "In the example a heat pump lowers the operating cost by 21 %.", "electrolyzer-waste-heat-district-energy", 0, 1),
    ("thermal", "Can waste heat compress hydrogen without moving parts?", "On paper from 10 to 122 bar with heat at 100 °C.", "metal-hydride-compressor-screening", 1, 1),
    ("thermal", "At which load does an alkaline electrolysis plant work best?", "At 53 % load, with 53.2 kWh/kg including the heater.", "alkaline-electrolysis-plant-balance", 1, 1),
    ("thermal", "Why does a hydrogen vessel get hot when it is filled?", "From 300 to 385 K at 350 bar, or 396 K with real gas properties.", "compressed-hydrogen-bunkering", 0, 1),
    ("power", "What does it cost to avoid the worst case when demand is unknown?", "3.2 % more on average lowers the worst case by 3.7 %.", "risk-averse-investment-planner-gams", 0, 0),
    ("power", "Which power plants are built when CO2 gets a price?", "From 0 to 80 EUR/t, lignite disappears and emissions fall by 96 % (own example data).", "co2-price-investment-gams", 0, 0),
    ("power", "How big must a solar and hydrogen island grid be?", "31 kW of solar panels for a peak of 6 kW.", "solar-hydrogen-microgrid-sizing", 0, 1),
]
# extra words that the search finds
WORDS = {
    "electrolyzer-day-ahead-market-2025": "python matlab gams tank storage smard price linear program germany market",
    "high-pressure-aem-stack-design": "python matlab gams membrane crossover compressor safety nonlinear",
    "alkaline-electrolysis-plant-balance": "python matlab gams heat balance efficiency",
    "pem-electrolyzer-model": "python matlab gams control pi controller simulation dispatch membrane milp",
    "offshore-wind-hydrogen-water": "python matlab desalination sea tank linear program",
    "hydrogen-pipeline-vs-onsite-germany": "python matlab gams cavern storage network fee investment linear program solar",
    "metal-hydride-compressor-screening": "python matlab gams tife alloy pressure compressor",
    "compressed-hydrogen-bunkering": "python matlab coolprop tank ship temperature thermodynamics refueling",
    "hydrogen-dri-steel-balance": "python matlab steel ore co2 mass balance",
    "electrolyzer-waste-heat-district-energy": "python gams heat pump district heating linear program",
    "italy-h2-valley-rail-refueling-opt": "python matlab gams italy hydrogen valley rail bus refueling tank storage linear program",
    "risk-averse-investment-planner-gams": "gams cvar risk stochastic uncertainty investment course",
    "co2-price-investment-gams": "gams python coal lignite gas investment course emissions",
    "solar-hydrogen-microgrid-sizing": "python gams fuel cell tank storage night linear program",
}
# skill, what shows it, link text, link
SKILLS = [
    ("Optimization", "Linear, mixed-integer and nonlinear models with HiGHS, CPLEX and other solvers", "Electrolyzer sizing over 8760 hours", GIT + "electrolyzer-day-ahead-market-2025"),
    ("Decisions under uncertainty", "Two-stage stochastic investment planning with CVaR in GAMS", "Risk-averse planner", GIT + "risk-averse-investment-planner-gams"),
    ("Checking results", "The same model written in Python, MATLAB and GAMS, with the answers compared by tests", "Pipeline study", GIT + "hydrogen-pipeline-vs-onsite-germany"),
    ("Thermodynamics", "Mass and energy balances, ideal gas against real gas properties", "Hydrogen vessel", GIT + "compressed-hydrogen-bunkering"),
    ("Dynamic simulation", "A complete PEM plant over time with three PI controllers", "PEM plant", GIT + "pem-electrolyzer-model"),
    ("Data", "German market prices of a whole year, downloaded by script and checked", "Price data and script", GIT + "electrolyzer-day-ahead-market-2025/tree/main/data"),
    ("Explaining", "Short papers, lessons for beginners and pages with charts you can move", "Alkaline plant page", WEB + "alkaline-electrolysis-plant-balance/"),
]
GROUPS = [
    ("hydrogen", "Hydrogen projects", "Making hydrogen, moving it and using it."),
    ("thermal", "Thermal projects", "Heat balances, waste heat and temperature."),
    ("power", "Power system projects", "Which plants to build, and for which demand."),
]


def line(paths, size=20):
    """A simple line icon, drawn for this page."""
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths}</svg>')


ICON = {
    "hydrogen": '<circle cx="7" cy="12" r="4.5"/><circle cx="17" cy="12" r="4.5"/><path d="M11.5 12h1"/>',
    "thermal": '<path d="M10 14.5V5a2.5 2.5 0 0 1 5 0v9.5a4.5 4.5 0 1 1-5 0Z"/><path d="M12.5 9v8"/>',
    "power": '<path d="M13 2.5 5 13.5h6l-1 8 8-11h-6l1-8Z"/>',
    "try": '<path d="M4 7h7m6 0h3M4 17h3m6 0h7"/><circle cx="14" cy="7" r="2.5"/><circle cx="10" cy="17" r="2.5"/>',
    "code": '<path d="m8 7-5 5 5 5M16 7l5 5-5 5"/>',
    "paper": '<path d="M6 3h8l4 4v14H6Z"/><path d="M9 12h6M9 16h6"/>',
}
CONTACT = [
    ("linkedin", "LinkedIn", "https://www.linkedin.com/in/rajat-k-914028201/"),
    ("github", "GitHub", "https://github.com/errajat060"),
    ("researchgate", "ResearchGate", "https://www.researchgate.net/profile/Rajat-Kumar-88"),
    ("orcid", "ORCID", "https://orcid.org/0009-0009-8115-8099"),
]


def prices():
    with open(HERE / "prices_2025.csv", newline="") as f:
        return [float(r["price_eur_mwh"]) for r in csv.DictReader(f)]


def row(topic, question, answer, repo, page, paper):
    def link(icon, url, text):
        return f'<a href="{url}">{line(ICON[icon], 18)}{text}<span class="sr"> for: {html.escape(question)}</span></a>'

    links = [link("try", f"{WEB}{repo}/", "Try it")] if page else []
    links.append(link("code", GIT + repo, "Code"))
    if paper:
        branch = "master" if repo == "offshore-wind-hydrogen-water" else "main"
        links.append(link("paper", f"{GIT}{repo}/blob/{branch}/paper/paper.pdf", "Paper"))
    return (f'<li data-k="{WORDS[repo]}"><h4>{html.escape(question)}</h4><div><p>{html.escape(answer)}</p>'
            f'<p class="go">{"".join(links)}</p></div></li>')


def group(key, name, text):
    rows = "\n".join(row(*p) for p in PROJECTS if p[0] == key)
    return (f'<div class="group" data-t="{key}"><div class="head"><span class="ico">{line(ICON[key], 26)}</span>'
            f'<div><h3>{name}</h3><p>{text}</p></div></div>\n<ul>\n{rows}\n</ul></div>')


def contact(icon, name, url):
    logo = (HERE / "icons" / f"{icon}.svg").read_text(encoding="utf-8")
    path = logo[logo.index("<path"):logo.index("</svg>")]
    return f'<a href="{url}"><svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{path}</svg>{name}</a>'


def skill(name, text, label, url):
    return f'<div><dt>{name}</dt><dd>{html.escape(text)}. <a href="{url}">{label}</a></dd></div>'


def build():
    button = '<button type="button" data-f="{}" aria-pressed="{}">{}{}</button>'
    chips = button.format("all", "true", "", "All") + "".join(
        button.format(k, "false", line(ICON[k], 18), name.replace(" projects", "").replace(" system", " systems")) for k, name, _ in GROUPS)
    page = (HERE / "template.html").read_text(encoding="utf-8")
    for key, value in {"@CHIPS": chips, "@GROUPS": "\n".join(group(*g) for g in GROUPS), "@CONTACT": "".join(contact(*c) for c in CONTACT),
                       "@SKILLS": "\n".join(skill(*s) for s in SKILLS),
                       "@PRICES": json.dumps(prices(), separators=(",", ":")),
                       "@FONT": base64.b64encode((HERE / "archivo.woff2").read_bytes()).decode()}.items():
        page = page.replace(key, value)
    return page.replace(" %", "\u00a0%")


if __name__ == "__main__":
    out = HERE.parent / "docs" / "index.html"
    out.write_text(build(), encoding="utf-8")
    print(out.name, out.stat().st_size // 1000, "kB")
