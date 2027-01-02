"""The section with the Simulink and Simscape models on the English and German home page.

Every model in the list ran in MATLAB R2026b, and its results are saved in its own repository.
The pictures in docs/figures come from there: python site/simscape.py <folder with the repositories> copies them again.
"""

import html
import sys
from pathlib import Path

GIT = "https://github.com/errajat060/"
FIGURES = Path(__file__).resolve().parents[1] / "docs" / "figures"
# repository, diagram and result plot in the repository, size of the two small pictures
MODELS = [
    ("pem-electrolyzer-model", "docs/simscape_model.png", "docs/simscape_step.png"),
    (
        "alkaline-electrolysis-plant-balance",
        "figures/simscape_model.png",
        "figures/fig4_standby.png",
    ),
]
WIDTH = 1400

WORDS = {
    "en": {
        "h": "Simulink and Simscape models",
        "p": "Two complete plants as physical networks. Blue lines are electric, orange lines carry heat and purple lines carry hydrogen gas.",
        "zoom": "Open the large picture",
        "skills": "Skills used",
        "open": "Open the model",
        "paper": "Read the paper (PDF)",
        "note": "Simscape and Python agree, which checks the programs and not a real plant. AI tools helped. The papers are not peer reviewed.",
        "models": {
            "pem-electrolyzer-model": (
                "PEM electrolyzer plant",
                "How much current can the cooling handle? About 1,160 A for a long time. At 2,000 A the stack would reach 94 °C.",
                "Simscape diagram: rectifier, PEM stack, water loop with cooler and hydrogen line, with three PI controllers",
                "Chart: current, temperature and pressure after a load step, the same in Simscape and Python",
                [
                    "Own components in the Simscape language",
                    "Electric, heat and gas networks",
                    "Three PI controllers",
                    "Model built by a script",
                ],
            ),
            "alkaline-electrolysis-plant-balance": (
                "Alkaline electrolysis plant",
                "Keep the plant hot during a stop, or let it cool down? For 4 hours, a heater needs 9.0 kWh. A restart needs only 0.6 kWh more electricity.",
                "Simscape diagram: rectifier, alkaline stack, heat storage, three heat losses and a PI controller for heating and cooling",
                "Chart: electricity for keeping the plant hot and for a restart, and the time until 80 °C",
                [
                    "Own components in the Simscape language",
                    "Heat storage, convection and radiation",
                    "PI control for heating and cooling",
                    "Eight loads and seven stops by script",
                ],
            ),
        },
    },
    "de": {
        "h": "Modelle in Simulink und Simscape",
        "p": "Zwei vollständige Anlagen als physikalische Netze. Blaue Linien sind elektrisch, orange Linien führen Wärme und violette Linien führen Wasserstoff.",
        "zoom": "Großes Bild öffnen",
        "skills": "Gezeigte Kenntnisse",
        "open": "Modell öffnen",
        "paper": "Bericht lesen (PDF, englisch)",
        "note": "Simscape und Python stimmen überein. Das prüft die Programme, nicht eine echte Anlage. KI-Werkzeuge haben geholfen. Die Berichte sind nicht von Fachleuten begutachtet.",
        "models": {
            "pem-electrolyzer-model": (
                "PEM-Elektrolyseur als ganze Anlage",
                "Wie viel Strom verträgt die Kühlung? Auf Dauer etwa 1.160 A. Bei 2.000 A würde der Stack 94 °C erreichen.",
                "Simscape-Schema: Gleichrichter, PEM-Stack, Wasserkreis mit Kühler und Wasserstoffleitung, mit drei PI-Reglern",
                "Diagramm: Strom, Temperatur und Druck nach einem Lastsprung, gleich in Simscape und Python",
                [
                    "Eigene Komponenten in der Simscape-Sprache",
                    "Netze für Strom, Wärme und Gas",
                    "Drei PI-Regler",
                    "Modell per Skript gebaut",
                ],
            ),
            "alkaline-electrolysis-plant-balance": (
                "Alkalische Elektrolyseanlage",
                "Die Anlage bei einem Stillstand warm halten oder abkühlen lassen? Für 4 Stunden braucht eine Heizung 9,0 kWh. Ein Neustart braucht nur 0,6 kWh mehr Strom.",
                "Simscape-Schema: Gleichrichter, alkalischer Stack, Wärmespeicher, drei Wärmeverluste und ein PI-Regler für Heizen und Kühlen",
                "Diagramm: Strom für das Warmhalten und für den Neustart, und die Zeit bis 80 °C",
                [
                    "Eigene Komponenten in der Simscape-Sprache",
                    "Wärmespeicher, Konvektion und Strahlung",
                    "PI-Regelung für Heizen und Kühlen",
                    "Acht Lasten und sieben Stillstände per Skript",
                ],
            ),
        },
    },
}

CSS = (
    "<style>.sm{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px;margin-top:26px}"
    ".sm article{display:flex;flex-direction:column;min-width:0;padding:clamp(18px,2vw,26px);border-radius:22px;background:#fff;border:1px solid #CBD5E1}"
    ".sm h3{margin:0;font-size:22px;line-height:1.25}.sm h4{margin:18px 0 8px;font-size:16px}.sm p{margin:8px 0 0}"
    ".sm figure{margin:16px 0 0}.sm figure a{display:block}"
    ".sm img{display:block;width:100%;height:auto;border:1px solid #E2E8F0;border-radius:12px;background:#fff}"
    ".sm .big{aspect-ratio:5/3;object-fit:contain}"
    ".sm ul{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 18px;padding:0;list-style:none}"
    ".sm li{padding:6px 11px;border-radius:999px;background:#F1F5F9;border:1px solid #CBD5E1;color:#0F172A;font-size:14px;line-height:1.35}"
    ".sm .go{display:flex;flex-wrap:wrap;gap:6px 20px;margin-top:auto}.sm .go a{display:inline-flex;align-items:center;min-height:44px;font-weight:650}"
    ".smn{margin-top:16px}@media(max-width:820px){.sm{grid-template-columns:minmax(0,1fr)}}</style>"
)


def size(name):
    """Width and height from the file, so that the page does not jump while it loads."""
    data = (FIGURES / name).read_bytes()
    if data[12:16] != b"VP8 ":
        raise ValueError(f"{name} is not a plain WebP picture")
    return int.from_bytes(data[26:28], "little") & 0x3FFF, int.from_bytes(
        data[28:30], "little"
    ) & 0x3FFF


def section(code, base=""):
    """The whole section. base is the way back to the home folder."""
    w, out = WORDS[code], []
    for repo, diagram, _ in MODELS:
        name, text, alt_model, alt_plot, skills = w["models"][repo]
        pictures = ""
        for kind, alt, css in (
            ("model", alt_model, ' class="big"'),
            ("plot", alt_plot, ""),
        ):
            wide, high = size(f"simscape-{repo}-{kind}.webp")
            image = f'<img{css} src="{base}figures/simscape-{repo}-{kind}.webp" alt="{html.escape(alt)}" width="{wide}" height="{high}" loading="lazy" decoding="async">'
            if kind == "model":
                image = f'<a href="{GIT}{repo}/blob/HEAD/{diagram}" title="{w["zoom"]}">{image}</a>'
            pictures += f"<figure>{image}</figure>"
        out.append(
            f"<article><h3>{html.escape(name)}</h3><p>{html.escape(text)}</p>{pictures}<h4>{w['skills']}</h4>"
            f"<ul>{''.join(f'<li>{html.escape(s)}</li>' for s in skills)}</ul>"
            f'<div class="go"><a href="{GIT}{repo}/tree/HEAD/simscape">{w["open"]}</a><a href="{GIT}{repo}/blob/HEAD/paper/paper.pdf">{w["paper"]}</a></div></article>'
        )
    wrap = ' class="wrap"' if code == "en" else ""
    return f'<section{wrap} id="simscape">{CSS}<h2>{w["h"]}</h2><p>{w["p"]}</p><div class="sm">{"".join(out)}</div><p class="smn">{w["note"]}</p></section>'


def add(page, code, before, base=""):
    """Puts the section in front of another one."""
    if page.count(before) != 1:
        raise ValueError(f"{before} must stand once on the page")
    return page.replace(before, section(code, base) + "\n" + before)


def copy_pictures(folder):
    from PIL import Image

    for repo, *files in MODELS:
        for kind, file in zip(("model", "plot"), files, strict=True):
            picture = Image.open(Path(folder) / repo / file).convert("RGB")
            picture.thumbnail((WIDTH, WIDTH), Image.LANCZOS)
            out = FIGURES / f"simscape-{repo}-{kind}.webp"
            picture.save(out, "WEBP", quality=86, method=6)
            print(out.name, picture.size, out.stat().st_size // 1000, "kB")


if __name__ == "__main__":
    copy_pictures(sys.argv[1])
