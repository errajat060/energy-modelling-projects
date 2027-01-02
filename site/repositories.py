"""Studies that have their own GitHub repository. A new repository needs one line here: the links, the lists and the count follow from it."""
from html import escape

GIT = "https://github.com/errajat060/"
OWN = {
    "C04": "italy-hydrogen-pipeline-compressors",
    "C12": "hydrogen-forklift-station-buffer",
    "C13": "battery-for-steady-wind-power",
    "C14": "electrolyzers-power-grid-congestion",
    "C15": "solar-field-size-for-electrolyzers",
    "C16": "hydrogen-cavern-storage-value",
    "C18": "offshore-wind-surplus-steam",
    "C19": "hydrogen-gas-network-blending",
    "C20": "hydrogen-gas-turbine-dispatch",
    "C21": "electrolyzer-beside-gas-reformer",
    "C23": "ammonia-cracking-hydrogen-yield",
    "C24": "steady-hydrogen-from-wind-and-sun",
    "C26": "backup-plant-wind-solar-battery",
    "C27": "town-heat-from-cheap-power",
    "C28": "hydrogen-pipeline-waiting-cost",
    "C35": "hydrogen-truck-station-queue",
    "C36": "electrolyzer-blocks-wind-following",
    "C37": "electrolyzer-grid-reserve-cost",
    "C38": "green-hydrogen-hourly-matching",
    "C39": "hydrogen-truck-liquid-or-gas",
    "C40": "electrolyzer-size-and-oxygen",
    "P33": "hydrogen-pipeline-repurposing",
    "TC-03": "metal-hydride-tank-heat-transfer",
}
PAPER = {"C36", "C37", "C38", "C39", "C40"}   # these repositories have a paper of their own
READ = {"en": "Read the paper (PDF)", "de": "Paper lesen (PDF, Englisch)", "it": "Leggi l’articolo (PDF, in inglese)", "pa": "ਪੇਪਰ ਪੜ੍ਹੋ (PDF, ਅੰਗਰੇਜ਼ੀ)"}
T = {
    "en": {"link": "Own repository with code and tests", "h": "All project repositories", "one": "The {a} projects and {b} study that has its own repository.", "many": "The {a} projects and {b} studies that have their own repository."},
    "de": {"link": "Eigenes Repository mit Code und Tests", "h": "Alle Projekt-Repositories", "one": "Die {a} Projekte und {b} Studie mit eigenem Repository.", "many": "Die {a} Projekte und {b} Studien mit eigenem Repository."},
    "it": {"link": "Repository dedicato con codice e test", "h": "Tutti i repository dei progetti", "one": "I {a} progetti e {b} studio con un repository dedicato.", "many": "I {a} progetti e {b} studi con un repository dedicato."},
    "pa": {"link": "ਆਪਣੀ ਰਿਪੋਜ਼ਿਟਰੀ: ਕੋਡ ਤੇ ਟੈਸਟ", "h": "ਸਾਰੀਆਂ ਪ੍ਰੋਜੈਕਟ ਰਿਪੋਜ਼ਿਟਰੀਆਂ", "one": "{a} ਪ੍ਰੋਜੈਕਟ ਤੇ {b} ਅਧਿਐਨ, ਜਿਸ ਦੀ ਆਪਣੀ ਰਿਪੋਜ਼ਿਟਰੀ ਹੈ।", "many": "{a} ਪ੍ਰੋਜੈਕਟ ਤੇ {b} ਅਧਿਐਨ, ਜਿਨ੍ਹਾਂ ਦੀ ਆਪਣੀ ਰਿਪੋਜ਼ਿਟਰੀ ਹੈ।"},
}


def paper(study, code):
    """The link to the paper of a study, or nothing."""
    return f' · <a href="{GIT}{OWN[study]}/blob/main/paper/paper.pdf">{escape(READ[code])}</a>' if study in PAPER else ""


START, END = "<!-- repositories -->", "<!-- /repositories -->"


def link(study, code):
    """The link for the card of a study, or nothing."""
    return f'<a href="{GIT}{OWN[study]}">{escape(T[code]["link"])}</a>' if study in OWN else ""


def readme_section(code, projects, names):
    """projects: (repository, title) of the projects. names: title of a study by its number."""
    t, a, b = T[code], len(projects), len(OWN)
    rows = [f"- [{title}]({GIT}{repo})" for repo, title in projects] + [f"- [{names(i)}]({GIT}{repo}) ({i})" for i, repo in OWN.items()]
    return f'{START}\n## {t["h"]} ({a + b})\n\n{t["one" if b == 1 else "many"].format(a=a, b=b)}\n\n' + "\n".join(rows) + f"\n{END}\n\n"
