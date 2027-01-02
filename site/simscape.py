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
    ("compressed-hydrogen-bunkering", "figures/simscape_model.png", "figures/steel_wall.png"),
    ("metal-hydride-tank-heat-transfer", "figures/simscape_model.png", "figures/warm_water.png"),
    ("solar-hydrogen-microgrid-sizing", "figures/simscape_model.png", "figures/part_load.png"),
    ("electrolyzer-waste-heat-district-energy", "figures/simscape_model.png", "figures/tank.png"),
]
WIDTH = 1400

WORDS = {
    "en": {
        "h": "Simulink and Simscape models",
        "p": "Two electrolyzer plants, two hydrogen tanks, a fuel cell and a heat tank as physical networks. Blue lines are electric, orange lines carry heat and purple lines carry hydrogen gas.",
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
            "compressed-hydrogen-bunkering": (
                "Filling a hydrogen vessel",
                "How hot does the gas get? At 350 bar it has 53 °C with a steel wall and would have 123 °C without one. With the wall, 18 % more hydrogen fits in.",
                "Simscape diagram: hydrogen supply, dispenser and vessel in a gas network, with heat flowing through a steel wall to the air",
                "Chart: temperature of the gas while the vessel fills, with and without a steel wall",
                [
                    "Gas network with real hydrogen",
                    "Heat through a steel wall",
                    "Property table with 729 gas states",
                    "Eleven cases by script",
                ],
            ),
            "metal-hydride-tank-heat-transfer": (
                "Metal hydride tank",
                "How warm must the water be to empty the tank as fast as it fills? About 65 °C for a layer of 10 mm. With water at 20 °C, emptying takes 47 minutes instead of 7.",
                "Simscape diagram: water, heat transfer and a metal hydride layer that takes up or releases hydrogen",
                "Chart: time for emptying the layer with water from 20 to 80 °C, the same in Simscape and Python",
                [
                    "Own component with 40 slices",
                    "Heat transfer with a chemical reaction",
                    "30 cases by script",
                    "Stops by itself at 90 %",
                ],
            ),
            "solar-hydrogen-microgrid-sizing": (
                "Fuel cell of a solar island grid",
                "Is one fixed efficiency good enough to size the grid? At full power yes. At night the fuel cell runs at part load and works better, so 28.7 kW of solar is enough instead of 31.2 kW. If fans and the converter take 10 % of the power, it is 30.7 kW.",
                "Simscape diagram: fuel cell, current sensor, capacitor and a converter that supplies the island grid",
                "Chart: electricity per kg of hydrogen against the power, and the best sizes of solar, electrolyzer and fuel cell",
                [
                    "Fuel cell in Simscape Electrical",
                    "Own component for the converter",
                    "Curve used in Python and GAMS",
                    "One day of operation",
                ],
            ),
            "electrolyzer-waste-heat-district-energy": (
                "Waste heat with a heat tank",
                "Is a bigger tank always better? No. About 20 m³ is best, with 962 EUR for the four hours. With 100 m³ it is 973 EUR, because the water only gets lukewarm.",
                "Simscape diagram: waste heat of an electrolyzer, heat pump, water tank with heat loss, and homes",
                "Chart: temperature of the tank over four hours, and the cost for different tank sizes",
                [
                    "Two own components in the Simscape language",
                    "Heat network with storage and loss",
                    "Heat pump that depends on temperature",
                    "Eight tank sizes by script",
                ],
            ),
        },
    },
    "de": {
        "h": "Modelle in Simulink und Simscape",
        "p": "Zwei Elektrolyseanlagen, zwei Wasserstoffspeicher, eine Brennstoffzelle und ein Wärmespeicher als physikalische Netze. Blaue Linien sind elektrisch, orange Linien führen Wärme und violette Linien führen Wasserstoff.",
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
            "compressed-hydrogen-bunkering": (
                "Füllen eines Wasserstoffbehälters",
                "Wie heiß wird das Gas? Bei 350 bar hat es mit einer Stahlwand 53 °C und ohne sie 123 °C. Mit der Wand passen 18 % mehr Wasserstoff hinein.",
                "Simscape-Schema: Wasserstoffquelle, Zapfanlage und Behälter als Gasnetz, mit Wärme durch eine Stahlwand an die Luft",
                "Diagramm: Temperatur des Gases beim Füllen, mit und ohne Stahlwand",
                [
                    "Gasnetz mit realem Wasserstoff",
                    "Wärme durch eine Stahlwand",
                    "Stoffwerte für 729 Gaszustände",
                    "Elf Fälle per Skript",
                ],
            ),
            "metal-hydride-tank-heat-transfer": (
                "Metallhydridspeicher",
                "Wie warm muss das Wasser sein, damit sich der Speicher so schnell leert, wie er sich füllt? Etwa 65 °C bei einer Schicht von 10 mm. Mit Wasser von 20 °C dauert das Leeren 47 Minuten statt 7.",
                "Simscape-Schema: Wasser, Wärmeübergang und eine Metallhydridschicht, die Wasserstoff aufnimmt oder abgibt",
                "Diagramm: Zeit zum Leeren der Schicht mit Wasser von 20 bis 80 °C, gleich in Simscape und Python",
                [
                    "Eigene Komponente mit 40 Schichten",
                    "Wärmeübergang mit chemischer Reaktion",
                    "30 Fälle per Skript",
                    "Hält bei 90 % von selbst an",
                ],
            ),
            "solar-hydrogen-microgrid-sizing": (
                "Brennstoffzelle eines Solar-Inselnetzes",
                "Reicht ein fester Wirkungsgrad, um das Netz auszulegen? Bei voller Leistung ja. Nachts läuft die Brennstoffzelle in Teillast und arbeitet besser, deshalb reichen 28,7 kW Solarleistung statt 31,2 kW. Wenn Lüfter und Wandler 10 % der Leistung brauchen, sind es 30,7 kW.",
                "Simscape-Schema: Brennstoffzelle, Stromsensor, Kondensator und ein Wandler, der das Inselnetz versorgt",
                "Diagramm: Strom pro kg Wasserstoff über der Leistung, und die besten Größen für Solar, Elektrolyseur und Brennstoffzelle",
                [
                    "Brennstoffzelle in Simscape Electrical",
                    "Eigene Komponente für den Wandler",
                    "Kennlinie in Python und GAMS genutzt",
                    "Ein Tag im Betrieb",
                ],
            ),
            "electrolyzer-waste-heat-district-energy": (
                "Abwärme mit Wärmespeicher",
                "Ist ein größerer Speicher immer besser? Nein. Am besten sind etwa 20 m³, mit 962 EUR für die vier Stunden. Mit 100 m³ sind es 973 EUR, weil das Wasser nur lauwarm wird.",
                "Simscape-Schema: Abwärme eines Elektrolyseurs, Wärmepumpe, Wasserspeicher mit Wärmeverlust und Wohnungen",
                "Diagramm: Temperatur des Speichers über vier Stunden, und die Kosten für verschiedene Größen",
                [
                    "Zwei eigene Komponenten in der Simscape-Sprache",
                    "Wärmenetz mit Speicher und Verlust",
                    "Wärmepumpe, die von der Temperatur abhängt",
                    "Acht Speichergrößen per Skript",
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
    # with an odd number the last model uses the whole width and shows its pictures side by side
    "@media(min-width:821px){.sm article:last-child:nth-child(odd){grid-column:1/-1;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:22px}"
    ".sm article:last-child:nth-child(odd)>:not(figure){grid-column:1/-1}}"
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
            if wide > 2.5 * high:  # a flat diagram keeps its own shape
                css = ""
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
