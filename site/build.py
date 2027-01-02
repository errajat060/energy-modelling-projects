"""Builds docs/index.html, the home page of all projects. Run: python site/build.py"""

import base64
import hashlib
import csv
import html
import json
import math
import re
from pathlib import Path

from cases import AS_OF, CASES, SOFTWARE_USE, TOOLS as CASE_TOOLS, IRON, POWER, sizes
from newyear import new_year
from hero import hero
from hero import SLIDES as HERO_SLIDES
from hero_words import drawing
from path import PATH
from year import YEAR, year_section
from icon import ICON as SITE_ICON, h2
from languages import DE, IT, LANGUAGES, OFFICIAL_EN, alternates, flag, flags, official_links, readme, short_page, signs, switch, symbols
from studies import STUDIES, TOOLS as STUDY_TOOLS
import plant
import programs
import simscape
from punjabi import PA
from cv import COPY_SCRIPT, STYLE as CV_STYLE, WORDS as CV_WORDS, cv_page, toolbar
from reader import button as listen_button, reader
from citing import describe
from start import CORE, LAB, TIERS, start
from scenes import scenes
import batch
import repositories
import bubbles
import hubbar
import hubtalk
import space
from cell import cell
import topics
from germany import germany
from thermo import thermo
from companies import companies
from companies2 import companies2
from companies3 import companies3
from companies4 import companies4
from companies5 import companies5
from companies6 import companies6
from companies7 import companies7
from companies8 import companies8

HERE = Path(__file__).resolve().parent
GIT = "https://github.com/errajat060/"
WEB = "https://errajat060.github.io/"
AUDIO_TEXT = {
    "de": {**DE["projects"], **DE["studies"], **DE["cases"]},
    "it": {**IT["projects"], **IT["studies"], **IT["cases"]},
    "pa": {**PA["projects"], **PA["studies"], **PA["cases"]},
}
# topic, question, answer, repository, has a live page, has a paper
PROJECTS = [
    ("hydrogen", "What is a flexible electrolyzer worth on the German power market?", "The hydrogen cost falls from 6.24 to 5.84 EUR/kg at the prices of 2025.", "electrolyzer-day-ahead-market-2025", 1, 1),
    ("hydrogen", "Does high pressure in an AEM stack make hydrogen cheaper?", "Not in this model: 6.40 EUR/kg at 35 bar, 4.71 at 1.5 bar.", "high-pressure-aem-stack-design", 1, 1),
    ("hydrogen", "How does a PEM electrolyzer behave, from the cell to the whole plant?", "Cell, stack and plant over time in Python and MATLAB, planned hour by hour.", "pem-electrolyzer-model", 0, 0),
    ("hydrogen", "Can an offshore wind plant make hydrogen and its own water?", "Yes, 320 kg in four example hours. The size of the desalination unit matters, its energy hardly does.", "offshore-wind-hydrogen-water", 1, 1),
    ("hydrogen", "Hydrogen by pipeline or made on site in Germany?", "5.49 against 9.40 EUR/kg with wind and solar power only.", "hydrogen-pipeline-vs-onsite-germany", 1, 1),
    ("hydrogen", "How much electricity does iron from hydrogen need?", "About 5 kWh per kg of iron if 70 % of the hydrogen reacts.", "hydrogen-dri-steel-balance", 1, 1),
    ("hydrogen", "What does hydrogen for trains and buses cost for one day?", "771 EUR of operating cost for 349 kg, with invented data.", "italy-h2-valley-rail-refueling-opt", 1, 0),
    ("thermal", "Can the waste heat of an electrolyzer warm homes?", "In the example a heat pump lowers the operating cost by 21 %.", "electrolyzer-waste-heat-district-energy", 1, 1),
    ("thermal", "Can waste heat compress hydrogen without moving parts?", "On paper from 10 to 122 bar with heat at 100 °C.", "metal-hydride-compressor-screening", 1, 1),
    ("thermal", "At which load does an alkaline electrolysis plant work best?", "At 53 % load, with 53.2 kWh/kg including the heater.", "alkaline-electrolysis-plant-balance", 1, 1),
    ("thermal", "Why does a hydrogen vessel get hot when it is filled?", "From 300 to 385 K at 350 bar, or 396 K with real gas properties.", "compressed-hydrogen-bunkering", 1, 1),
    ("power", "What does it cost to avoid the worst case when demand is unknown?", "3.2 % more on average lowers the worst case by 3.7 %.", "risk-averse-investment-planner-gams", 0, 0),
    ("power", "Which power plants are built when CO2 gets a price?", "From 0 to 80 EUR/t, lignite disappears and emissions fall by 96 % (own example data).", "co2-price-investment-gams", 0, 0),
    ("power", "How big must a solar and hydrogen island grid be?", "31 kW of solar panels for a peak of 6 kW.", "solar-hydrogen-microgrid-sizing", 1, 1),
]
# short names for the list at the end of the page
SHORT = {
    "electrolyzer-day-ahead-market-2025": "Flexible electrolyzer", "high-pressure-aem-stack-design": "High-pressure AEM stack",
    "pem-electrolyzer-model": "PEM electrolyzer", "offshore-wind-hydrogen-water": "Offshore wind and water",
    "hydrogen-pipeline-vs-onsite-germany": "Pipeline or on site", "hydrogen-dri-steel-balance": "Iron from hydrogen",
    "italy-h2-valley-rail-refueling-opt": "Trains and buses in Italy", "electrolyzer-waste-heat-district-energy": "Waste heat for homes",
    "metal-hydride-compressor-screening": "Metal hydride compressor", "alkaline-electrolysis-plant-balance": "Alkaline plant",
    "compressed-hydrogen-bunkering": "Filling a hydrogen vessel", "risk-averse-investment-planner-gams": "Risk-averse planning",
    "co2-price-investment-gams": "CO2 price and power plants", "solar-hydrogen-microgrid-sizing": "Solar island grid",
}
# extra words that the search finds
WORDS = {
    "electrolyzer-day-ahead-market-2025": "python matlab gams tank storage smard price linear program germany market",
    "high-pressure-aem-stack-design": "python matlab gams membrane crossover compressor safety nonlinear",
    "alkaline-electrolysis-plant-balance": "python matlab simulink simscape gams heat balance efficiency standby restart",
    "pem-electrolyzer-model": "python matlab simulink simscape gams control pi controller simulation dispatch membrane milp",
    "offshore-wind-hydrogen-water": "python matlab desalination sea tank linear program",
    "hydrogen-pipeline-vs-onsite-germany": "python matlab gams cavern storage network fee investment linear program solar",
    "metal-hydride-compressor-screening": "python matlab gams tife alloy pressure compressor",
    "compressed-hydrogen-bunkering": "python matlab simulink simscape coolprop tank ship temperature thermodynamics refueling",
    "hydrogen-dri-steel-balance": "python matlab steel ore co2 mass balance",
    "electrolyzer-waste-heat-district-energy": "python gams heat pump district heating linear program",
    "italy-h2-valley-rail-refueling-opt": "python matlab gams italy hydrogen valley rail bus refueling tank storage linear program",
    "risk-averse-investment-planner-gams": "gams cvar risk stochastic uncertainty investment course",
    "co2-price-investment-gams": "gams python coal lignite gas investment course emissions",
    "solar-hydrogen-microgrid-sizing": "python gams matlab simulink simscape fuel cell tank storage night linear program",
}
# abstract, key results, equations, chart and date of each project. The abstracts and equations are copied from the papers.
PAPERS = json.loads((HERE / "papers.json").read_text(encoding="utf-8"))
# stars, language and last update from GitHub, written by scripts/sync_repos.py
GITHUB = json.loads((HERE.parent / "src" / "data" / "projects.json").read_text(encoding="utf-8"))
HOME = WEB + "energy-modelling-projects/"
ELECTROLYSIS = {"electrolyzer-day-ahead-market-2025", "high-pressure-aem-stack-design", "pem-electrolyzer-model", "offshore-wind-hydrogen-water", "hydrogen-pipeline-vs-onsite-germany",
                "italy-h2-valley-rail-refueling-opt", "electrolyzer-waste-heat-district-energy", "alkaline-electrolysis-plant-balance", "solar-hydrogen-microgrid-sizing"}
OPTIMIZATION = {"electrolyzer-day-ahead-market-2025", "high-pressure-aem-stack-design", "pem-electrolyzer-model", "offshore-wind-hydrogen-water", "hydrogen-pipeline-vs-onsite-germany",
                "italy-h2-valley-rail-refueling-opt", "electrolyzer-waste-heat-district-energy", "risk-averse-investment-planner-gams", "co2-price-investment-gams", "solar-hydrogen-microgrid-sizing"}
NAMES = {"hydrogen": "Hydrogen", "thermal": "Thermal", "power": "Power", "italy": "Italy", "python": "Python", "matlab": "MATLAB", "gams": "GAMS", "electrolysis": "Electrolysis", "optimization": "Optimization"}
KIND = {"risk-averse-investment-planner-gams": "Course project", "co2-price-investment-gams": "Course project", "italy-h2-valley-rail-refueling-opt": "Draft paper"}
OTHER_PAPER = {"risk-averse-investment-planner-gams": (GIT + "risk-averse-investment-planner-gams/blob/main/Rajat_Kumar_ESM_Project_Report_and_GAMS_Code.pdf", "View report"),
               "italy-h2-valley-rail-refueling-opt": (GIT + "italy-h2-valley-rail-refueling-opt/blob/main/paper/paper.md", "View draft")}
# skill, what shows it, link text, link
SKILLS = [
    ("Optimization", "Linear, mixed-integer and nonlinear models of plants and power systems, in Python, MATLAB and GAMS", "Electrolyzer sizing over 8760 hours", GIT + "electrolyzer-day-ahead-market-2025"),
    ("Comparing solvers", "Eight models solved again with CPLEX, HiGHS, CBC and others, with the same lowest cost each time", "Table of solvers", GIT + "energy-modelling-projects/blob/main/CHECKS.md"),
    ("Storage and dispatch", "Two storage models over all 8760 hours of 2025, solved in Python and checked with six GAMS solvers", "New models", "#new"),
    ("Decisions under uncertainty", "Two-stage stochastic investment planning with CVaR in GAMS", "Risk-averse planner", GIT + "risk-averse-investment-planner-gams"),
    ("Checking results", "The same model written in Python, MATLAB and GAMS, with the answers compared by tests", "Pipeline study", GIT + "hydrogen-pipeline-vs-onsite-germany"),
    ("Studying real projects", "Published facts of six hydrogen projects in Germany and Italy, with sources and one check calculation each", "Six case studies", "#real"),
    ("Thermodynamics", "Mass and energy balances, ideal gas against real gas properties", "Hydrogen vessel", GIT + "compressed-hydrogen-bunkering"),
    ("Dynamic simulation", "A complete PEM plant over time with three PI controllers", "PEM plant", GIT + "pem-electrolyzer-model"),
    ("Simulink and Simscape", "Electrolyzer plants, hydrogen tanks and a fuel cell as physical networks, compared with Python", "Models and pictures", "#simscape"),
    ("Data", "German market prices of a whole year, downloaded by script and checked", "Price data and script", GIT + "electrolyzer-day-ahead-market-2025/tree/main/data"),
    ("Automatic tests", "Every change to a project is tested on GitHub, and a script looks for broken links and pages that are too wide for a phone", "Audit script", GIT + "energy-modelling-projects/blob/main/scripts/audit_site.py"),
    ("Interactive web pages", "JavaScript without a framework: the price map of 8760 hours, the sliders, the search and the topic filter on this page", "Try the price tool", "#year"),
    ("Explaining", "Short papers, lessons for beginners, moving drawings and pages with charts you can move", "Interactive hub", "hub/"),
]
# software, a file that shows it. Programs without a free logo get a letter tile.
EL = GIT + "electrolyzer-day-ahead-market-2025/blob/main/"
SOFTWARE = [
    ("python", "Python", GIT + "energy-modelling-projects/blob/main/studies/models.py"), ("", "MATLAB", EL + "matlab/model.m"),
    ("", "Simulink", GIT + "pem-electrolyzer-model/blob/main/simscape/build_model.m"), ("", "Simscape", GIT + "pem-electrolyzer-model/tree/main/simscape"),
    ("", "GAMS", GIT + "risk-averse-investment-planner-gams"), ("", "HiGHS solver", GIT + "offshore-wind-hydrogen-water"), ("", "CPLEX solver", GIT + "solar-hydrogen-microgrid-sizing"),
    ("", "CBC solver", GIT + "energy-modelling-projects/blob/main/CHECKS.md"),
    ("", "SoPlex solver", GIT + "energy-modelling-projects/blob/main/CHECKS.md"),
    ("", "IPOPT solver", GIT + "energy-modelling-projects/blob/main/CHECKS.md"),
    ("", "CONOPT solver", GIT + "energy-modelling-projects/blob/main/CHECKS.md"),
    ("", "SCIP solver", GIT + "energy-modelling-projects/blob/main/CHECKS.md"),
    ("", "GNU Octave", GIT + "energy-modelling-projects/blob/main/CHECKS.md"),
    ("numpy", "NumPy", GIT + "electrolyzer-waste-heat-district-energy"), ("scipy", "SciPy", GIT + "solar-hydrogen-microgrid-sizing"),
    ("pandas", "pandas", GIT + "italy-h2-valley-rail-refueling-opt"), ("plotly", "Plotly", WEB + "alkaline-electrolysis-plant-balance/"),
    ("jupyter", "Jupyter", EL + "notebook.ipynb"), ("", "Excel", EL + "results/calculator.xlsx"), ("latex", "LaTeX", EL + "paper/paper.tex"),
    ("", "HTML", GIT + "energy-modelling-projects/blob/main/site/template.html"),
    ("", "CSS", GIT + "energy-modelling-projects/blob/main/site/tool.css"),
    ("javascript", "JavaScript", GIT + "energy-modelling-projects/blob/main/site/template.html"),
    ("", "WebGL", GIT + "energy-modelling-projects/blob/main/site/template.html"),
    ("", "SVG", GIT + "energy-modelling-projects/blob/main/site/scenes.py"),
    ("", "unittest", GIT + "energy-modelling-projects/blob/main/tests/test_portfolio.py"),
    ("", "Git", GIT + "energy-modelling-projects/blob/main/.github/workflows/deploy.yml"),
    ("", "VS Code", "https://github.dev/errajat060/energy-modelling-projects"),
    ("githubactions", "GitHub Actions", GIT + "energy-modelling-projects/tree/main/.github/workflows"),
]
GROUPS = [
    ("hydrogen", "Hydrogen projects", "Making hydrogen, moving it and using it."),
    ("thermal", "Thermal projects", "Heat balances, waste heat and temperature."),
    ("power", "Power system projects", "Which plants to build, and for which demand."),
]

RELATED = {
    "electrolyzer-day-ahead-market-2025": ("high-pressure-aem-stack-design", "pem-electrolyzer-model", "study-green-hydrogen-cost-sensitivity"),
    "high-pressure-aem-stack-design": ("electrolyzer-day-ahead-market-2025", "metal-hydride-compressor-screening", "study-hydrogen-compression-staging"),
    "pem-electrolyzer-model": ("alkaline-electrolysis-plant-balance", "electrolyzer-waste-heat-district-energy", "hydrogen-pipeline-vs-onsite-germany"),
    "offshore-wind-hydrogen-water": ("hydrogen-pipeline-vs-onsite-germany", "solar-hydrogen-microgrid-sizing", "study-wind"),
    "hydrogen-pipeline-vs-onsite-germany": ("solar-hydrogen-microgrid-sizing", "electrolyzer-day-ahead-market-2025", "study-cavern"),
    "hydrogen-dri-steel-balance": ("electrolyzer-day-ahead-market-2025", "co2-price-investment-gams", "study-methanol"),
    "italy-h2-valley-rail-refueling-opt": ("solar-hydrogen-microgrid-sizing", "hydrogen-pipeline-vs-onsite-germany", "study-battery-vs-hydrogen-storage"),
    "electrolyzer-waste-heat-district-energy": ("alkaline-electrolysis-plant-balance", "metal-hydride-compressor-screening", "study-carrier"),
    "metal-hydride-compressor-screening": ("compressed-hydrogen-bunkering", "electrolyzer-waste-heat-district-energy", "study-hydrogen-compression-staging"),
    "alkaline-electrolysis-plant-balance": ("pem-electrolyzer-model", "electrolyzer-day-ahead-market-2025", "study-green-hydrogen-cost-sensitivity"),
    "compressed-hydrogen-bunkering": ("metal-hydride-compressor-screening", "hydrogen-pipeline-vs-onsite-germany", "study-hydrogen-compression-staging"),
    "risk-averse-investment-planner-gams": ("co2-price-investment-gams", "hydrogen-pipeline-vs-onsite-germany", "study-battery-vs-hydrogen-storage"),
    "co2-price-investment-gams": ("risk-averse-investment-planner-gams", "hydrogen-dri-steel-balance", "solar-hydrogen-microgrid-sizing"),
    "solar-hydrogen-microgrid-sizing": ("offshore-wind-hydrogen-water", "hydrogen-pipeline-vs-onsite-germany", "study-battery-vs-hydrogen-storage"),
}


# simple signs for the tab bar on a phone, drawn for this page
ICON = {
    "prices": '<rect x="3" y="12" width="4.6" height="9" rx="1.3"/><rect x="9.7" y="3" width="4.6" height="18" rx="1.3"/><rect x="16.4" y="8" width="4.6" height="13" rx="1.3"/>',
    "projects": '<rect x="3" y="3" width="8" height="8" rx="2.2"/><rect x="13" y="3" width="8" height="8" rx="2.2"/><rect x="3" y="13" width="8" height="8" rx="2.2"/><rect x="13" y="13" width="8" height="8" rx="2.2"/>',
    "skills": '<path d="M12 3.5 1 9l11 5.5L23 9Z"/><path d="M5.2 13v4.3c3.3 3.3 10.3 3.3 13.6 0V13L12 16.5Z"/>',
    "checks": '<path d="m4 12.8 5.3 5.3L20 7" fill="none" stroke="currentColor" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>',
    "contact": '<path d="M12 3C6.2 3 1.7 6.7 1.7 11.3c0 2.7 1.5 5 3.9 6.5-.2 1.3-.8 2.5-1.8 3.5 2 0 3.9-.7 5.3-2 .9.2 1.9.3 2.9.3 5.8 0 10.3-3.7 10.3-8.3S17.8 3 12 3Z"/>',
}
# The sections of the top bar and the menu, in the order of the page. The bottom bar on phones has room for five.
DOCK = [("home", "Home", "top"), ("prices", "Prices", "year"), ("projects", "Projects", "work"), ("industry", "Industry", "companies"), ("skills", "Skills", "skills"), ("checks", "Checks", "how"), ("contact", "Contact", "write")]
TABS = [d for d in DOCK if d[0] not in ("industry", "checks")]
ICON["home"] = '<path d="M12 2.800 2.500 10.600c-.6.5-.2 1.400.5 1.400H4.500v7.500c0 .8.7 1.500 1.500 1.500h3.500v-5.500h5V21H18c.8 0 1.500-.7 1.500-1.500V12H21c.7 0 1.100-.9.5-1.400Z"/>'
ICON["industry"] = '<path d="M3 21V9.500l5.500 3.500V9.500L14 13V4.500c0-.8.7-1.500 1.500-1.500h3c.8 0 1.500.7 1.500 1.500V21Z"/>'

ICON["hub"] = '<path d="M7 4.2v15.6c0 .9 1 1.5 1.8 1l12-7.8c.7-.5.7-1.5 0-2l-12-7.8C8 2.7 7 3.300 7 4.2Z"/>'
ICON["months"] = '<path d="M4 6.500h9.200a3.200 3.200 0 0 1 6.100 0H21v3h-1.700a3.200 3.200 0 0 1-6.100 0H4ZM4 14.500h1.700a3.200 3.200 0 0 1 6.100 0H21v3h-9.200a3.200 3.200 0 0 1-6.100 0H4Z"/>'
ICON["guess"] = '<path d="M6 2.500a3.500 3.500 0 0 1 1.300 6.750V12h9.400a3.300 3.300 0 0 1 1.300 6.340V19a2 2 0 1 1-2.600-1.900V14.600H8a3.300 3.300 0 0 1-3.300-3.300V9.250A3.500 3.500 0 0 1 6 2.500Z"/>'
ICON["plant"] = '<path d="M6 2.500h12A2.500 2.500 0 0 1 20.500 5v14a2.500 2.500 0 0 1-2.500 2.500H6A2.500 2.500 0 0 1 3.500 19V5A2.500 2.500 0 0 1 6 2.500Zm1 3.500v4h10V6Zm0 7v2h2.500v-2Zm3.750 0v2h2.500v-2ZM14.500 13v5H17v-5ZM7 16.500V18h2.500v-1.500Zm3.750 0V18h2.500v-1.500Z"/>'
TOOL_LINKS = [("hub", "Interactive hub", "hub/"), ("plant", "Calculate your plant", "plant/"), ("months", "Choose your hours", "#mine"), ("guess", "Follow the hydrogen", "#guess")]


def icon(paths, size):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{paths}</svg>'


# Verified PayPal and Patreon URLs; buttons stay hidden until their addresses are configured.
FUNDING = ()


def funding(urls):
    """Render voluntary support buttons only for verified addresses on known services."""
    if isinstance(urls, str):
        urls = (urls,) if urls else ()
    buttons = []
    profile = r"https://(www\.patreon\.com|github\.com/sponsors|ko-fi\.com)/[A-Za-z0-9_-]+(/[A-Za-z0-9_-]+)?"
    paypal = r"https://(paypal\.me/[A-Za-z0-9_-]+(/[0-9]+(\.[0-9]{1,2})?)?|www\.paypal\.com/donate/\?hosted_button_id=[A-Za-z0-9]+)"
    for url in urls:
        if not url:
            continue
        if re.fullmatch(profile, url):
            provider = "Patreon" if "patreon.com" in url else "GitHub Sponsors" if "github.com" in url else "Ko-fi"
        elif re.fullmatch(paypal, url):
            provider = "PayPal"
        else:
            raise ValueError("this is not the address of a funding page: " + url)
        buttons.append(f'<a class="btn main" href="{url}">Support via {provider}</a>')
    return "".join(buttons)


CONTACT = [
    ("linkedin", "LinkedIn", "https://www.linkedin.com/in/rajat-k-914028201/"),
    ("github", "GitHub", "https://github.com/errajat060"),
    ("researchgate", "ResearchGate", "https://www.researchgate.net/profile/Rajat-Kumar-88"),
    ("orcid", "ORCID", "https://orcid.org/0009-0009-8115-8099"),
]


def prices():
    with open(HERE / "prices_2025.csv", newline="") as f:
        return [float(r["price_eur_mwh"]) for r in csv.DictReader(f)]


def day(date):
    year, month, d = date.split("-")
    return f"{int(d)} {'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()[int(month) - 1]} {year}"


def live(repo):
    """The line on a card that comes from GitHub."""
    data = GITHUB.get(repo)
    if not data:
        return ""
    stars = data["stars"]
    parts = [f'Mostly {data["language"]}' if data["language"] else "", f"{stars} star{'s' * (stars != 1)}" if stars else "", f'Updated {day(data["updated"])}']
    return '<p class="live">' + "".join(f"<span>{html.escape(p)}</span>" for p in parts if p) + "</p>"


def preview(repo):
    """The main chart of the paper, cut to one shape for all cards."""
    if not (HERE.parent / "docs" / "figures" / f"{repo}.webp").exists():
        return ""
    return f'<img class="shot" src="figures/{repo}.webp" alt="" width="700" height="450" loading="lazy" decoding="async">'


def tags(topic, repo):
    """Filter keys of a project: software, method and topic."""
    words = WORDS[repo].split()
    found = [k for k in ("python", "matlab", "gams") if k in words]
    found += ["electrolysis"] * (repo in ELECTROLYSIS) + ["optimization"] * (repo in OPTIMIZATION)
    return found + [topic] + ["italy"] * (repo in topics.ITALY)


def related_list(targets):
    names = {project[3]: SHORT[project[3]] for project in PROJECTS}
    names.update({item["a"]: item["s"] for item in studies() + cases()})
    links = "".join(f'<li><a href="{"hub/" if target.startswith(("study-", "case-")) else ""}#{target}">{html.escape(names[target])}</a></li>' for target in dict.fromkeys(targets))
    return f'<ul class="find related">{links}</ul>'


def related_links(repo, include_parent=False):
    targets = ([repo] if include_parent else []) + list(RELATED[repo])
    targets += [item["a"] for item in studies() + cases() if item["r"] == repo]
    return '<h3>Related projects and studies</h3>' + related_list(targets)


def discovery():
    entries = [(repo, SHORT[repo], RELATED[repo]) for _, _, _, repo, _, _ in PROJECTS]
    entries += [
        (item["a"], item["s"], (item["r"], *(target for target in RELATED[item["r"]] if target != item["a"])))
        for item in studies() + cases()
    ]
    return "".join(
        f'<details data-entry="{html.escape(entry, quote=True)}"><summary>{html.escape(name)}</summary>{related_list(targets)}</details>'
        for entry, name, targets in entries
    )


def bibtex(repo, paper):
    data = PAPERS[repo]
    year, month, _ = data["date"].split("-")
    key = "kumar" + year + "".join(w.lower() for w in repo.split("-")[:2] if w.isalnum())
    note = "Working paper, not peer reviewed" if paper else KIND.get(repo, "Open model") + ", not peer reviewed"
    return (f"@misc{{{key},\n  author = {{Kumar, Rajat}},\n  title  = {{{{{data['title']}}}}},\n  year   = {{{year}}},\n  month  = {{{int(month)}}},\n"
            f"  url    = {{{GIT}{repo}}},\n  note   = {{{note}}}\n}}")


LINE = '<svg width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{}</svg>'
SAVE = LINE.format('<path d="M6 3.5h12v17l-6-4.5-6 4.5Z"/>')
SHARE = LINE.format('<path d="M12 15V3.5M7.5 8 12 3.5 16.5 8M5 12.5v8h14v-8"/>')


def card(topic, question, answer, repo, page, paper):
    data, esc = PAPERS[repo], html.escape
    about = f'<span class="sr"> for: {esc(question)}</span>'

    def link(url, text):
        return f'<a class="btn" href="{url}">{text}{about}</a>'

    branch = "master" if repo == "offshore-wind-hydrogen-water" else "main"
    links = [f'<button type="button" class="btn watch" data-watch="{repo}">{PLAY}Watch{about}</button>']
    links += [link(f"{GIT}{repo}/blob/{branch}/paper/paper.pdf", "View PDF")] if paper else []
    links += [link(*OTHER_PAPER[repo])] if repo in OTHER_PAPER else []
    links += [link(GIT + repo, "GitHub repo")] + [link(f"{GIT}{repo}/actions", "Test runs")]
    links.append(link(f"{GIT}{repo}/blob/{branch}/README.md", "Project sources and inspiration"))
    links.append(f'<button type="button" class="btn" data-bib="{repo}">Copy BibTeX{about}</button>')
    hear = audio_box(repo, question)
    keys = tags(topic, repo)
    anchor = "dispatch" if repo.startswith("italy") else "try"
    test = (f'<p class="live4"><b>Test the model live</b>' + "".join(f'<a href="{WEB}{repo}/{c}#{anchor}" lang="{l}" hreflang="{l}">{n}{about}</a>'
            for l, c, n in (("en", "", "English"), ("de", "de/", "Deutsch"), ("it", "it/", "Italiano"), ("pa", "pa/", "ਪੰਜਾਬੀ"))) + "</p>") if page else ""
    shown = "".join(f"<li>{NAMES[k]}</li>" for k in keys)
    kind = "Working paper" if paper else KIND.get(repo, "Open model")
    parts = [f'<h2 id="pt" tabindex="-1">{esc(data["title"])}</h2><p class="by">Rajat Kumar, {data["date"][:4]}. Not peer reviewed.</p>',
             f'<div class="act">{"".join(links)}<a class="btn" href="{CONTACT[2][2]}">ResearchGate</a></div>{hear}{test}',
             f'<h3>{"Abstract" if paper else "About"}</h3><p>{esc(data["abstract"])}</p>',
             f'<h3>Sources and inspiration</h3><p>The project README records any source or topic inspiration and explains its assumptions. <a href="{GIT}{repo}/blob/{branch}/README.md">Open the source notes on GitHub</a>.</p>',
             f'<h3>Key results</h3><ul class="find">{"".join(f"<li>{esc(r)}</li>" for r in data["results"])}</ul>']
    parts.append(related_links(repo))
    if data["equations"]:
        parts.append("<h3>In one equation</h3>" if len(data["equations"]) == 1 else "<h3>The main equations</h3>")
        parts += [f'<div class="eq" tabindex="0" role="group" aria-label="Equation">{m}</div><p>{esc(t)}</p>' for m, t in data["equations"]]
    if "caption" in data:
        w, h = data["size"]
        parts.append(f'<h3>Chart</h3><figure><img src="figures/{repo}.webp" width="{w}" height="{h}" alt="{esc(data["caption"])}"><figcaption>{esc(data["caption"])}</figcaption></figure>')
    parts.append(f"<h3>Cite this work</h3><pre>{esc(bibtex(repo, paper))}</pre>")
    return (f'<article class="card" id="{repo}" data-t="{" ".join(keys)}" data-k="{esc(WORDS[repo] + " " + GITHUB.get(repo, {}).get("description", ""))}">'
            f'<div class="hd"><p class="meta"><b>{kind}</b><span>{data["minutes"]} min read</span></p>'
            f'<div class="do"><button type="button" class="round" data-save aria-pressed="false" title="Save" aria-label="Save: {esc(question)}">{SAVE}</button>'
            f'<button type="button" class="round" data-share title="Share" aria-label="Share: {esc(question)}">{SHARE}</button></div></div><h4>{esc(question)}</h4><p class="answer">{esc(answer)}</p>'
            f'<ul class="tags" aria-label="Software and topic">{shown}</ul>{live(repo)}{preview(repo)}<div class="act">'
            f'<button type="button" class="btn main" data-open>{"Read abstract and key results" if paper else "Read key results"}{about}</button>{"".join(links)}</div>{hear}{test}'
            f'<template>{"".join(parts)}</template></article>')


def group(key, name, text):
    cards = [card(*p) for p in PROJECTS if p[0] == key]
    # a first card with a chart opens the topic across the full width
    first = cards.pop(0).replace('class="card"', 'class="card lead-card"', 1) if 'class="shot"' in cards[0] else ""
    newline = "\n"
    return f'<div class="group"><div class="head">{CORE}<h3>{name}</h3><p>{text}</p></div>\n<div class="grid">\n{first}<div class="cols">\n{newline.join(cards)}\n</div></div></div>'


def json_ld():
    """Structured data for search engines."""
    me = {"@type": "Person", "@id": HOME + "#me", "name": "Rajat Kumar", "description": "M.Sc. student in Power Engineering", "affiliation": {"@type": "CollegeOrUniversity", "name": "BTU Cottbus-Senftenberg"},
          "url": HOME, "sameAs": [url for _, _, url in CONTACT]}
    works = [{"@type": "Report" if paper else "SoftwareSourceCode", "name": PAPERS[r]["title"], "author": {"@id": HOME + "#me"}, "datePublished": PAPERS[r]["date"],
              "abstract": PAPERS[r]["abstract"], "url": GIT + r} for _, _, _, r, _, paper in PROJECTS]
    return json.dumps({"@context": "https://schema.org", "@graph": [me, *works]}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def contact(logo_name, name, url):
    logo = (HERE / "icons" / f"{logo_name}.svg").read_text(encoding="utf-8")
    path = logo[logo.index("<path"):logo.index("</svg>")]
    return f'<a class="lk-{logo_name}" href="{url}">{icon(path, 20)}{name}</a>'


def skill(name, text, label, url):
    return f'<div><dt>{name}</dt><dd>{html.escape(text)}. <a href="{url}">{label}</a></dd></div>'


def software(key, name, url):
    mark = icon("".join(re.findall(r"<path[^>]*/>", (HERE / f"icons/{key}.svg").read_text())), 22) if key else f'<i aria-hidden="true">{name[0]}</i>'
    return f'<li><a href="{url}">{mark}{name}</a></li>'


# projects on the CV: title, what was found, tools
CV = {
    "electrolyzer-day-ahead-market-2025": ("Flexible electrolyzer on the German power market 2025", "Sized a plant and tank on 8760 hourly prices. Flexible operation lowers the hydrogen cost from 6.24 to 5.84 EUR/kg.", "Python, MATLAB, GAMS"),
    "hydrogen-pipeline-vs-onsite-germany": ("Hydrogen by pipeline or made on site", "Investment model for a large consumer in south-west Germany: 5.49 EUR/kg by pipeline, 9.40 on site, with wind and solar power only.", "Python, MATLAB, GAMS"),
    "high-pressure-aem-stack-design": ("High-pressure AEM electrolysis stack", "Design model with a limit for hydrogen crossover. In this model, pressure in the stack does not lower the cost of hydrogen at 350 bar.", "Python, MATLAB, GAMS"),
    "alkaline-electrolysis-plant-balance": ("Alkaline electrolysis plant", "Mass and energy balance of the complete plant. With the heater included, it works best at 53 % load.", "Python, MATLAB, GAMS"),
    "risk-averse-investment-planner-gams": ("Risk-averse power plant investment (course project)", "Two-stage stochastic model with CVaR: 3.2 % higher expected cost, 3.7 % lower worst case.", "GAMS"),
    "pem-electrolyzer-model": ("PEM electrolyzer plant", "Cell, stack and plant with three PI controllers, and hourly dispatch at least cost.", "Python, MATLAB, GAMS"),
}


def build_cv(code="en"):
    work = "\n".join(f'<div class="job"><h3><a href="{GIT + repo}">{title}</a></h3><p>{html.escape(text)}</p><p class="tools">{tools}</p></div>'
                     for repo, (title, text, tools) in CV.items())
    links = [("Website", HOME)] + [(name, url) for _, name, url in CONTACT if name != "ResearchGate"]
    page = (HERE / "cv.html").read_text(encoding="utf-8")
    for key, value in {"@LINKS": "".join(f'<a href="{url}">{re.sub("^https://(www.)?", "", url).rstrip("/")}</a>' for _, url in links),
                       "@WORK": work, "@COUNT": str(len(PROJECTS)), "@HOME": HOME, "@ICON": SITE_ICON}.items():
        page = page.replace(key, value)
    titles = {p[3]: next(w for w in LANGUAGES if w["code"] == code)["projects"][p[3]][0] if code != "en" else p[1] for p in PROJECTS}
    return cv_page(page, code, titles).replace(" %", "\u00a0%")


def build_cv_pa():
    """The CV in Punjabi for the author's parents: the look of the English page with simpler words."""
    page = (HERE / "cv.html").read_text(encoding="utf-8")
    page = page[:page.index("<body>")] + (HERE / "cv_pa.html").read_text(encoding="utf-8")
    work = "".join(f'<div class="job"><h3><a href="{HOME.rsplit("/", 2)[0]}/{repo}/pa/">{html.escape(PA["projects"][repo][0])}</a></h3><p>{html.escape(PA["projects"][repo][1])}</p></div>'
                   for repo in CV if any(p[3] == repo and p[4] for p in PROJECTS))
    style = """@font-face{font-family:Gurmukhi;src:url(../../fonts/gurmukhi.woff2) format("woff2");font-weight:100 900;font-display:swap;unicode-range:U+0964-0965,U+0A00-0A7F}
body,button,h3 time{font-family:Gurmukhi,Inter,system-ui,sans-serif}body{font-size:19px;line-height:1.75}h1{font-size:clamp(46px,9vw,84px);line-height:1.25;letter-spacing:0}main>h2,dt{font-size:20px}h3{font-size:19px;line-height:1.6}
h3 time{font-size:16px;line-height:30px}h3:has(time){display:block}h3 time{display:block}.bar{flex-wrap:wrap}.bar button{display:inline-flex;align-items:center;gap:8px;font-size:18px}[hidden]{display:none!important}
.bar a,.bar button{font-family:Gurmukhi,Inter,sans-serif;font-size:16px}
@media print{.rd-bar,.rd-note{display:none!important}body{font-size:10pt;line-height:1.5}h3,main>h2,dt{font-size:10.5pt}h3 time{font-size:9pt;line-height:1.5}h1{font-size:28pt}}</style>"""
    style = CV_STYLE.replace("</style>", style)
    for key, value in {"url(../fonts": "url(../../fonts", "</style>": style, '<html lang="en">': '<html lang="pa">', "@HOMEcv/": "@HOMEcv/pa/", "Rajat Kumar: CV": "ਰੱਜਤ ਕੁਮਾਰ: ਪੜ੍ਹਾਈ ਤੇ ਕੰਮ",
                       "One-page CV of Rajat Kumar, M.Sc. student in Power Engineering at BTU Cottbus-Senftenberg: energy system models in Python, GAMS and MATLAB.": "ਰੱਜਤ ਕੁਮਾਰ ਦੀ ਪੜ੍ਹਾਈ, ਨੌਕਰੀ ਤੇ ਪ੍ਰੋਜੈਕਟ, ਸੌਖੀ ਪੰਜਾਬੀ ’ਚ।",
                       "Energy system models in Python, GAMS and MATLAB.": "ਪੜ੍ਹਾਈ, ਨੌਕਰੀ ਤੇ ਪ੍ਰੋਜੈਕਟ, ਸੌਖੀ ਪੰਜਾਬੀ ’ਚ।", "@TOOLBAR@": toolbar("pa"), "@COPY@": COPY_SCRIPT.replace("@W", json.dumps({"copied": CV_WORDS["pa"]["copied"]}, ensure_ascii=False)),
                       "@READER@": reader("pa", "main h1,main p,main h2,main h3,main dt,main dd"), "@WORK": work, "@COUNT": str(len(PROJECTS)), "@HOME": HOME, "@ICON": SITE_ICON}.items():
        page = page.replace(key, value)
    return page.replace(" %", "\u00a0%")


# hub page: the first five are the ones to step through
HUB = {
    "alkaline-electrolysis-plant-balance": "Alkaline plant, part load, heat",
    "high-pressure-aem-stack-design": "AEM stack, hydrogen crossover",
    "metal-hydride-compressor-screening": "Metal hydride, compression",
    "hydrogen-pipeline-vs-onsite-germany": "Pipeline, 100 MW supply, LCOH",
    "electrolyzer-day-ahead-market-2025": "Power market, SMARD prices, LCOH",
    "pem-electrolyzer-model": "PEM cell, stack and plant, control",
    "offshore-wind-hydrogen-water": "Offshore wind, desalination",
    "hydrogen-dri-steel-balance": "Steel, DRI",
    "italy-h2-valley-rail-refueling-opt": "Trains and buses, refuelling",
    "electrolyzer-waste-heat-district-energy": "Waste heat, heat pump",
    "compressed-hydrogen-bunkering": "Filling a vessel, real gas",
    "risk-averse-investment-planner-gams": "GAMS, risk, CVaR",
    "co2-price-investment-gams": "GAMS, CO2 price",
    "solar-hydrogen-microgrid-sizing": "Solar, island grid, battery",
}


TOOLS = json.loads((HERE / "tools.json").read_text(encoding="utf-8"))
TOOLJS, TOOLCSS = ((HERE / name).read_text(encoding="utf-8").strip() for name in ("tool.js", "tool.css"))


# open questions for new work; each one starts where the model of the project stops
WHATIF = {
    "alkaline-electrolysis-plant-balance": "What if measured data from a running plant were used to check the model?",
    "high-pressure-aem-stack-design": "What if a new membrane let much less hydrogen through?",
    "metal-hydride-compressor-screening": "What if the reaction speed of the two alloys were measured?",
    "hydrogen-pipeline-vs-onsite-germany": "What if several cities shared one pipeline?",
    "compressed-hydrogen-bunkering": "What if the hydrogen were cooled before filling?",
    "offshore-wind-hydrogen-water": "What if a full year of measured wind were used?",
    "hydrogen-dri-steel-balance": "What if the unused hydrogen went back into the furnace?",
    "solar-hydrogen-microgrid-sizing": "What if a battery covered the night and hydrogen the cloudy weeks?",
    "electrolyzer-waste-heat-district-energy": "What if the tank were warm at the top and cold at the bottom?",
    "electrolyzer-day-ahead-market-2025": "What if the plant knew only the prices of tomorrow?",
    "pem-electrolyzer-model": "What if the cell aged a little every day?",
    "risk-averse-investment-planner-gams": "What if fuel prices were uncertain too, and not only the demand?",
    "co2-price-investment-gams": "What if batteries could store the wind power?",
    "italy-h2-valley-rail-refueling-opt": "What if real timetables of trains and buses were used?",
}


def spark(tool):
    """Small picture of the curve behind an idea."""
    j = tool["s"][1][3] if len(tool["s"]) > 1 else 0
    v = [row[j] for row in tool["val"]]
    if isinstance(tool["s"][0][2][0], str):
        w = 100 / len(v)
        shape = "".join(f'<rect x="{k * w + w * .2:.1f}" y="{38 - 34 * a / max(v):.1f}" width="{w * .6:.1f}" height="{34 * a / max(v):.1f}" rx="2"/>' for k, a in enumerate(v))
    else:
        x, lo, span = tool["s"][0][2], min(v), (max(v) - min(v)) or 1
        points = " ".join(f"{3 + 94 * (a - x[0]) / (x[-1] - x[0]):.1f},{36 - 31 * (b - lo) / span:.1f}" for a, b in zip(x, v))
        shape = f'<polyline points="{points}"/>'
    return f'<svg viewBox="0 0 100 40" aria-hidden="true">{shape}</svg>'


def strip(entries):
    return "".join(f'<li><button type="button" data-k="{k}">{spark(item["d"])}<span>{html.escape(item["s"])}</span></button></li>' for k, item in enumerate(entries))


SCENES = scenes()
PLAYER = {f"@PLAYER{kind}": (HERE / f"player.{end}").read_text(encoding="utf-8") for kind, end in (("JS", "js"), ("CSS", "css"), ("", "html"))}


def with_player(page):
    for key, value in PLAYER.items():
        page = page.replace(key, value)
    return page


def ideas():
    """Question, answer, links and tool of every project, for the home page and the hub."""
    known = {p[3]: p for p in PROJECTS}
    return [{"w": WHATIF[r], "t": known[r][1], "r": known[r][2], "g": words, "u": GIT + r, "p": f"{GIT}{r}/blob/HEAD/paper/paper.pdf" if known[r][5] else "", "l": f"{WEB}{r}/" if known[r][4] else "", "d": TOOLS[r], "s": SHORT[r].replace("CO2", "CO₂"), "v": SCENES[r][0], "c": SCENES[r][1]} for r, words in HUB.items()]


def carousel_ideas():
    projects = [{**item, "kind": "Project", "note": "Your turn"} for item in ideas()]
    supplements = [
        {"s": f'{item["y"]}: {item["s"]}', "t": item["t"], "r": item["f"][0],
         "w": item["k"], "note": "My check" if item["y"] == "Case study" else "Limits",
         "kind": item["y"], "l": f'hub/#{item["a"]}',
         "u": f'{GIT}energy-modelling-projects/blob/main/{item.get("q", "site/cases.py")}', "d": item["d"]}
        for item in studies() + cases()
    ]
    return projects + supplements


# what each public link shows: icon, name, explanation, address
PROOF = [
    ("orcid", "ORCID", "My researcher ID, 0009-0009-8115-8099.", CONTACT[3][2]),
    ("researchgate", "ResearchGate", "My profile, publications and any listed DOIs.", CONTACT[2][2]),
    ("linkedin", "LinkedIn", "Studies, work experience and posts.", CONTACT[0][2]),
    ("github", "Code on GitHub", "Every project with its full code and history.", CONTACT[1][2]),
    ("check", "Check report", "What I ran again for each project, and what I did not.", GIT + "energy-modelling-projects/blob/main/CHECKS.md"),
    ("cv", "One-page CV", "Education, work experience and skills, also as PDF.", "cv/"),
]
OWN = {"check": '<path d="M9.2 16.6 4.4 11.8l1.7-1.7 3.1 3.1 8.7-8.7 1.7 1.7z"/>', "cv": '<path d="M5 2h9l5 5v15H5zM13 3.5V8h4.5zM8 12h8v1.6H8zm0 4h8v1.6H8z" fill-rule="evenodd"/>'}

def proof(logo_name, name, text, url):
    if logo_name in OWN:
        path = OWN[logo_name]
    else:
        logo = (HERE / "icons" / f"{logo_name}.svg").read_text(encoding="utf-8")
        path = logo[logo.index("<path"):logo.index("</svg>")]
    return f'<li><a href="{url}">{icon(path, 24)}<b>{name}</b><span>{text}</span></a></li>'


def path():
    """The stops with their questions. A project becomes a link to its page."""
    link = lambda to: to if to.startswith("#") else f"{WEB}{to}/"
    return [{"i": key, "n": name, "q": [{**{k: v for k, v in q.items() if k != "to"}, "l": link(q["to"])} for q in questions]} for key, name, questions in PATH]


STOP_ICONS = {
    "power": '<path d="M13 2 4.500 13.500H11L10 22l8.500-11.500H12Z"/>',
    "water": '<path d="M12 2.500S5 10.300 5 15a7 7 0 0 0 14 0c0-4.700-7-12.500-7-12.500Z"/><path d="M9 15.500h6M12 12.500v6" fill="none" stroke="var(--in)" stroke-width="2" stroke-linecap="round"/>',
    "tank": '<path d="M9 2h6v2.500h-1V6h1.500A3.500 3.500 0 0 1 19 9.500v9a3.500 3.500 0 0 1-3.500 3.500h-7A3.500 3.500 0 0 1 5 18.500v-9A3.500 3.500 0 0 1 8.500 6H10V4.500H9Z"/><path d="M8.500 14.500h7" stroke="var(--in)" stroke-width="2"/>',
    "move": '<path d="M2 6h4v3h12V6h4v12h-4v-3H6v3H2Z"/>',
    "use": '<path d="M3 21V9l6 4V9l6 4V3h5l1 18Z"/><path d="M7 17.500h2M12 17.500h2" stroke="var(--in)" stroke-width="2.200"/>',
}


# what clean energy should bring to people: name, sentence, symbol (own drawings)
VALUES = [
    ("Dignity", "Nobody should have to ask for warmth or light.", '<circle cx="12" cy="5" r="2.700"/><path d="M4 5.500 9 11h6l5-5.500M9.500 11v10.500M14.500 11v10.500M9.500 16h5"/>'),
    ("Health", "Clean air matters to everyone who breathes it.", '<path class="hp" d="M12 20.500S3.500 15.500 3.500 9.300A4.600 4.600 0 0 1 12 6.900a4.600 4.600 0 0 1 8.500 2.400c0 6.200-8.500 11.200-8.500 11.200Z"/><path d="M7 12h2.500l1.500-2.500 2 4.500 1.300-2H17"/>'),
    ("Light", "A lamp in the evening gives time to read and to learn.", '<path d="M8.500 15.500a6.500 6.500 0 1 1 7 0V18h-7ZM9.500 21.500h5"/>'),
    ("Fairness", "The costs and the benefits should be shared.", '<path d="M12 3.500v17M7.500 20.500h9M5 6.500h14M5 6.500 2.500 13.500h5ZM19 6.500l-2.500 7h5Z"/>'),
    ("Work", "New plants need skilled people from many trades.", '<path d="M14.500 6.500a4 4 0 0 1 5-3.800l-2.500 2.600 1.700 1.700 2.600-2.500a4 4 0 0 1-5.300 4.900L7.500 18a2.100 2.100 0 0 1-3-3l8.600-8.500Z"/>'),
    ("Peace", "Countries that trade energy fairly need each other.", '<path d="M4 20.500C9 17 13.500 11.500 16.500 4M8 17c-3.500.3-5-1.500-5-4.500 3 0 5 1.500 5 4.500ZM12 12.500c-3.400-.4-4.700-2.400-4.200-5.300 3 .6 4.600 2.400 4.200 5.300ZM11 14c1.500 3 4 3.500 6.500 2.200-1.500-2.700-3.800-3.400-6.500-2.200ZM14.500 8.800c2 2.200 4.300 2.300 6.200.6-1.900-1.900-4.200-2.200-6.200-.6Z"/>'),
]


def people():
    """Six people around a circle. Each button joins the next piece of the ring."""
    at = [(50 + 38 * math.sin(math.radians(60 * k)), 50 - 38 * math.cos(math.radians(60 * k))) for k in range(6)]
    arcs = "".join(f'<path data-arc="{k}" pathLength="1" d="M{x:.2f} {y:.2f}A38 38 0 0 1 {at[(k + 1) % 6][0]:.2f} {at[(k + 1) % 6][1]:.2f}"/>' for k, (x, y) in enumerate(at))
    buttons = "".join(f'<button type="button" class="vb" style="left:{x:.2f}%;top:{y:.2f}%" aria-pressed="false" data-say="{say}"><svg{' class="care"' if 'class="hp"' in icon else ""} width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{icon}</svg><span>{name}</span></button>'
                      for (x, y), (name, say, icon) in zip(at, VALUES))
    return f'<svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="38"/>{arcs}</svg>{buttons}'


def stops():
    return "".join(f'<li class="s{k}"><button type="button" class="st" data-stop="{k}"><svg width="36" height="36" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{STOP_ICONS[key]}</svg></button>'
                   f'<p aria-hidden="true"><b>{name}</b><span>3 questions</span></p></li>' for k, (key, name, _) in enumerate(PATH))


def script_json(data):
    return json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")


def plain(text):
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", text))).replace(" .", ".").replace(" ,", ",").strip()


SPEAKER = '<svg class="spk" aria-hidden="true"><use href="#spk"/></svg>'  # drawn once in template.html


def audio_box(key, title):
    """Listen to the question and the answer. The speaker turns into moving bars while a language plays."""
    names = (("en", "English", "Listen in English"), ("de", "Deutsch", "Auf Deutsch anhören"), ("it", "Italiano", "Ascolta in italiano"), ("pa", "ਪੰਜਾਬੀ", "ਪੰਜਾਬੀ ਵਿੱਚ ਸੁਣੋ"))
    buttons = "".join(f'<button type="button" data-speak="{key}" data-language="{code}" lang="{code}" aria-pressed="false" aria-label="{label}: {html.escape(title)}">{SPEAKER}<span class="bars" aria-hidden="true"><i></i><i></i><i></i></span>{name}</button>'
                      for code, name, label in names)
    return f'<div class="live4 hear" role="group" aria-label="Listen: {html.escape(title)}"><b>{SPEAKER}Listen</b>{buttons}</div>'


PLAY = '<svg width="13" height="14" viewBox="0 0 13 14" aria-hidden="true"><path d="M1.5 1.2v11.6L11.8 7z" fill="currentColor" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg>'
ARROW = '<svg class="ar" width="36" height="36" viewBox="-8 -8 36 36" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 15 15 5M7 5h8v8"/></svg>'


def case_card(c):
    """The same card as for a project. The label says that the project belongs to others, and there is no paper to cite."""
    esc, name, case = html.escape, c["a"], c["y"] == "Case study"
    word = "My check" if case else "Limits"
    code = c.get("q", "site/cases.py" if case else "studies/models.py")
    by = (f"Case study by Rajat Kumar. The project belongs to other companies, and I am not part of it. Facts as of {AS_OF}." if case else
          f"Small model by Rajat Kumar, solved in {c['o']}" + ("." if c["i"].startswith("italy-") else f" on {AS_OF}.") + " A first estimate without a paper.")
    about = f'<span class="sr"> for: {esc(c["t"])}</span>'
    links = (f'<button type="button" class="btn watch" data-watch="{name}">{PLAY}Watch{about}</button>'
             f'<a class="btn" href="{GIT}energy-modelling-projects/blob/main/{code}">View code{about}</a><a class="btn" href="hub/#{name}">Open in the hub{about}</a>')
    hear = audio_box(c["i"], c["t"])
    sources = "".join(f'<li><a href="{url}">{esc(text)}</a></li>' for text, url in c["l"])
    panel = (f'<h2 id="pt" tabindex="-1">{esc(c["s"])}</h2><p class="by">{by}</p>'
             f'<div class="act">{links}</div>{hear}<h3>{esc(c["t"])}</h3><ul class="find">{"".join(f"<li>{esc(x)}</li>" for x in c["f"])}</ul>'
             f'<h3>{word}</h3><p>{esc(c["k"])}</p><h3>{"My model that fits" if case else "Larger model on this topic"}</h3><p><a href="{GIT}{c["r"]}">{esc(c["n"])}</a></p><h3>Sources</h3><ul class="find">{sources}</ul>'
             + related_links(c["r"], include_parent=True))
    return (f'<article class="card" id="{name}" data-t="{"real" if case else "new"} {topics.topic(c["i"])}{" italy" if c["i"] in topics.ITALY else ""}" data-k="{esc(("case study real project " if case else "new small model ") + c["s"] + " " + c["o"])}">'
            f'<div class="hd"><p class="meta"><b>{c["y"]}</b><span>{c["o"]}</span></p>'
            f'<div class="do"><button type="button" class="round" data-save aria-pressed="false" title="Save" aria-label="Save: {esc(c["t"])}">{SAVE}</button>'
            f'<button type="button" class="round" data-share title="Share" aria-label="Share: {esc(c["t"])}">{SHARE}</button></div></div><h4>{esc(c["t"])}</h4><p class="answer"><b>{esc(c["s"])}.</b> {esc(c["f"][0])}</p>'
            f'<div class="case-pic" data-pic="{name}"></div><p class="calc"><b>{word}:</b> {esc(c["k"])}</p><div class="case-tool"></div>'
            f'<div class="act"><button type="button" class="btn main" data-open>Read the {"facts" if case else "results"} and sources{about}</button>{links}</div>{hear}<template>{panel}</template></article>')


def study_group():
    text = "Small models with few inputs, solved with the real power prices of 2025 where prices matter. First estimates, without papers. Try the sliders on each card."
    cards = "\n".join(case_card(c) for c in studies())
    return f'<div class="group" id="new"><div class="head">{LAB}<h3>Thirteen new models</h3><p>{text}</p></div>\n<div class="grid">\n<div class="cols">\n{cards}\n</div></div></div>'


def rounded(x):
    """Three figures at most, with a comma for thousands."""
    digits = max(0, 2 - int(math.floor(math.log10(x))))
    return f"{float(f'{x:.3g}'):,.{digits}f}".rstrip("0").rstrip(".") if digits else f"{float(f'{x:.3g}'):,.0f}"


def size_chart():
    """The projects side by side, with bars from zero and a choice of three units."""
    rows = sizes()
    top = max(r[2] for r in rows)
    units = [("Hydrogen", "t per year"), ("Electricity to make it", "TWh per year"), ("Iron it could make", "t per year")]
    buttons = "".join(f'<button type="button" data-size="{i}" aria-pressed="{"true" if not i else "false"}">{a}</button>' for i, (a, _) in enumerate(units))
    bars = "".join(
        f'<li><p><a href="#case-{a}">{n}</a> <small>{stage}</small></p><div class="sb"><i style="width:{t / top * 100:.3f}%"></i>'
        f'<b data-v="{rounded(t)}|{rounded(twh)}|{rounded(iron)}">{rounded(t)}</b></div></li>' for n, a, t, twh, iron, stage, _ in rows)
    notes = "".join(f"<li>{n}: {source}.</li>" for n, _, _, _, _, _, source in rows)
    return (f'<div class="size" id="size"><h4>How big are they?</h4><p>Planned hydrogen of the five projects that make or import it. Choose what the bars show.</p>'
            f'<div class="chips" role="group" aria-label="Unit of the bars">{buttons}</div><p class="su" aria-live="polite">{units[0][1]}</p><ul class="sizes">{bars}</ul>'
            f'<details><summary>Where the numbers come from</summary><ul class="find">{notes}<li>Electricity: my calculation with {POWER} kWh per kg. Wilhelmshaven would import ammonia, so that electricity would be used abroad, and making ammonia needs more.</li>'
            f'<li>Iron: my calculation with at least {IRON * 1000:.0f} kg of hydrogen per t of iron. Real plants need more, and most of these projects are not planned for steel.</li><li>The core grid is missing because it moves hydrogen and makes none.</li></ul></details></div>')


def case_group():
    text = "These projects belong to other companies. I am not part of them. Each card has linked sources, one calculation of my own and sliders to try."
    cards = "\n".join(case_card(c) for c in cases())
    return f'<div class="group" id="real"><div class="head">{LAB}<h3>Six real projects in Germany and Italy</h3><p>{text}</p></div>\n<div class="grid">\n<div class="cols">\n{cards}\n</div></div>\n{size_chart()}</div>'


def cases():
    """The case studies for the hub: public projects of other companies, each with sources and the own model that fits."""
    return [{"a": "case-" + i, "y": "Case study", "i": i, "s": s, "o": land, "t": t, "f": facts, "k": check, "l": sources, "n": SHORT[repo].replace("CO2", "CO₂"), "v": drawing, "c": steps, "d": CASE_TOOLS[i], "r": repo}
            for i, s, land, t, facts, check, sources, repo, drawing, steps in CASES]


def studies():
    """The small models in studies/, with the same fields as the case studies."""
    code = {"green-hydrogen-cost-sensitivity": "studies/green-hydrogen-cost-sensitivity/lcoh.py",
            "hydrogen-compression-staging": "studies/hydrogen-compression-staging/staging.py",
            "battery-vs-hydrogen-storage": "studies/battery-vs-hydrogen-storage/storage.py",
            **{i: "studies/italy-hydrogen/italy_hydrogen.py" for i in ("italy-solar", "italy-rail", "italy-bus", "italy-vessel", "italy-water")}}
    return [{"a": "study-" + i, "y": "New model", "i": i, "s": s, "o": tools, "t": t, "f": facts, "k": limits, "l": sources, "n": SHORT[repo].replace("CO2", "CO₂"), "v": drawing, "c": steps, "d": STUDY_TOOLS[i], "r": repo, "q": code.get(i, "studies/models.py")}
            for i, s, tools, t, facts, limits, sources, repo, drawing, steps in STUDIES]


AUDIO_TEXT["en"] = {**{p[3]: (p[1], p[2]) for p in PROJECTS}, **{c["i"]: (c["s"], c["f"][0]) for c in cases() + studies()}}


def knowledge():
    """Everything the search on the hub page can answer from: h heading, x sentences, l link, k extra words."""
    papers = json.loads((HERE / "papers.json").read_text(encoding="utf-8"))
    out = []
    for p in ideas():
        repo = p["u"].rsplit("/", 1)[1]
        paper = papers[repo]
        text = [p["r"]] + [r.rstrip(".") + "." for r in paper["results"]] + re.split(r"(?<=[.?!]) (?=[A-Z])", plain(paper["abstract"]))
        out.append({"h": p["t"], "x": list(dict.fromkeys(text)), "l": p["l"] or p["u"], "k": f"{p['g']} {paper['title']} {repo.replace('-', ' ')}"})
    for c in cases():
        out.append({"h": f"Case study: {c['s']}", "x": c["f"] + ["My check: " + c["k"]], "l": f"{HOME}hub/#case-{c['i']}", "k": f"case study real project {c['o']} {c['t']}"})
    for c in studies():
        out.append({"h": f"New model: {c['s']}", "x": c["f"] + ["Limits: " + c["k"]], "l": f"{HOME}hub/#{c['a']}", "k": f"new small model {c['o']} {c['t']}"})
    out.append({"h": "Which software did what", "x": [f"{name}: {text[0].lower() + text[1:]}" for name, text in SOFTWARE_USE], "l": f"{HOME}hub/#software", "k": "software solver tool program used skills"})
    out.append({"h": "What hydrogen costs in the models", "x": [
        "With all German power prices of 2025 known in advance, a flexible electrolyzer brings the cost from 6.24 to 5.84 EUR/kg.",
        "For a large consumer in south-west Germany with wind and solar power only, it is 5.49 EUR/kg by pipeline and 9.40 EUR/kg made on site.",
        "The AEM model gives 6.40 EUR/kg with a stack at 35 bar and 4.71 EUR/kg at 1.5 bar.",
        "Each model has its own assumptions, so these numbers should not be compared with each other."], "l": HOME + "#work", "k": "hydrogen cost price kg", "b": 1})
    for tool in ("Python", "GAMS", "MATLAB"):
        names = [SHORT[p[3]] for p in PROJECTS if tool.lower() in tags(p[0], p[3])]
        out.append({"h": f"Projects with {tool}", "x": [f"{len(names)} of the 14 projects use {tool}.", "They are: " + "; ".join(names) + "."], "l": HOME + "#work", "k": f"software tool program language {tool} {tool}"})
    page = count_words((HERE / "template.html").read_text(encoding="utf-8"))
    for name, text in re.findall(r"<dt>(.*?)</dt><dd>(.*?)</dd>", page, re.S):
        text = plain(re.sub(r"<a [^>]*>(?:Read the CV|See what was run for each project)</a>", "", text).replace("@UPDATED", last_change()))
        out.append({"h": plain(name), "x": re.split(r"(?<=[.?!]) (?=[A-Z])", text), "l": HOME + "#about", "k": ""})
    cv = (HERE / "cv.html").read_text(encoding="utf-8").replace("@COUNT", str(len(PROJECTS)))
    for part in re.split(r"<h2[^>]*>", cv)[1:]:
        name, _, body = part.partition("</h2>")
        lines = [plain(x) for x in re.findall(r"<(?:h3|p|li)[^>]*>(.*?)</(?:h3|p|li)>", body, re.S)]
        lines = [x if x[-1] in ".?!" else x + "." for x in lines if x and "@" not in x]
        if lines and name != "Selected projects":
            out.append({"h": "CV: " + plain(name), "x": lines, "l": HOME + "cv/", "k": "Rajat Kumar CV " + {"Work experience": "job company worked employer", "Education": "study degree university"}.get(name, "")})
    out.append({"h": "Contact", "x": ["You can reach Rajat Kumar on LinkedIn.", "The code is on GitHub, and the research profiles are on ResearchGate and ORCID."], "l": CONTACT[0][2], "k": "write message email reach contact hire"})
    return out


def scene_file(repo):
    """The moving drawing as its own picture, for GitHub pages. It follows the light or dark setting."""
    if repo not in SCENES:
        case = next(c for c in studies() + cases() if c["a"] == repo)
        name, drawing, steps = case["s"], case["v"], case["c"]
    else:
        name, (drawing, steps) = SHORT[repo], SCENES[repo]
    light = "--acc:#0F766E;--amb:#B45309;--pipe:#0284C7;--ink:#0F172A;--mute:#475569;--line:#CBD5E1;--solid:#fff;--plant:#F0F7FA;--on:#fff"
    dark = "--acc:#22d3ee;--amb:#fbbf24;--pipe:#38bdf8;--ink:#e2e8f0;--mute:#a9b6c8;--line:#334155;--solid:#0f172a;--plant:#0b1222;--on:#04212a"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 180" width="960" height="540" font-family="Inter,Segoe UI,Helvetica,Arial,sans-serif">'
            f"<title>{html.escape(name)}</title><desc>{html.escape(' '.join(steps))}</desc>"
            f"<style>svg{{{light}}}@media(prefers-color-scheme:dark){{svg{{{dark}}}}}</style>"
            f'<rect width="320" height="180" rx="12" fill="var(--plant)"/>{drawing}</svg>\n')


def with_bar(shell, code, base, own=False):
    """The toolbar of the home page in the language of this page."""
    head, tabs = hubbar.page_bar(code, base, own, h2(), h2(84), symbols(page_template()), page_template(), "".join(contact(*c) for c in CONTACT), flag, icon, ICON)
    return shell.replace("@BAR@", head).replace("@TABBAR@", tabs + hubbar.CLOSE).replace("@BARCSS@", hubbar.LIGHT)


def hub_answers():
    """The answers of the hub in German, Italian and Punjabi."""
    use = lambda tool: sum(tool in tags(p[0], p[3]) for p in PROJECTS)
    tools = {"py": use("python"), "ga": use("gams"), "ma": use("matlab")}
    return {t["code"]: hubtalk.answers(t["code"], t, [(p[3], p[4]) for p in PROJECTS], studies(), cases(), tools, WEB, GIT, HOME, CONTACT[0][2]) for t in (DE, IT, PA)}


def build_hub():
    page = with_player((HERE / "hub.html").read_text(encoding="utf-8")).replace("@TOOLCSS", TOOLCSS).replace("@TOOLJS", TOOLJS)
    main = (HERE / "template.html").read_text(encoding="utf-8")
    drawing = signs(main)
    for light, tone in (("#0F766E", "var(--acc)"), ("#0369A1", "var(--pipe)"), ("#B45309", "var(--amb)")):
        drawing = re.sub(rf'(fill|stroke)="{light}"', rf'style="\1:{tone}"', drawing)
    cut = drawing.index('<svg class="ring"')
    head, tabs, back = hubbar.toolbar(h2(), h2(84), drawing[:cut], drawing[cut:], symbols(main), main, DOCK, TABS, TOOL_LINKS, "".join(contact(*c) for c in CONTACT), switch("en"), flag("en"), icon, ICON)
    for key, value in {"@HEADER": head, "@TABBAR": tabs, "@BACKHOME": back, "@CELL": cell(), "@BARCSS": hubbar.CSS + hubtalk.CSS + space.HUB, "@ARROWS": space.ARROWS, "@TONGUE": hubtalk.picker(flag), "@TALK": script_json(hubtalk.WORDS), "@SPEECH": (HERE / "reader.js").read_text(encoding="utf-8").split("\n(()=>{")[0].split("\n", 2)[2], "@LOCAL": script_json(hub_answers()), "@SKIP": script_json(hubtalk.SKIP), "@MARK": script_json(hubtalk.MARK), "@ASKBAR": hubbar.ASK, "@VOICE": hubbar.VOICE, "@ICON": SITE_ICON}.items():
        page = page.replace(key, value)
    page = page.replace("</body>", space.SLIDE + "</body>", 1)
    return page.replace("@DATA", script_json(ideas())).replace("@KNOW", script_json(knowledge())).replace("@CASES", script_json(studies() + cases())).replace("@ASOF", AS_OF).replace("@USE", "".join(f"<tr><th scope=\"row\">{name}</th><td>{text}</td></tr>" for name, text in SOFTWARE_USE)).replace("@GIT", GIT).replace("@HOME", HOME).replace(" %", "\u00a0%").replace(" °C", "\u00a0°C")


def last_change():
    y, m, d = max(v["updated"] for v in GITHUB.values()).split("-")
    month = "January February March April May June July August September October November December".split()[int(m) - 1]
    return f"{int(d)} {month} {y}"


def entries(code="en"):
    """All entries of the website once: key, topic, kind, link and name in the language of the page."""
    t = {"de": DE, "it": IT, "pa": PA}.get(code)
    base, out = "../" if t else "", []
    add = lambda key, kind, link, name, own=None: out.append((key, topics.topic(key, own), kind, link, name))
    for topic, _, _, repo, live, _ in PROJECTS:
        link = f"#{repo}" if not t else (f"{WEB}{repo}/{code}/" if live else "" if code == "pa" else GIT + repo)
        add(repo, "project", link, t["projects"][repo][0] if t else SHORT[repo], topic)
    for kind, group in (("company", companies), ("company", companies2), ("company", companies3), ("company", companies4), ("company", companies5), ("company", companies6), ("company", companies7), ("company", companies8), ("thermo", thermo), ("germany", germany)):
        for i in group.IDS:
            add(i, kind, f"{base}{batch.url(group.SLUG, code, '')}#{i.lower()}", group.T[code][i][0])
    for i in batch.IDS:
        add(i, "site", base + batch.url(batch.SLUG[i], code, ""), batch.T[code]["names"][i])
    for kind, items, words in (("model", studies(), "studies"), ("case", cases(), "cases")):
        for c in items:
            add(c["i"], kind, "" if code == "pa" else f'{base}#{c["a"]}', t[words][c["i"]][0] if t else c["s"])
    return out


def top_projects():
    return "".join(f'<section id="topic-{key}"><h3>{html.escape(name)} ({n})</h3><p>{html.escape(text)}</p><ul>{items}</ul></section>'
                   for key, name, text, items, n in topics.groups(entries(), "en"))


WORDS_EN = {68: "Sixty-eight", 40: "Forty", 87: "Eighty-seven", 82: "Eighty-two", 63: "Sixty-three", 35: "Thirty-five", 77: "Seventy-seven", 58: "Fifty-eight", 12: "Twelve", 72: "Seventy-two", 53: "Fifty-three", 52: "Fifty-two", 67: "Sixty-seven", 48: "Forty-eight", 20: "Twenty", 62: "Sixty-two", 43: "Forty-three", 15: "Fifteen", 10: "Ten", 11: "Eleven", 13: "Thirteen", 38: "Thirty-eight", 4: "Four", 28: "Twenty-eight", 47: "Forty-seven", 14: "Fourteen", 16: "Sixteen", 19: "Nineteen", 25: "Twenty-five", 30: "Thirty", 5: "Five", 6: "Six"}


def badge():
    """Small sign for the README files of the projects. They load it from the website, so the number is always current."""
    text = f"{counts()['total']} entries"
    left, right = 58, 12 + round(len(text) * 5.7)
    word = lambda x, w, s: f'<text x="{x}" y="15" fill="#010101" fill-opacity=".3" textLength="{w}">{s}</text><text x="{x}" y="14" textLength="{w}">{s}</text>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{left + right}" height="20" role="img" aria-label="Portfolio: {text}"><title>Portfolio: {text}</title>'
            f'<clipPath id="r"><rect width="{left + right}" height="20" rx="3"/></clipPath><g clip-path="url(#r)"><path fill="#555" d="M0 0h{left}v20H0z"/><path fill="#1f5fa8" d="M{left} 0h{right}v20H{left}z"/></g>'
            f'<g fill="#fff" text-anchor="middle" font-family="Verdana,Geneva,DejaVu Sans,sans-serif" font-size="11">{word(left / 2, left - 12, "portfolio")}{word(left + right / 2, right - 12, text)}</g></svg>\n')


def counts():
    """Every number on the home page, derived from the data."""
    new = len(batch.IDS)
    mine = len(PROJECTS) + new + len(germany.IDS) + len(thermo.IDS) + len(companies.IDS) + len(companies2.IDS) + len(companies3.IDS) + len(companies4.IDS) + len(companies5.IDS) + len(companies6.IDS) + len(companies7.IDS) + len(companies8.IDS)
    return {"mine": mine, "new_models": len(STUDIES), "batch": new, "cases": len(CASES), "total": mine + len(STUDIES) + len(CASES),
            "paged": sum(bool(p[4]) for p in PROJECTS) + new, "germany": len(germany.IDS), "thermo": len(thermo.IDS), "companies": len(companies.IDS) + len(companies2.IDS) + len(companies3.IDS) + len(companies4.IDS) + len(companies5.IDS) + len(companies6.IDS) + len(companies7.IDS) + len(companies8.IDS)}


def count_words(page):
    c, w = counts(), WORDS_EN.__getitem__
    for key, value in {"@QTOTAL": w(c["total"]), "@MINEL": w(c["mine"]), "@MINE": w(c["mine"]), "@NBATCH": w(c["batch"]).lower(), "@NGERMANY": w(c["germany"]).lower(), "@NCOMPANIES": w(c["companies"]).lower(), "@NTHERMO": w(c["thermo"]).lower(), "@NEWML": w(c["new_models"]).lower(), "@NEWM": w(c["new_models"]).lower(), "@CASEL": w(c["cases"]).lower(), "@CASEN": w(c["cases"]), "@PAGED": w(c["paged"])}.items():
        page = page.replace(key, value)
    return page


STUDY_SETS = (germany, thermo, companies, companies2, companies3, companies4, companies5, companies6, companies7, companies8)


def repository_list(code):
    """The list of all project repositories for the README in one language."""
    words = {w["code"]: w for w in LANGUAGES}.get(code)
    projects = [(p[3], words["projects"][p[3]][0] if words else p[1]) for p in PROJECTS]
    return repositories.readme_section(code, projects, lambda i: next(s.T[code][i][0] for s in STUDY_SETS if i in s.IDS))


def with_repositories(text, code):
    """Puts the list into a README: at its marks, or in front of the first heading."""
    new, a, b = repository_list(code), repositories.START, repositories.END + "\n\n"
    if a in text:
        return text[:text.index(a)] + new + text[text.index(b) + len(b):]
    i = text.index("\n## ") + 1
    return text[:i] + new + text[i:]


def build():
    c = counts()
    batch.COUNTS = {"total": c["total"], "new": c["batch"], "pages": c["paged"], "cases": c["cases"]}
    small = [(topics.topic(c["i"]), c["i"]) for c in studies() + cases()]
    count = {k: sum(k in tags(p[0], p[3]) for p in PROJECTS) + sum(k == t or k == "italy" and i in topics.ITALY for t, i in small) for k in NAMES}
    button = '<button type="button" data-f="{}" aria-pressed="{}">{} <small>{}</small></button>'
    chips = button.format("all", "true", "All", len(PROJECTS) + len(CASES) + len(STUDIES)) + "".join(button.format(k, "false", name, count[k]) for k, name in NAMES.items()) + button.format("new", "false", "New models", len(STUDIES)) + button.format("real", "false", "Real projects", len(CASES)) + button.format("saved", "false", "Saved", 0).replace("<button", "<button hidden", 1)
    page = (HERE / "template.html").read_text(encoding="utf-8")
    page = page.replace("@REPOS", str(len(PROJECTS) + len(repositories.OWN)))
    page = with_player(page)
    carousel = carousel_ideas()
    moving = [{"r": p[3], "s": SHORT[p[3]].replace("CO2", "CO₂"), "t": p[1], "v": SCENES[p[3]][0], "c": SCENES[p[3]][1]} for p in PROJECTS]
    moving += [{"r": c["a"], "s": c["s"], "t": c["t"], "v": c["v"], "c": c["c"], "d": c["d"]} for c in studies() + cases()]
    drawing = signs(page)
    cut = drawing.index("<svg class=\"ring\"")
    for key, value in {"@GITHUB": hubbar.github("en", "round"), "@HERO": hero({p[3]: p[4] for p in PROJECTS}), "@START": start("en"), "@TIERS": TIERS.format(core=len(PROJECTS), papers=WORDS_EN[sum(bool(p[5] and p[4]) for p in PROJECTS)], lab=counts()["total"] - len(PROJECTS)), "@NEWYEAR": new_year("en"), "@H2SIGN": h2(), "@H2BIG": h2(84), "@YEAR27": year_section(), "@ICON": SITE_ICON, "@FUNDING": funding(FUNDING), "@LISTEN": listen_button("en", "btn"), "@READER": reader("en"), "@HAND": drawing[:cut], "@RING": drawing[cut:], "@ALTERNATES": alternates(), "@SWITCH": switch("en"), "@FLAGEN": flag("en"), "@OFFICIAL": official_links(OFFICIAL_EN).replace("</a>", ARROW + "</a>"), "@MOVING": script_json(moving), "@TOOLCSS": TOOLCSS, "@STRIP": strip(carousel), "@TOPPROJECTS": top_projects(), "@PATH": script_json(path()), "@STOPS": stops(), "@PEOPLE": people(), "@PROOF": "".join(proof(*p) for p in PROOF), "@TESTS": "".join(f'<li><a href="{GIT}{p[3]}/actions">{SHORT[p[3]]}</a></li>' for p in PROJECTS), "@PAPERS": "".join(f'<li><a href="{GIT}{p[3]}/blob/HEAD/paper/paper.pdf">{SHORT[p[3]]}</a></li>' for p in PROJECTS if p[5]), "@STREET": (HERE / "street.js").read_text(encoding="utf-8").strip(), "@TOOLJS": TOOLJS, "@TOOLS": script_json([{k: v for k, v in x.items() if k not in ("v", "c")} for x in carousel]), "@CHIPS": chips, "@DISCOVERY": discovery(), "@GROUPS": "\n".join([*(group(*g) for g in GROUPS), study_group(), case_group()]), "@CONTACT": "".join(contact(*c) for c in CONTACT),
                       "@DOCK": top_bar(), "@CELL": cell("wrap"),
                       "@TABS": "".join(f'<a href="#{to}">{icon(ICON[k], 23)}<span>{name}</span></a>' for k, name, to in TABS),
                       "@ALL": "".join(f'<li><a href="{(WEB if live else GIT) + repo}{"/" if live else ""}"><span>{SHORT[repo]}</span>{ARROW}</a></li>' for _, _, _, repo, live, _ in PROJECTS),
                       "@CASELIST": "".join(f'<li><a href="#case-{c["i"]}"><span>{c["s"]}</span>{ARROW}</a></li>' for c in cases()),
                       "@STUDYLIST": "".join(f'<li><a href="#{c["a"]}"><span>{c["s"]}</span>{ARROW}</a></li>' for c in studies()),
                       "@DROP": "".join(f'<a href="#{to}">{icon(ICON[k], 20)}{name}</a>' for k, name, to in DOCK) + "<hr>" + "".join(f'<a href="{to}">{icon(ICON[k], 20)}{name}</a>' for k, name, to in TOOL_LINKS) + "<hr>" + "".join(contact(*c) for c in CONTACT),
                       "@SOFTWARE": "".join(software(*s) for s in SOFTWARE),
                       "@SKILLS": "\n".join(skill(*s) for s in SKILLS),
                       "@FOOTPROOF": "".join(f'<li><a href="{html.escape(url, quote=True)}"><b>{html.escape(name)}</b><span>{html.escape(text)}</span></a></li>' for name, text, url in [("GitHub profile", "Repositories and public activity.", CONTACT[1][2]), *((name, text, url) for _, name, text, url in PROOF), ("Test runs", "Find the project checks.", "#how")]),
                       "@AUDIO_DATA": json.dumps(AUDIO_TEXT, ensure_ascii=False, separators=(",", ":")),
                       "@TOPICS": topics.counters(entries(), "en"), "@SUMTOPIC": topics.total(entries(), "en"), "@BATCH": companies.overview("en", "") + companies2.overview("en", "") + companies3.overview("en", "") + companies4.overview("en", "") + companies5.overview("en", "") + companies6.overview("en", "") + companies7.overview("en", "") + companies8.overview("en", "") + thermo.overview("en", "") + germany.overview("en", "") + batch.overview("en", ""),
                       "@UPDATED": last_change(),
                       "@JSONLD": json_ld(),
                       "@PLANTBAND": plant.band("en", ""),
                       "@PRICES": json.dumps(prices(), separators=(",", ":"))}.items():
        page = page.replace(key, value)
    page = simscape.add(page, "en", '<section class="wrap split" id="skills">')
    page = page.replace('<section class="wrap" id="simscape">', programs.section("en") + '\n<section class="wrap" id="simscape">', 1)
    page = count_words(page)
    return space.home(page).replace(" %", "\u00a0%")


# Copied text takes its source with it. Short selections, code and input fields stay as they are.
REFERENCE = """document.addEventListener('copy',e=>{const s=String(getSelection()).trim(),n=e.target.closest?e.target:e.target.parentElement;if(s.length<40||!e.clipboardData||n&&n.closest('input,textarea,pre,code'))return;const c=n&&n.closest('.card[id]'),h=c&&c.querySelector('h4'),u=document.querySelector('link[rel=canonical]').href;e.clipboardData.setData('text/plain',s+'\\n\\n@WORD: Rajat Kumar, "'+(h?h.textContent.trim():'Energy and power systems modelling portfolio')+'", '+u+(h?'#'+c.id:''));e.preventDefault()})"""


SCROLL_WORDS = {"en": ("Scroll controls", "Scroll to top", "Scroll to bottom"), "de": ("Scrollsteuerung", "Nach oben", "Nach unten"),
                "it": ("Controlli di scorrimento", "Vai in alto", "Vai in fondo"), "pa": ("ਸਕ੍ਰੌਲ ਬਟਨ", "ਉੱਪਰ ਜਾਓ", "ਹੇਠਾਂ ਜਾਓ")}
SCROLL_CSS = ("<style>.sx{position:fixed;z-index:19;right:max(12px,env(safe-area-inset-right));bottom:var(--sxb,18px);display:flex;flex-direction:column;align-items:center;width:48px;padding:2px 0;border-radius:24px;"
              "background:rgba(255,255,255,.88);border:1px solid rgba(255,255,255,.9);box-shadow:0 0 0 1px rgba(15,23,42,.08),0 10px 24px -10px rgba(12,74,110,.5);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);transition:opacity .25s,visibility .25s}"
              ".sx[hidden]{display:none}.sx button{all:unset;box-sizing:border-box;width:44px;height:44px;display:flex;align-items:center;justify-content:center;border-radius:22px;color:#0F766E;cursor:pointer;transition:opacity .2s,visibility .2s,transform .2s}"
              ".sx button:hover{background:rgba(15,118,110,.12)}.sx button:focus-visible{outline:3px solid #0369A1;outline-offset:-3px}.sx button.off{display:none}.sx button:active{transform:scale(.92)}"
              ".sx svg{display:block}.sx .tk{width:44px;height:44px}.sx .bb{animation:sxb 2.6s ease-in infinite}@keyframes sxb{0%{transform:translateY(7px);opacity:0}25%{opacity:.9}100%{transform:translateY(-7px);opacity:0}}"
              "@media(prefers-reduced-motion:reduce){.sx,.sx button{transition:none}.sx .bb{animation:none;opacity:0}}@media(forced-colors:active){.sx{border-color:CanvasText;background:Canvas}.sx button{color:ButtonText}}"
              "@media print{.sx{display:none}}</style>")
SCROLL_JS = ("(()=>{const x=document.getElementById('h2sx'),u=document.getElementById('h2sxu'),d=document.getElementById('h2sxd'),L=document.getElementById('h2sxl'),t=document.querySelector('.tabs'),m=matchMedia('(prefers-reduced-motion:reduce)'),C=2*Math.PI*19;"
             "let k=0,c=0;const end=()=>document.documentElement.scrollHeight-innerHeight,go=(z,n)=>{c=n?c+1:0;scrollTo({top:z?end():0,behavior:n||m.matches?'auto':'smooth'});clearTimeout(k);k=setTimeout(()=>{if(c<8&&Math.abs(scrollY-(z?end():0))>2)go(z,1)},n?150:1200)};u.onclick=()=>go(0);d.onclick=()=>go(1);"
             "function f(){const e=document.documentElement,r=e.scrollHeight-innerHeight,y=scrollY,p=r>0?Math.min(1,Math.max(0,y/r)):0;x.hidden=r<240;"
             "u.classList.toggle('off',y<80);d.classList.toggle('off',r-y<80);L.setAttribute('height',String(Math.round(34*(1-p))));L.setAttribute('y',String(5+34*(1-p)));"
             "document.getElementById('h2sxr').style.strokeDashoffset=String(C*(1-p));"
             "const h=t&&getComputedStyle(t).display!=='none'?t.offsetHeight:0;x.style.setProperty('--sxb',h?h+14+'px':'calc(18px + env(safe-area-inset-bottom))')}"
             "addEventListener('scroll',f,{passive:true});addEventListener('resize',f);f();setTimeout(f,600)})()")


def top_bar():
    """The links of the top bar, all in the same plain style."""
    return "".join(f'<a href="#{to}"><span>{name}</span></a>' for _, name, to in DOCK)


def scroll_control(page):
    """A small pill on every page: jump to the top or the bottom, with a tank that fills as the reader moves down."""
    code = re.search(r'<html lang="(\w+)"', page)[1]
    group, top, bottom = (html.escape(w) for w in SCROLL_WORDS[code])
    arrow = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{}"/></svg>'
    tank = ('<svg class="tk" viewBox="0 0 44 44" aria-hidden="true" focusable="false"><defs><clipPath id="h2sxc"><circle cx="22" cy="22" r="17"/></clipPath></defs>'
            '<circle cx="22" cy="22" r="19" fill="none" stroke="#CBD5E1" stroke-width="2.4"/><circle id="h2sxr" cx="22" cy="22" r="19" fill="none" stroke="#0F766E" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="119.4" stroke-dashoffset="119.4" transform="rotate(-90 22 22)"/>'
            '<g clip-path="url(#h2sxc)"><rect id="h2sxl" x="5" y="39" width="34" height="0" fill="#0369A1" opacity=".3"/><circle class="bb" cx="17" cy="33" r="1.7" fill="#0369A1"/><circle class="bb" cx="26" cy="31" r="1.2" fill="#0F766E" style="animation-delay:1.1s"/></g>'
            '<text x="22" y="26" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="11" font-weight="700" fill="#0F172A">H<tspan font-size="7" dy="2">2</tspan></text></svg>')
    markup = (f'<div class="sx" id="h2sx" data-gas="12" role="group" aria-label="{group}" hidden><span class="gas" aria-hidden="true"></span>'
              f'<button type="button" id="h2sxu" class="off" aria-label="{top}" title="{top}">{arrow.format("m6 15 6-6 6 6")}</button>{tank}'
              f'<button type="button" id="h2sxd" aria-label="{bottom}" title="{bottom}">{arrow.format("m6 9 6 6 6-6")}</button></div>')
    return page.replace("</head>", SCROLL_CSS + bubbles.CSS + "</head>", 1).replace("</body>", markup + f"<script>{SCROLL_JS}</script><script>{bubbles.JS}</script></body>", 1)


SHAKE_CSS = ("<style>" + hubbar.WHO + ".h2s{overflow:visible}.h2s.shk .hsm{animation:hms 1.1s ease-in-out}.h2s .hsa .hsm{transform-origin:9px 18px;--r:19deg}.h2s .hsb .hsm{transform-origin:23px 18px;--r:-19deg}.h2s.shk .hsa{animation:lean 1.1s ease-in-out;--l:1.5deg}.h2s.shk .hsb{animation:lean 1.1s ease-in-out;--l:-1.5deg}"
             ".h2s .hsa{transform-origin:9px 27px}.h2s .hsb{transform-origin:23px 27px}.h2s.shk .hsh{animation:nod 1.1s ease-in-out}"
             "@keyframes hms{0%,100%{transform:none}12%,46%,80%{transform:rotate(calc(-1*var(--r)))}29%,63%{transform:rotate(var(--r))}}@keyframes lean{0%,100%{transform:none}20%,80%{transform:rotate(var(--l))}}@keyframes nod{0%,100%,40%,80%{transform:none}20%,60%{transform:translateY(1px)}}"
             ".idt .h2s{cursor:pointer;touch-action:manipulation}.ring,.unity,.solidarity,.care{overflow:visible}.ring .wk{transform-origin:15.4px 9.7px}.ring.popup .wk{animation:wink 1.3s ease-in-out .35s}.unity>path{transform-origin:12px 12px}.unity.popup>path{animation:clasp 1.15s ease-in-out .1s}.ring>path{transform-origin:12px 13.4px}.ring.popup>path{animation:laugh 1.3s ease-in-out .15s}.ring>circle{transform-origin:12px 12px}.ring.popup>circle{animation:glow 1.3s ease-out .1s}.sk path{opacity:0;fill:none;stroke-width:1.9;stroke-linecap:round;transform-origin:12px 12px}.unity .sk path{stroke:#F59E0B}.ring .sk path{stroke:#F472B6}.popup>.sk path{animation:spark 1s ease-out calc(.25s + var(--n,0)*.05s)}@keyframes clasp{0%,100%{transform:none}14%,42%,70%{transform:translateY(-2.3px) rotate(-7deg)}28%,56%,84%{transform:translateY(2.3px) rotate(6deg)}}@keyframes laugh{0%,100%{transform:none}15%,45%,75%{transform:scale(1.16,1.34)}30%,60%{transform:scale(.94,.8)}}@keyframes glow{0%,100%{fill:#FCD34D}40%{fill:#FDE68A}}@keyframes spark{0%{opacity:0;transform:scale(.72)}30%{opacity:1}100%{opacity:0;transform:scale(1.42)}}@keyframes wink{0%,60%,100%{transform:none}15%,45%{transform:scaleY(.14)}}"
             ".care .hp{transform-origin:12px 12px;transition:fill .25s,stroke .25s}.care.popup .hp,.care.red .hp{fill:#DC2626;stroke:#DC2626}.sym li:has(.care),svg.care{cursor:pointer;touch-action:manipulation}.care .hp+path{transition:stroke .25s}.care.red .hp+path{stroke:#fff}.care .rp{fill:none;stroke-width:1.8;stroke:#DC2626;opacity:0;transform-origin:12px 12px}.care .lv{fill:#DC2626;stroke:none}.care .lv path{opacity:0}.thx .care.red .hp{stroke:#fff}.thx .care .rp{stroke:#FECACA}.thx .care .lv{fill:#FECACA}.care .fg{stroke-linejoin:round;fill:#C98A5B;stroke:#431407;stroke-width:1.1;opacity:0}"
             ".care.love{--w:.62s}.care.love.tap{--w:0s}.care.love .hp{animation:hbeat 1.5s ease-in-out var(--w),blush .3s linear var(--w) both}.care.love .rp{animation:ripple .8s ease-out var(--w)}.care.love .lv path{animation:float 1.5s ease-out calc(var(--w) + .15s)}.care.love .lv g:nth-child(2) path{animation-delay:calc(var(--w) + .3s)}.care.love .lv g:nth-child(3) path{animation-delay:calc(var(--w) + .45s)}.care.love:not(.tap) .fg{animation:touch 1.5s ease-in-out}"
             "@keyframes hbeat{0%,40%,80%,100%{transform:none}5%{transform:scale(.8)}18%,58%{transform:scale(1.34)}28%,68%{transform:scale(1.06)}}@keyframes blush{0%{fill:transparent;stroke:currentColor}100%{fill:#DC2626}}@keyframes ripple{0%{opacity:.7;transform:scale(.5)}100%{opacity:0;transform:scale(2)}}@keyframes float{0%{opacity:0;transform:none}20%{opacity:1}100%{opacity:0;transform:translateY(-13px) scale(1.25)}}@keyframes touch{0%{opacity:0;transform:translateY(14px)}22%{opacity:1}40%,50%{opacity:1;transform:none}100%{opacity:0;transform:translateY(12px)}}"
             ".sgn{box-sizing:border-box;width:48px;height:48px;flex:none!important;margin-inline:0!important;border-radius:50%;border:1px solid rgba(255,255,255,.9);background:radial-gradient(120% 90% at 30% 8%,rgba(255,255,255,.95),rgba(255,255,255,.42) 46%,rgba(255,255,255,.66));box-shadow:inset 0 1.5px 1px #fff,inset 0 -6px 10px -6px rgba(255,255,255,.95),0 0 0 1px rgba(15,23,42,.1),0 9px 20px -9px rgba(12,74,110,.45);-webkit-backdrop-filter:blur(9px) saturate(190%);backdrop-filter:blur(9px) saturate(190%);transition:transform .2s}"
             ".sgn svg{width:24px!important;height:24px!important}.sgn:active{transform:scale(.92)}@media(prefers-contrast:more){.sgn{background:#fff;border-color:#64748B}}"
             ".hm{display:inline-flex;align-items:center;gap:7px;min-height:44px;padding:0 14px;border-radius:22px;background:#115E59;color:#fff!important;font-size:15px;font-weight:650;line-height:1;text-decoration:none!important;white-space:nowrap}.hm:hover{background:#0B4F4A}.hm:focus-visible{outline:3px solid #0369A1;outline-offset:2px}"
             "@media(prefers-reduced-motion:reduce){.h2s.shk *,.ring.popup *,.unity.popup *,.care *{animation:none!important;transition:none}.sgn{transition:none}}</style>")
SHAKE_JS = ("(()=>{const play=s=>{s.classList.remove('shk');void s.getBoundingClientRect();s.classList.add('shk')};document.querySelectorAll('.h2s').forEach(s=>{const h=s.closest('button,a,summary,strong')||s;h.addEventListener('pointerenter',()=>play(s));"
            "h.addEventListener('focusin',()=>play(s));s.addEventListener('pointerdown',()=>{play(s);if(navigator.vibrate)navigator.vibrate([12,60,12,60,12])})});"
            "const calm=matchMedia('(prefers-reduced-motion:reduce)'),love=(e,d,tap)=>setTimeout(()=>{e.classList.remove('love','tap','red');void e.getBoundingClientRect();e.classList.add(...(tap?['love','tap','red']:['love','red']))},d||0),pop=(e,d,tap)=>{if(e.matches('.care'))return love(e,d,tap);if(calm.matches)return;e.classList.remove('popup');void e.getBoundingClientRect();e.classList.add('popup');"
            "e.animate([{transform:'scale(1)'},{transform:'scale(.55)',offset:.18},{transform:'scale(1.55) rotate(-8deg)',offset:.45},{transform:'scale(.9) rotate(5deg)',offset:.66},{transform:'scale(1.12)',offset:.83},{transform:'scale(1)'}],{duration:760,delay:d||0,easing:'ease-out'})};"
            "document.querySelectorAll('svg.care').forEach(e=>e.insertAdjacentHTML('beforeend','<circle class=\"rp\" cx=\"12\" cy=\"12\" r=\"9\"/><g class=\"lv\"><g transform=\"translate(5 3)\"><path d=\"M2.6 1c0 1.7-2.6 3.3-2.6 3.3S-2.6 2.7-2.6 1a1.35 1.35 0 0 1 2.6-.5A1.35 1.35 0 0 1 2.6 1Z\"/></g><g transform=\"translate(12 0)\"><path d=\"M2.6 1c0 1.7-2.6 3.3-2.6 3.3S-2.6 2.7-2.6 1a1.35 1.35 0 0 1 2.6-.5A1.35 1.35 0 0 1 2.6 1Z\"/></g><g transform=\"translate(19 3)\"><path d=\"M2.6 1c0 1.7-2.6 3.3-2.6 3.3S-2.6 2.7-2.6 1a1.35 1.35 0 0 1 2.6-.5A1.35 1.35 0 0 1 2.6 1Z\"/></g></g><g class=\"fg\"><path transform=\"translate(12.5 13) rotate(-14)\" d=\"M-1.9 1.4a1.9 1.9 0 0 1 3.8 0V7l5 .9a2.4 2.4 0 0 1 2 2.7l-.8 4.6a2.6 2.6 0 0 1-2.6 2.2H1.6a3 3 0 0 1-2.4-1.2l-3.8-4.9a1.5 1.5 0 0 1 2.2-2l.5.5Z\"/></g>'));document.querySelectorAll('svg.unity,svg.ring').forEach(e=>e.insertAdjacentHTML('beforeend','<g class=\"sk\">'+[-90,-38,14,166,218].map((a,n)=>{const r=a*Math.PI/180,x=Math.cos(r),y=Math.sin(r);return'<path style=\"--n:'+n+'\" d=\"M'+(12+x*10.6).toFixed(1)+' '+(12+y*10.6).toFixed(1)+'L'+(12+x*13).toFixed(1)+' '+(12+y*13).toFixed(1)+'\"/>'}).join('')+'</g>'));const q='.h2s,.unity,.ring,.solidarity,.care,.sgn svg,.sym svg';document.querySelectorAll(q).forEach(e=>{const h=e.closest('.sgn,.sym li,.vb')||e;h.addEventListener('pointerenter',()=>pop(e));h.addEventListener('pointerdown',()=>pop(e,0,1));h.addEventListener('focusin',()=>pop(e))});"
            "const all=s=>{const a=document.querySelectorAll(s+' .h2s');a.forEach(play);[...document.querySelectorAll(s)].forEach(r=>r.querySelectorAll(q).forEach((e,i)=>pop(e,150+i*130)))};"
            "[7000,14000].forEach(t=>setTimeout(()=>{if(!document.hidden)document.querySelectorAll('header .unity,header .ring').forEach((e,i)=>pop(e,i*260))},t));setTimeout(()=>all('header'),1200);if(window.IntersectionObserver){const o=new IntersectionObserver(a=>a.forEach(x=>{if(x.isIntersecting){o.unobserve(x.target);love(x.target,400)}}),{threshold:1});document.querySelectorAll('svg.care').forEach(e=>{if(!e.closest('header,dialog'))o.observe(e)})}const w=document.querySelector('.nav .who'),I=document.getElementById('idc');if(w&&I){const t=n=>calm.matches?0:n;w.addEventListener('toggle',()=>{if(!w.open)return;all('.nav .who');setTimeout(()=>{if(w.open&&!I.open){I.showModal();setTimeout(()=>all('.idc'),250)}},t(600))});I.addEventListener('close',()=>{w.classList.add('bye');setTimeout(()=>{w.open=false;w.classList.remove('bye')},t(300))});I.addEventListener('click',e=>{if(e.target===I||e.target.closest('#idx,a[href*=\"#\"]'))I.close()})}})()")


def handshake(page):
    """The two people in the sign shake hands: once after loading, and when somebody points at, focuses or taps the sign."""
    if 'class="h2s"' not in page:
        return page
    return page.replace("</head>", SHAKE_CSS + "</head>", 1).replace("</body>", f"<script>{SHAKE_JS}</script></body>", 1)


def protect(page):
    """Content security policy: only the scripts of this page may run, and nothing is loaded from other servers.
    The only exception is the button Check this page, which reads the public code on GitHub when somebody presses it.
    It also links the app files, so that the website can be installed and opened without internet."""
    page = describe(flags(handshake(scroll_control(page))))
    up = "../../" if "url(../../fonts" in page else "../" if "url(../fonts" in page else ""
    page = page.replace("</body>", f"<script>if('serviceWorker'in navigator&&location.protocol!=='file:')navigator.serviceWorker.register('{up}sw.js',{{scope:'{up or './'}'}}).catch(()=>{{}})</script></body>")
    word = {"en": "Source", "de": "Quelle", "it": "Fonte", "pa": "ਸਰੋਤ"}[re.search(r'<html lang="(\w+)"', page)[1]]
    if "modelling-projects/cv/" not in re.search(r'rel="canonical" href="([^"]*)"', page)[1]:
        page = page.replace("</body>", f"<script>{REFERENCE.replace('@WORD', word)}</script></body>")
    codes = [base64.b64encode(hashlib.sha256(s.encode("utf-8")).digest()).decode() for s in re.findall(r"<script>(.*?)</script>", page, re.S)]
    rules = ("default-src 'none'; script-src " + (" ".join(f"'sha256-{c}'" for c in codes) or "'none'")
             + "; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'; connect-src 'self'" + (" https://raw.githubusercontent.com" if 'id="chk"' in page else "") + "; manifest-src 'self'; worker-src 'self'; base-uri 'none'; form-action 'none'")
    head = '<meta charset="utf-8">'
    if page.count(head) != 1:
        raise ValueError("the page needs exactly one charset line")
    return page.replace(head, f'{head}<meta http-equiv="Content-Security-Policy" content="{rules}"><meta name="referrer" content="strict-origin-when-cross-origin"><link rel="manifest" href="{up}manifest.webmanifest"><link rel="apple-touch-icon" href="{up}icons/180.png">')


def write_batch_pages(docs, shell, parents):
    """One page per project P26 to P30, the paper and the studies P31 to P35, TC-01 to TC-04 and C01 to C40, in four languages, in the shell of the short pages."""
    for slug, code, title, desc, main in batch.pages() + germany.pages() + thermo.pages() + companies.pages() + companies2.pages() + companies3.pages() + companies4.pages() + companies5.pages() + companies6.pages() + companies7.pages() + companies8.pages() + plant.pages():
        base = "../" if code == "en" else "../../"
        path = batch.url(slug, code, "")
        words = {"de": LANGUAGES[0], "it": LANGUAGES[1], "pa": PA}.get(code)
        src = parents if code == "pa" else shell
        src = src.replace("@LISTEN@", listen_button(code)).replace("@READER@", "").replace("@NEWYEAR@", "")
        src = with_bar(src, code, base)
        page = src[:src.index('<main id="main">')] + '<main id="main">' + main(code, base) + "</main>" + src[src.index('<footer class="w">'):src.index("</script>", src.index("</footer>")) + 9] + "</body></html>"
        page = page.replace("@URL@@CODE@/", "@URL@" + path).replace("@ALT@", batch.alternates(slug)).replace("@SWITCH@", batch.switch_for(slug, code)).replace("../fonts", base + "fonts")
        t = {"code": code, "locale": {"en": "en_GB", "de": "de_DE", "it": "it_IT", "pa": "pa_IN"}[code], "title": title, "desc": desc,
             "skip": batch.T[code]["skip"], "langs": batch.T[code]["langs"], "contact": batch.T[code]["contact"], "note": plant.T[code]["foot"] if slug == plant.SLUG else batch.T[code]["note"]}
        for k, v in t.items():
            page = page.replace("@T_" + k.upper() + "@", html.escape(v))
        page = page.replace("@CODE@", code).replace("@LOCALE@", t["locale"]).replace("@URL@", "https://errajat060.github.io/energy-modelling-projects/").replace("@ICON@", SITE_ICON)
        page = page.replace("@CONTACTS@", "".join(f'<a href="{c[2]}">{c[1]}</a>' for c in CONTACT))
        if slug == plant.SLUG:
            page = page.replace("</body>", f"<script>{plant.script(code, plant.market())}</script></body>", 1)
        out = docs / batch.url(slug, code, "")
        out.mkdir(parents=True, exist_ok=True)
        (out / "index.html").write_text(protect(page), encoding="utf-8")


def page_template():
    return (HERE / "template.html").read_text(encoding="utf-8")


if __name__ == "__main__":
    out = HERE.parent / "docs" / "index.html"
    out.write_text(protect(build()), encoding="utf-8")
    cv = out.parent / "cv" / "index.html"
    cv.parent.mkdir(exist_ok=True)
    cv.write_text(protect(build_cv()), encoding="utf-8")
    for code in ("de", "it"):
        (cv.parent / code).mkdir(exist_ok=True)
        (cv.parent / code / "index.html").write_text(protect(build_cv(code)), encoding="utf-8")
    (cv.parent / "pa").mkdir(exist_ok=True)
    (cv.parent / "pa" / "index.html").write_text(protect(build_cv_pa()), encoding="utf-8")
    hub = out.parent / "hub" / "index.html"
    hub.parent.mkdir(exist_ok=True)
    hub.write_text(protect(build_hub()), encoding="utf-8")
    shell = (HERE / "short.html").read_text(encoding="utf-8")
    parents = (HERE / "parents.html").read_text(encoding="utf-8").replace("@BUBBLE@", bubbles.button("pa")).replace("@READER@", reader("pa")).replace("@HERO@", hero({p[3]: p[4] for p in PROJECTS}, "pa")).replace("@MAPSCRIPT@", shell[shell.index("<script>"):shell.index("</script>") + 9])
    for words in LANGUAGES:
        short = out.parent / words["code"] / "index.html"
        short.parent.mkdir(exist_ok=True)
        text = space.language(short_page(words, with_bar(parents if words["code"] == "pa" else shell.replace("@LISTEN@", listen_button(words["code"])).replace("@READER@", reader(words["code"])).replace("@NEWYEAR@", new_year(words["code"])).replace("@HERO@", hero({p[3]: p[4] for p in PROJECTS}, words["code"]) + start(words["code"])), words["code"], "../", True), (HERE / "template.html").read_text(encoding="utf-8"), PROJECTS, prices(), [c[1:] for c in CONTACT], entries(words["code"])), words["code"])
        text = simscape.add(text, words["code"], '<section id="checks">', "../")
        text = text.replace('<section id="simscape">', programs.section(words["code"]) + '\n<section id="simscape">', 1).replace("@PLANTBAND@", plant.band(words["code"], "../"))
        short.write_text(protect(text), encoding="utf-8")
        (HERE.parent / f"README.{words['code']}.md").write_text(with_repositories(readme(words, PROJECTS, entries(words["code"])), words["code"]), encoding="utf-8")
    main_readme = HERE.parent / "README.md"
    main_readme.write_text(with_repositories(main_readme.read_text(encoding="utf-8"), "en"), encoding="utf-8")
    write_batch_pages(out.parent, shell, parents)
    urls = "".join(f"<url><loc>{WEB}energy-modelling-projects/{path}</loc><lastmod>{max(v["updated"] for v in GITHUB.values())}</lastmod></url>\n" for path in ("", "hub/", "cv/", "cv/de/", "cv/it/", "cv/pa/", *(w["code"] + "/" for w in LANGUAGES), *batch.all_paths(), *(plant.url(c, "") for c in plant.CODES), *(batch.url(s.SLUG, c, "") for s in (germany, thermo, companies, companies2, companies3, companies4, companies5, companies6, companies7, companies8) for c in batch.CODES)))
    (out.parent / "badge.svg").write_text(badge(), encoding="utf-8")
    (out.parent / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n", encoding="utf-8")
    (out.parent / "scenes").mkdir(exist_ok=True)
    for repo in [*SCENES, *(c["a"] for c in studies() + cases())]:
        (out.parent / "scenes" / f"{repo}.svg").write_text(scene_file(repo), encoding="utf-8")
    for code in ("de", "it", "pa"):
        (out.parent / "scenes" / code).mkdir(exist_ok=True)
        for repo in sorted({s[8] for s in HERO_SLIDES if s[8]}):
            (out.parent / "scenes" / code / f"{repo}.svg").write_text(drawing(scene_file(repo), code), encoding="utf-8")
    print(out.name, out.stat().st_size // 1000, "kB")
