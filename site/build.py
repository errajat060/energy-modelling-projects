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
    ("Interactive web pages", "JavaScript without a framework: the price map of 8760 hours, the slider, the search and the topic filter on this page", "Try the price tool", "#year"),
    ("Explaining", "Short papers, lessons for beginners and pages with charts you can move", "Alkaline plant page", WEB + "alkaline-electrolysis-plant-balance/"),
]
GROUPS = [
    ("hydrogen", "Hydrogen projects", "Making hydrogen, moving it and using it."),
    ("thermal", "Thermal projects", "Heat balances, waste heat and temperature."),
    ("power", "Power system projects", "Which plants to build, and for which demand."),
]


# app icons: simple filled signs drawn for this page, in the style of a phone home screen
ICON = {
    "hydrogen": '<path d="M3.5 4.5v13M12.5 4.5v13M3.5 11h9" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round"/><path d="M16.8 15.2c.3-2.6 4.7-2.5 4.5.2-.1 1.7-2.9 3-4.5 5.1h4.7" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/>',
    "thermal": '<path d="M12.6 1.8c.5 3.6 6 6.2 6 12.1a6.6 6.6 0 0 1-13.2 0c0-2.6 1.2-4.5 2.6-5.8.2 1.8.8 2.8 1.8 3.3-.1-3.8.6-7.2 2.8-9.6Z"/>',
    "power": '<path d="M13.9 1.5 4.2 13.7h6.3L9.3 22.5l10.5-13h-6.7l.8-8Z"/>',
    "try": '<path d="M3 6h18v2.6H3zM3 15.4h18V18H3z"/><circle cx="15.5" cy="7.3" r="3.6"/><circle cx="8.5" cy="16.7" r="3.6"/>',
    "code": '<path d="m8.5 6-6 6 6 6M15.5 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>',
    "paper": '<path fill-rule="evenodd" d="M6.5 2H13v6h6v12a2 2 0 0 1-2 2H6.5a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2Zm1.5 9.5v1.8h7.5v-1.8Zm0 4v1.8h7.5v-1.8Z"/><path d="M14.7 2 19 6.3h-4.3z"/>',
    "prices": '<rect x="3" y="12" width="4.6" height="9" rx="1.3"/><rect x="9.7" y="3" width="4.6" height="18" rx="1.3"/><rect x="16.4" y="8" width="4.6" height="13" rx="1.3"/>',
    "projects": '<rect x="3" y="3" width="8" height="8" rx="2.2"/><rect x="13" y="3" width="8" height="8" rx="2.2"/><rect x="3" y="13" width="8" height="8" rx="2.2"/><rect x="13" y="13" width="8" height="8" rx="2.2"/>',
    "skills": '<path d="M12 3.5 1 9l11 5.5L23 9Z"/><path d="M5.2 13v4.3c3.3 3.3 10.3 3.3 13.6 0V13L12 16.5Z"/>',
    "checks": '<path d="m4 12.8 5.3 5.3L20 7" fill="none" stroke="currentColor" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>',
    "contact": '<path d="M12 3C6.2 3 1.7 6.7 1.7 11.3c0 2.7 1.5 5 3.9 6.5-.2 1.3-.8 2.5-1.8 3.5 2 0 3.9-.7 5.3-2 .9.2 1.9.3 2.9.3 5.8 0 10.3-3.7 10.3-8.3S17.8 3 12 3Z"/>',
}
DOCK = [("prices", "Prices", "year"), ("projects", "Projects", "work"), ("skills", "Skills", "skills"), ("checks", "Checks", "how"), ("contact", "Contact", "write")]


def app(name, size, paths=""):
    """A rounded app icon. The colours are in template.html as .a-name."""
    return (f'<span class="app a-{name}" style="--s:{size}px" aria-hidden="true">'
            f'<svg viewBox="0 0 24 24" fill="currentColor">{paths or ICON[name]}</svg></span>')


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
        return f'<a href="{url}">{app(icon, 28)}<span>{text}</span><span class="sr"> for: {html.escape(question)}</span></a>'

    links = [link("try", f"{WEB}{repo}/", "Try it")] if page else []
    links.append(link("code", GIT + repo, "Code"))
    if paper:
        branch = "master" if repo == "offshore-wind-hydrogen-water" else "main"
        links.append(link("paper", f"{GIT}{repo}/blob/{branch}/paper/paper.pdf", "Paper"))
    return (f'<li data-k="{WORDS[repo]}"><h4>{html.escape(question)}</h4><div><p>{html.escape(answer)}</p>'
            f'<p class="go">{"".join(links)}</p></div></li>')


def group(key, name, text):
    rows = "\n".join(row(*p) for p in PROJECTS if p[0] == key)
    return (f'<div class="group" data-t="{key}"><div class="head">{app(key, 60)}'
            f'<div><h3>{name}</h3><p>{text}</p></div></div>\n<ul>\n{rows}\n</ul></div>')


def contact(icon, name, url):
    logo = (HERE / "icons" / f"{icon}.svg").read_text(encoding="utf-8")
    path = logo[logo.index("<path"):logo.index("</svg>")]
    return f'<a href="{url}">{app(icon, 68, path)}<span>{name}</span></a>'


def skill(name, text, label, url):
    return f'<div><dt>{name}</dt><dd>{html.escape(text)}. <a href="{url}">{label}</a></dd></div>'


def build():
    button = '<button type="button" data-f="{}" aria-pressed="{}">{}{}</button>'
    chips = button.format("all", "true", "", "All") + "".join(
        button.format(k, "false", app(k, 26), name.replace(" projects", "").replace(" system", "")) for k, name, _ in GROUPS)
    page = (HERE / "template.html").read_text(encoding="utf-8")
    for key, value in {"@CHIPS": chips, "@GROUPS": "\n".join(group(*g) for g in GROUPS), "@CONTACT": "".join(contact(*c) for c in CONTACT),
                       "@DOCK": "".join(f'<a href="#{to}">{app(k, 46)}<span>{name}</span></a>' for k, name, to in DOCK),
                       "@SKILLS": "\n".join(skill(*s) for s in SKILLS),
                       "@PRICES": json.dumps(prices(), separators=(",", ":")),
                       "@FONT": base64.b64encode((HERE / "archivo.woff2").read_bytes()).decode()}.items():
        page = page.replace(key, value)
    return page.replace(" %", "\u00a0%")


if __name__ == "__main__":
    out = HERE.parent / "docs" / "index.html"
    out.write_text(build(), encoding="utf-8")
    print(out.name, out.stat().st_size // 1000, "kB")
