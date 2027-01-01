"""C11 to C15: a third set of independent studies with questions from public projects, in English, German, Italian and Punjabi.

Every calculated number on the page is read from studies/c11-c15/data/results.json and checks.json.
No affiliation with the named companies and no endorsement. No logos, no copied press text.
"""

import json
from pathlib import Path

from companies import companies
from companies import T as ONE
from companies2 import companies2
from studyset import Studies

DATA = Path(__file__).parent.parent / "studies" / "c11-c15" / "data"
R = json.loads((DATA / "results.json").read_text(encoding="utf-8"))
CHECKS = json.loads((DATA / "checks.json").read_text(encoding="utf-8"))
IDS = ["C11", "C12", "C13", "C14", "C15"]
EVIDENCE = {**dict.fromkeys(IDS, "fmanw"), "C14": "fanw", "C15": "fanw"}  # these two use no SMARD prices
VDA = (
    "https://www.regione.vda.it/statistica/pubblicazioni/annuari/annuario2025/SITE/12/"
)
SOURCES = (
    "https://www.smard.de/en",
    "https://open-meteo.com/en/docs/historical-weather-api",
    "https://www.volkswagen-group.com/en/press-releases/volkswagen-group-realigns-energy-supplies-company-power-stations-to-change-over-from-coal-to-gas-16552",
    "https://www.press.bmwgroup.com/global/article/detail/T0461219EN/hydrogen-pipeline-construction-begins-bmw-group-to-integrate-plant-leipzig-into-core-hydrogen-grid",
    "https://www.mmh.com/article/elevating_the_fuel_cell_lift_truck_market",
    "https://www.hydrogen.energy.gov/pdfs/9013_energy_requirements_for_hydrogen_gas_compression.pdf",
    "https://www.umweltbundesamt.de/system/files/medien/11850/publikationen/2026-03/16_2026_CC.pdf",
    "https://group.mercedes-benz.com/sustainability/environment-climate/decarbonisation/wind-farm-papenburg.html",
    "https://ember-energy.org/latest-insights/how-cheap-is-battery-storage/",
    "https://www.mase.gov.it/portale/documents/d/guest/dm_327_16-10-2026-pdf",
    "https://arera.it/fileadmin/allegati/operatori/pds/25/Esigenze_di_sviluppo_i_nuovi_progetti.pdf",
    VDA + "12.PDF",
    VDA + "13.PDF",
    VDA + "18.PDF",
    "https://observatory.clean-hydrogen.europa.eu/hy2infra/ws1-large-scale-electrolysis/pghyv-srl-apulia-green-hydrogen-valley-project-it49",
    "https://www.saipem.com/en/media/press-releases/2021-09-14/edison-and-snam-alongside-saipem-and-alboran-green-hydrogen-valley",
    "https://www.iea.org/commentaries/what-explains-the-cost-advantage-of-chinese-electrolysers",
)
GIT = "https://github.com/errajat060/"
RELATED = {
    "C11": (companies2, "C06"),
    "C12": (companies2, "C08"),
    "C13": (companies, "C01"),
    "C14": (companies, "C05"),
    "C15": GIT + "italy-h2-valley-rail-refueling-opt",
}
c11, c12, c13, c14, c15 = (R[i] for i in IDS)
four, twice = c13["size"]["4"], c14["growth"]["2.0"]
N = {
    "hv": (c11["heat_value"], 0),
    "same": (c11["same_running"], 2),
    "h20": (c11["hours"]["20"], 0),
    "need": (c11["h2_needed"]["20"], 1),
    "ch": (c11["co2_heat"], 0),
    "cg": (c11["co2_h2"], 0),
    "g25": (c11["gas"]["25"], 1),
    "g50": (c11["gas"]["50"], 1),
    "kg": (c12["kg_day"], 0),
    "p0": (c12["peak"]["0"], 1),
    "p100": (c12["peak"]["100"], 1),
    "fix": (c12["run"]["fixed"]["co2"], 1),
    "low": (c12["run"]["cheap"]["co2"], 1),
    "clean": (c12["run"]["clean"]["co2"], 1),
    "avg": (c12["by_mean"], 1),
    "grey": (c12["grey"], 1),
    "mix": (c12["grid_mean"], 0),
    "load": (c13["load"], 0),
    "fh": (c13["hours"], 0),
    "direct": (c13["direct"] * 100, 0),
    "with4": (four["match"] * 100, 0),
    "two": (c13["size"]["48"]["match"] * 100, 0),
    "lost": (four["lost"], 0),
    "sell": (four["selling"], 0),
    "half": (c13["half_cost"], 0),
    "mwh": (four["mwh"], 0),
    "gw": (c14["growth"]["1.0"]["gw"], 0),
    "twh": (twice["twh"], 1),
    "south": (twice["hours"], 0),
    "grow": (c14["for_2000"], 2),
    "line": (twice["twh"] - twice["line_twh"], 1),
    "es": (twice["hours"] * 500 / 1e6, 1),
    "d120": (c14["demand"]["1.2"], 0),
    "d80": (c14["demand"]["0.8"], 0),
    "three": (c14["growth"]["3.0"]["hours"], 0),
    "nh": (round(c15["need_hours"], -2), 0),
    "own": (round(c15["ratio"]["plan"]["own"], -2), 0),
    "sun": (c15["ratio"]["plan"]["eur_kg"], 1),
    "buy": (c15["bought"]["eur_kg"], 1),
    "best": (c15["best"], 2),
    "bc": (c15["ratio"]["best"]["eur_kg"], 1),
    "k1": (c15["capex"]["1000.0"], 1),
    "t": (round(c15["target_t"], -2), 0),
}

T = {
    "en": {
        "h": "Questions behind projects of car makers and the power grid",
        "title": "C11 to C15: questions behind projects of car makers and the power grid",
        "intro": "This is the third set of questions from projects in Germany and Italy: heat or hydrogen for a car plant, fuel for forklifts, wind power for factories, a full power line and hydrogen from solar power. I answered them with small models of my own. I have no affiliation with the companies, and they have not endorsed this work.",
        "desc": "Five independent small models: heat or hydrogen from cheap power, a buffer for hydrogen forklifts, wind power hour by hour, electrolyzers in front of a full power line, and hydrogen from solar power in Puglia.",
        "C11": (
            "Heat or hydrogen from cheap power",
            "Volkswagen changed its power stations in Wolfsburg from coal to gas. They supply power and heat. If a site like this could buy cheap power, should it make heat or hydrogen?",
            "Heat, in most cases. With 20 EUR/MWh of fees, an electric boiler pays in {h20} hours of 2025. Electrolyzers cost far more to build, so they only earn as much if hydrogen sells for {need} EUR/kg. With clean power, 1 MWh saves {ch} kg of CO₂ as heat and {cg} kg as hydrogen.",
            "EUR per kg that hydrogen must bring to match an electric boiler",
            "Assumed: gas at 35 EUR/MWh, CO₂ at 80 EUR/t, 150 EUR per kW for the boiler and 2,000 EUR per kW for electrolyzers, 7 % interest and 20 years. In this case 1 MWh of power is worth {hv} EUR as heat. With gas at 25 or 50 EUR/MWh, hydrogen must bring {g25} or {g50} EUR/kg. The hydrogen replaces hydrogen from natural gas, the heat replaces a gas boiler. Waste heat of the electrolyzers is left out. This is not a plan of Volkswagen.",
        ),
        "C12": (
            "A buffer for hydrogen forklifts",
            "BMW runs more than 230 forklifts and tugger trains with hydrogen in Leipzig. If the hydrogen were made on site, how much would a buffer lower the peak load, and how much CO₂ would it cause?",
            "The fleet needs about {kg} kg per working day. Without a buffer the plant needs {p0} MW, with a buffer for 100 kg only {p100} MW. With power from the grid, 1 kg causes {fix} kg of CO₂ if it is made when it is used, and {clean} kg in the cleanest hours. Hydrogen from natural gas causes {grey} kg.",
            "Smallest plant in MW, by size of the buffer",
            "Assumed: 1.5 kg per vehicle and day, from a report on another fleet, two shifts on working days and more fills when a shift starts or ends. The CO₂ of every hour comes from the measured German generation and the factors of the Umweltbundesamt. The mean is {mix} g per kWh. Imports are left out. With the mean of the year, every plan gets the same {avg} kg, so only hourly numbers show that the time matters. The cheapest hours give {low} kg. The plant in Leipzig buys its hydrogen and will get a pipeline.",
        ),
        "C13": (
            "Wind power hour by hour",
            "A wind farm with 140 MW is being built on the test track of Mercedes-Benz in Papenburg. Over a year it can cover about 20 % of the power that the company needs in Germany. How much of the wind power would a steady user need in the same hour, and is a battery worth it?",
            "A user that needs as much power in a year as the wind farm makes gets only {direct} % of it in the same hour. A battery for 4 hours raises this to {with4} %. It pays if each extra MWh is worth at least {lost} EUR, even if the surplus would be thrown away otherwise.",
            "Share of the demand covered by wind power, by size of the battery",
            "The wind speeds are weather data for 2025. Assumed: a simple power curve, which gives {fh} full hours, a steady demand of {load} MW, a battery that gives back 88 % and costs 110 EUR per kWh, 7 % interest and 20 years. If the surplus can be sold at the market price, each MWh must be worth {sell} EUR. With a battery at half the price it is {half} EUR. Even 48 hours of storage only reach {two} %, because calm spells last for days. The real factories do not have a steady demand.",
        ),
        "C14": (
            "Electrolyzers in front of a full power line",
            "Terna expects more hours in which the lines from the south of Italy to the north are full. Where could electrolyzers use the power that gets stuck?",
            "Only south of the full line. With twice the wind and solar power of 2023, {twh} TWh per year get stuck in the model, and 500 MW of electrolyzers in the south run {south} full hours on it. North of the line they get none. For 2,000 hours, wind and solar power must grow to {grow} times the level of 2023.",
            "Full hours per year of 500 MW of electrolyzers in the south, by growth of wind and solar power",
            "The model covers Puglia, Basilicata and Molise with {gw} GW of wind and solar power at the end of 2023 and a line for 4,000 MW. Today almost nothing gets stuck. A planned link with 600 MW saves {line} TWh, the electrolyzers use {es} TWh. The wind of one place stands for the whole region, scaled to the real output, so peaks are too high. With 20 % more or less demand and three times the plants, the electrolyzers run {d120} or {d80} hours instead of {three}. Power from Calabria, batteries and other power plants are left out.",
        ),
        "C15": (
            "Solar hydrogen needs more than the sun",
            "Edison and its partners planned electrolyzers with 60 MW in Brindisi and 100 MW in Taranto for about 260 million m³ of hydrogen per year. Is solar power enough for that?",
            "No. This amount needs about {nh} full hours per year. With 1.7 MW of panels for each MW of electrolyzers, the sun gives about {own}. Hydrogen then costs {sun} EUR/kg. With extra renewable power from the grid at 80 EUR/MWh it costs {buy} EUR/kg, because the plant stands still less often.",
            "EUR per kg of hydrogen, by MW of panels per MW of electrolyzers",
            "The public plan does include power bought from other renewable plants. The ratio of 1.7 comes from the first plan with 220 MW and 380 MW of panels. Assumed: 2,000 EUR per kW for electrolyzers and 700 EUR per kW for panels, 7 % interest, 20 years and fixed panels. Weather data for Brindisi in 2025. Best without the grid is a ratio of {best}, with {bc} EUR/kg. If electrolyzers cost only 1,000 EUR per kW, solar power alone gives {k1} EUR/kg. The plan stands for {t} t of hydrogen per year.",
        ),
        "b11": ["No fees", "20 EUR/MWh fees", "40 EUR/MWh fees", "Without plant costs"],
        "b12": "No buffer",
        "b13": ["No battery", "{} hours"],
        "b14": "{} times",
        "b15": ["{} MW", "1.7 + grid"],
        "open": "Open studies C11 to C15",
        "chkT": "{n} comparisons, {ok} passed, {bad} failed. The models were calculated a second time with GAMS and with another method in Python.",
        "licT": "My code and text: MIT licence. Power prices and generation: Bundesnetzagentur, SMARD.de, CC BY 4.0. Weather: ERA5 from Copernicus through Open-Meteo.com, CC BY 4.0. Company names only show where a question comes from. No affiliation or endorsement, no logos and no company data beyond public facts.",
        "s": [
            "Power prices and generation: Bundesnetzagentur, SMARD.de",
            "Weather data: ERA5, Open-Meteo.com",
            "Wolfsburg: Volkswagen",
            "Leipzig: BMW Group",
            "Hydrogen per forklift: Modern Materials Handling",
            "Power for compression: US Department of Energy",
            "CO₂ per fuel in 2025: Umweltbundesamt (German)",
            "Papenburg: Mercedes-Benz",
            "Battery costs: Ember",
            "Limits between the zones for 2028: Terna, in a decree of the ministry (Italian)",
            "Full lines and planned links: Terna (Italian)",
            "Wind and solar plants by region: Terna, in a yearbook (Italian)",
            "Output by region: Terna, in a yearbook (Italian)",
            "Demand by region: Terna, in a yearbook (Italian)",
            "Brindisi and Taranto: European Hydrogen Observatory",
            "220 MW and 380 MW of panels: Saipem",
            "Plant costs: IEA",
        ],
    },
    "de": {
        "h": "Fragen hinter Projekten von Autobauern und dem Stromnetz",
        "title": "C11 bis C15: Fragen hinter Projekten von Autobauern und dem Stromnetz",
        "intro": "Das ist die dritte Reihe mit Fragen aus Projekten in Deutschland und Italien: Wärme oder Wasserstoff für ein Autowerk, Kraftstoff für Gabelstapler, Windstrom für Fabriken, eine volle Stromleitung und Wasserstoff aus Solarstrom. Ich habe sie mit eigenen kleinen Modellen beantwortet. Ich stehe mit den Unternehmen in keiner Verbindung, und sie haben diese Arbeit nicht empfohlen oder geprüft.",
        "desc": "Fünf unabhängige kleine Modelle: Wärme oder Wasserstoff aus günstigem Strom, ein Puffer für Wasserstoff-Stapler, Windstrom Stunde für Stunde, Elektrolyseure vor einer vollen Leitung und Wasserstoff aus Solarstrom in Apulien.",
        "C11": (
            "Wärme oder Wasserstoff aus günstigem Strom",
            "Volkswagen hat seine Kraftwerke in Wolfsburg von Kohle auf Gas umgestellt. Sie liefern Strom und Wärme. Wenn so ein Standort günstigen Strom kaufen könnte: Sollte er daraus Wärme oder Wasserstoff machen?",
            "Meistens Wärme. Mit 20 EUR/MWh an Entgelten lohnt sich ein Elektrokessel in {h20} Stunden des Jahres 2025. Elektrolyseure sind im Bau viel teurer. Sie verdienen nur gleich viel, wenn Wasserstoff {need} EUR/kg bringt. Mit sauberem Strom spart 1 MWh als Wärme {ch} kg CO₂ und als Wasserstoff {cg} kg.",
            "EUR pro kg, die Wasserstoff bringen muss, um mit einem Elektrokessel gleichzuziehen",
            "Angenommen: Gas zu 35 EUR/MWh, CO₂ zu 80 EUR/t, 150 EUR pro kW für den Kessel und 2.000 EUR pro kW für Elektrolyseure, 7 % Zins und 20 Jahre. Dann ist 1 MWh Strom als Wärme {hv} EUR wert. Mit Gas zu 25 oder 50 EUR/MWh muss Wasserstoff {g25} oder {g50} EUR/kg bringen. Der Wasserstoff ersetzt Wasserstoff aus Erdgas, die Wärme einen Gaskessel. Die Abwärme der Elektrolyseure fehlt. Das ist kein Plan von Volkswagen.",
        ),
        "C12": (
            "Ein Puffer für Wasserstoff-Stapler",
            "BMW betreibt in Leipzig mehr als 230 Gabelstapler und Schleppzüge mit Wasserstoff. Wenn der Wasserstoff vor Ort erzeugt würde: Wie stark würde ein Puffer die Spitzenlast senken, und wie viel CO₂ würde entstehen?",
            "Die Flotte braucht etwa {kg} kg pro Werktag. Ohne Puffer braucht die Anlage {p0} MW, mit einem Puffer für 100 kg nur {p100} MW. Mit Netzstrom verursacht 1 kg {fix} kg CO₂, wenn es bei Bedarf erzeugt wird, und {clean} kg in den saubersten Stunden. Wasserstoff aus Erdgas verursacht {grey} kg.",
            "Kleinste Anlage in MW, nach Größe des Puffers",
            "Angenommen: 1,5 kg pro Fahrzeug und Tag nach einem Bericht über eine andere Flotte, zwei Schichten an Werktagen und mehr Betankungen zum Schichtwechsel. Das CO₂ jeder Stunde stammt aus der gemessenen deutschen Erzeugung und den Faktoren des Umweltbundesamts. Der Mittelwert ist {mix} g pro kWh. Importe fehlen. Mit dem Jahresmittel kommt jeder Plan auf dieselben {avg} kg, erst stündliche Werte zeigen, dass die Zeit zählt. Die günstigsten Stunden ergeben {low} kg. Das Werk in Leipzig kauft seinen Wasserstoff und bekommt eine Leitung.",
        ),
        "C13": (
            "Windstrom Stunde für Stunde",
            "Auf der Teststrecke von Mercedes-Benz in Papenburg entsteht ein Windpark mit 140 MW. Über das Jahr kann er etwa 20 % des Stroms decken, den das Unternehmen in Deutschland braucht. Wie viel davon würde ein gleichmäßiger Verbraucher in derselben Stunde nutzen, und lohnt sich eine Batterie?",
            "Ein Verbraucher, der im Jahr so viel Strom braucht, wie der Windpark erzeugt, bekommt nur {direct} % davon in derselben Stunde. Eine Batterie für 4 Stunden erhöht das auf {with4} %. Sie lohnt sich, wenn jede zusätzliche MWh mindestens {lost} EUR wert ist, selbst wenn der Überschuss sonst verloren ginge.",
            "Anteil des Bedarfs, den Windstrom deckt, nach Größe der Batterie",
            "Die Windgeschwindigkeiten sind Wetterdaten für 2025. Angenommen: eine einfache Leistungskurve, die {fh} Volllaststunden ergibt, ein gleichmäßiger Bedarf von {load} MW, eine Batterie, die 88 % zurückgibt und 110 EUR pro kWh kostet, 7 % Zins und 20 Jahre. Lässt sich der Überschuss zum Marktpreis verkaufen, muss jede MWh {sell} EUR wert sein. Mit einer halb so teuren Batterie sind es {half} EUR. Selbst Speicher für 48 Stunden erreichen nur {two} %, weil Flauten tagelang dauern. Die echten Werke haben keinen gleichmäßigen Bedarf.",
        ),
        "C14": (
            "Elektrolyseure vor einer vollen Stromleitung",
            "Terna erwartet mehr Stunden, in denen die Leitungen vom Süden Italiens nach Norden voll sind. Wo könnten Elektrolyseure den Strom nutzen, der nicht weiterkommt?",
            "Nur südlich der vollen Leitung. Mit doppelt so viel Wind- und Solarstrom wie 2023 bleiben im Modell {twh} TWh pro Jahr stecken, und 500 MW Elektrolyseure im Süden laufen damit {south} Volllaststunden. Nördlich der Leitung bekommen sie nichts. Für 2.000 Stunden müssen Wind- und Solarstrom auf das {grow}-Fache von 2023 wachsen.",
            "Volllaststunden pro Jahr von 500 MW Elektrolyseuren im Süden, nach Wachstum von Wind- und Solarstrom",
            "Das Modell umfasst Apulien, Basilikata und Molise mit {gw} GW Wind- und Solarstrom Ende 2023 und einer Leitung für 4.000 MW. Heute bleibt fast nichts stecken. Eine geplante Verbindung mit 600 MW rettet {line} TWh, die Elektrolyseure nutzen {es} TWh. Der Wind eines Ortes steht für die ganze Region, angepasst an die echte Erzeugung, deshalb sind die Spitzen zu hoch. Mit 20 % mehr oder weniger Bedarf und dreimal so vielen Anlagen laufen die Elektrolyseure {d120} oder {d80} statt {three} Stunden. Strom aus Kalabrien, Batterien und andere Kraftwerke fehlen.",
        ),
        "C15": (
            "Solarer Wasserstoff braucht mehr als Sonne",
            "Edison und Partner haben Elektrolyseure mit 60 MW in Brindisi und 100 MW in Taranto geplant, für etwa 260 Millionen m³ Wasserstoff pro Jahr. Reicht dafür Solarstrom?",
            "Nein. Diese Menge braucht etwa {nh} Volllaststunden pro Jahr. Mit 1,7 MW Solarmodulen pro MW Elektrolyseur liefert die Sonne etwa {own}. Wasserstoff kostet dann {sun} EUR/kg. Mit zusätzlichem erneuerbarem Strom aus dem Netz zu 80 EUR/MWh kostet er {buy} EUR/kg, weil die Anlage seltener stillsteht.",
            "EUR pro kg Wasserstoff, nach MW Solarmodulen pro MW Elektrolyseur",
            "Der öffentliche Plan enthält auch zugekauften Strom aus anderen erneuerbaren Anlagen. Das Verhältnis von 1,7 stammt aus dem ersten Plan mit 220 MW und 380 MW Solarmodulen. Angenommen: 2.000 EUR pro kW für Elektrolyseure und 700 EUR pro kW für Solarmodule, 7 % Zins, 20 Jahre und feste Module. Wetterdaten für Brindisi 2025. Ohne Netz ist ein Verhältnis von {best} am besten, mit {bc} EUR/kg. Kosten Elektrolyseure nur 1.000 EUR pro kW, ergibt Solarstrom allein {k1} EUR/kg. Der Plan entspricht {t} t Wasserstoff pro Jahr.",
        ),
        "b11": [
            "Keine Entgelte",
            "20 EUR/MWh Entgelt",
            "40 EUR/MWh Entgelt",
            "Ohne Anlagenkosten",
        ],
        "b12": "Kein Puffer",
        "b13": ["Keine Batterie", "{} Stunden"],
        "b14": "{}-fach",
        "b15": ["{} MW", "1,7 + Netz"],
        "open": "Studien C11 bis C15 öffnen",
        "chkT": "{n} Vergleiche, {ok} bestanden, {bad} nicht bestanden. Die Modelle wurden mit GAMS und mit einer anderen Methode in Python ein zweites Mal gerechnet.",
        "licT": "Mein Code und Text: MIT-Lizenz. Strompreise und Erzeugung: Bundesnetzagentur, SMARD.de, CC BY 4.0. Wetter: ERA5 von Copernicus über Open-Meteo.com, CC BY 4.0. Die Namen der Unternehmen zeigen nur, woher eine Frage kommt. Keine Verbindung, keine Empfehlung, keine Logos und keine Unternehmensdaten außer öffentlichen Fakten.",
        "s": [
            "Strompreise und Erzeugung: Bundesnetzagentur, SMARD.de",
            "Wetterdaten: ERA5, Open-Meteo.com",
            "Wolfsburg: Volkswagen",
            "Leipzig: BMW Group",
            "Wasserstoff pro Stapler: Modern Materials Handling",
            "Strom für die Verdichtung: US-Energieministerium",
            "CO₂ pro Brennstoff 2025: Umweltbundesamt",
            "Papenburg: Mercedes-Benz",
            "Batteriekosten: Ember",
            "Grenzen zwischen den Zonen für 2028: Terna, in einem Erlass des Ministeriums (Italienisch)",
            "Volle Leitungen und geplante Verbindungen: Terna (Italienisch)",
            "Wind- und Solaranlagen je Region: Terna, in einem Jahrbuch (Italienisch)",
            "Erzeugung je Region: Terna, in einem Jahrbuch (Italienisch)",
            "Bedarf je Region: Terna, in einem Jahrbuch (Italienisch)",
            "Brindisi und Taranto: European Hydrogen Observatory",
            "220 MW und 380 MW Solarmodule: Saipem",
            "Anlagenkosten: IEA",
        ],
    },
    "it": {
        "h": "Domande dietro progetti di case automobilistiche e della rete elettrica",
        "title": "C11–C15: domande dietro progetti di case automobilistiche e della rete elettrica",
        "intro": "È la terza serie di domande da progetti in Germania e in Italia: calore o idrogeno per una fabbrica di auto, carburante per carrelli elevatori, energia eolica per le fabbriche, una linea elettrica piena e idrogeno dal sole. Ho risposto con miei piccoli modelli. Non ho legami con le aziende, che non hanno né approvato né verificato questo lavoro.",
        "desc": "Cinque piccoli modelli indipendenti: calore o idrogeno da elettricità economica, una riserva per carrelli a idrogeno, energia eolica ora per ora, elettrolizzatori davanti a una linea piena e idrogeno dal sole in Puglia.",
        "C11": (
            "Calore o idrogeno da elettricità economica",
            "Volkswagen ha convertito dal carbone al gas le sue centrali di Wolfsburg, che forniscono elettricità e calore. Se un sito così potesse comprare elettricità a basso prezzo, converrebbe produrre calore o idrogeno?",
            "Quasi sempre calore. Con 20 EUR/MWh di oneri, una caldaia elettrica conviene in {h20} ore del 2025. Gli elettrolizzatori costano molto di più da costruire: guadagnano altrettanto solo se l’idrogeno si vende a {need} EUR/kg. Con elettricità pulita, 1 MWh evita {ch} kg di CO₂ come calore e {cg} kg come idrogeno.",
            "EUR al kg che l’idrogeno deve rendere per eguagliare una caldaia elettrica",
            "Ipotesi: gas a 35 EUR/MWh, CO₂ a 80 EUR/t, 150 EUR per kW per la caldaia e 2.000 EUR per kW per gli elettrolizzatori, interesse del 7 % e 20 anni. Così 1 MWh di elettricità vale {hv} EUR come calore. Con il gas a 25 o 50 EUR/MWh l’idrogeno deve rendere {g25} o {g50} EUR/kg. L’idrogeno sostituisce quello da gas naturale, il calore una caldaia a gas. Manca il calore di scarto degli elettrolizzatori. Non è un piano di Volkswagen.",
        ),
        "C12": (
            "Una riserva per carrelli a idrogeno",
            "A Lipsia BMW usa più di 230 carrelli elevatori e trattori a idrogeno. Se l’idrogeno fosse prodotto sul posto, quanto ridurrebbe il picco una riserva, e quanta CO₂ causerebbe?",
            "La flotta usa circa {kg} kg per giorno lavorativo. Senza riserva l’impianto deve avere {p0} MW, con una riserva da 100 kg solo {p100} MW. Con l’elettricità di rete, 1 kg causa {fix} kg di CO₂ se è prodotto quando serve e {clean} kg nelle ore più pulite. L’idrogeno da gas naturale causa {grey} kg.",
            "Impianto più piccolo in MW, secondo la taglia della riserva",
            "Ipotesi: 1,5 kg per veicolo e giorno, da un articolo su un’altra flotta, due turni nei giorni feriali e più rifornimenti al cambio di turno. La CO₂ di ogni ora viene dalla produzione tedesca misurata e dai fattori dell’Umweltbundesamt. La media è {mix} g per kWh. Mancano le importazioni. Con la media annua ogni piano arriva agli stessi {avg} kg: solo i valori orari mostrano che il momento conta. Le ore più economiche danno {low} kg. Lo stabilimento di Lipsia compra il suo idrogeno e avrà una condotta.",
        ),
        "C13": (
            "Energia eolica ora per ora",
            "Sulla pista di prova di Mercedes-Benz a Papenburg nasce un parco eolico da 140 MW. In un anno può coprire circa il 20 % dell’elettricità che serve all’azienda in Germania. Quanta ne userebbe un consumatore costante nella stessa ora, e conviene una batteria?",
            "Un consumatore che in un anno usa tanta elettricità quanta ne produce il parco ne riceve solo il {direct} % nella stessa ora. Una batteria da 4 ore porta la quota al {with4} %. Conviene se ogni MWh in più vale almeno {lost} EUR, anche quando l’eccesso andrebbe altrimenti perso.",
            "Quota della domanda coperta dal vento, secondo la taglia della batteria",
            "Le velocità del vento sono dati meteo del 2025. Ipotesi: una curva di potenza semplice, che dà {fh} ore equivalenti, una domanda costante di {load} MW, una batteria che restituisce l’88 % e costa 110 EUR per kWh, interesse del 7 % e 20 anni. Se l’eccesso si può vendere al prezzo di mercato, ogni MWh deve valere {sell} EUR. Con una batteria a metà prezzo bastano {half} EUR. Anche 48 ore di accumulo arrivano solo al {two} %, perché le calme durano giorni. Le fabbriche reali non hanno una domanda costante.",
        ),
        "C14": (
            "Elettrolizzatori davanti a una linea piena",
            "Terna prevede più ore in cui le linee dal Sud verso il Nord sono piene. Dove potrebbero gli elettrolizzatori usare l’elettricità che resta bloccata?",
            "Solo a sud della linea piena. Con il doppio dell’eolico e del solare del 2023, nel modello restano bloccati {twh} TWh all’anno, e 500 MW di elettrolizzatori al Sud lavorano così {south} ore equivalenti. A nord della linea non ricevono nulla. Per 2.000 ore, eolico e solare devono arrivare a {grow} volte il livello del 2023.",
            "Ore equivalenti all’anno di 500 MW di elettrolizzatori al Sud, secondo la crescita di eolico e solare",
            "Il modello comprende Puglia, Basilicata e Molise con {gw} GW di eolico e solare a fine 2023 e una linea da 4.000 MW. Oggi non resta bloccato quasi nulla. Un collegamento previsto da 600 MW salva {line} TWh, gli elettrolizzatori usano {es} TWh. Il vento di un solo luogo rappresenta tutta la zona, adattato alla produzione reale, quindi i picchi sono troppo alti. Con il 20 % di domanda in più o in meno e il triplo degli impianti, gli elettrolizzatori lavorano {d120} o {d80} ore invece di {three}. Mancano l’elettricità dalla Calabria, le batterie e le altre centrali.",
        ),
        "C15": (
            "All’idrogeno solare non basta il sole",
            "Edison e i suoi partner hanno previsto elettrolizzatori da 60 MW a Brindisi e 100 MW a Taranto per circa 260 milioni di m³ di idrogeno all’anno. Basta l’energia solare?",
            "No. Questa quantità richiede circa {nh} ore equivalenti all’anno. Con 1,7 MW di pannelli per ogni MW di elettrolizzatori il sole ne dà circa {own}. L’idrogeno costa allora {sun} EUR/kg. Con altra elettricità rinnovabile dalla rete a 80 EUR/MWh costa {buy} EUR/kg, perché l’impianto sta fermo meno spesso.",
            "EUR al kg di idrogeno, secondo i MW di pannelli per MW di elettrolizzatori",
            "Il piano pubblico comprende anche elettricità comprata da altri impianti rinnovabili. Il rapporto di 1,7 viene dal primo piano con 220 MW e 380 MW di pannelli. Ipotesi: 2.000 EUR per kW per gli elettrolizzatori e 700 EUR per kW per i pannelli, interesse del 7 %, 20 anni e pannelli fissi. Dati meteo di Brindisi del 2025. Senza rete il rapporto migliore è {best}, con {bc} EUR/kg. Se gli elettrolizzatori costano solo 1.000 EUR per kW, il sole da solo dà {k1} EUR/kg. Il piano corrisponde a {t} t di idrogeno all’anno.",
        ),
        "b11": [
            "Senza oneri",
            "Oneri 20 EUR/MWh",
            "Oneri 40 EUR/MWh",
            "Senza costi d’impianto",
        ],
        "b12": "Nessuna riserva",
        "b13": ["Nessuna batteria", "{} ore"],
        "b14": "{} volte",
        "b15": ["{} MW", "1,7 + rete"],
        "open": "Apri gli studi C11–C15",
        "chkT": "{n} confronti, {ok} superati, {bad} non superati. I modelli sono stati calcolati una seconda volta con GAMS e con un altro metodo in Python.",
        "licT": "Il mio codice e il mio testo: licenza MIT. Prezzi e produzione di elettricità: Bundesnetzagentur, SMARD.de, CC BY 4.0. Meteo: ERA5 di Copernicus tramite Open-Meteo.com, CC BY 4.0. I nomi delle aziende indicano solo da dove viene la domanda. Nessun legame né approvazione, nessun logo e nessun dato aziendale oltre ai fatti pubblici.",
        "s": [
            "Prezzi e produzione di elettricità: Bundesnetzagentur, SMARD.de",
            "Dati meteo: ERA5, Open-Meteo.com",
            "Wolfsburg: Volkswagen",
            "Lipsia: BMW Group",
            "Idrogeno per carrello: Modern Materials Handling",
            "Elettricità per la compressione: Dipartimento dell’Energia USA",
            "CO₂ per combustibile nel 2025: Umweltbundesamt (tedesco)",
            "Papenburg: Mercedes-Benz",
            "Costi delle batterie: Ember",
            "Limiti tra le zone per il 2028: Terna, in un decreto del ministero",
            "Linee piene e collegamenti previsti: Terna",
            "Impianti eolici e solari per regione: Terna, in un annuario",
            "Produzione per regione: Terna, in un annuario",
            "Domanda per regione: Terna, in un annuario",
            "Brindisi e Taranto: European Hydrogen Observatory",
            "220 MW e 380 MW di pannelli: Saipem",
            "Costi degli impianti: IEA",
        ],
    },
    "pa": {
        "h": "ਕਾਰਾਂ ਦੀਆਂ ਕੰਪਨੀਆਂ ਤੇ ਬਿਜਲੀ ਦੀਆਂ ਤਾਰਾਂ ਬਾਰੇ ਪੰਜ ਸਵਾਲ",
        "title": "C11 ਤੋਂ C15: ਕਾਰਾਂ ਦੀਆਂ ਕੰਪਨੀਆਂ ਤੇ ਬਿਜਲੀ ਦੀਆਂ ਤਾਰਾਂ ਬਾਰੇ ਪੰਜ ਸਵਾਲ",
        "intro": "ਜਰਮਨੀ ਤੇ ਇਟਲੀ ਦੇ ਕੰਮਾਂ ’ਚੋਂ ਪੰਜ ਹੋਰ ਸਵਾਲ: ਕਾਰਾਂ ਦੀ ਫ਼ੈਕਟਰੀ ਲਈ ਗਰਮੀ ਜਾਂ ਹਾਈਡ੍ਰੋਜਨ, ਮਾਲ ਚੁੱਕਣ ਵਾਲੀਆਂ ਗੱਡੀਆਂ, ਹਵਾ ਦੀ ਬਿਜਲੀ, ਭਰੀਆਂ ਤਾਰਾਂ ਤੇ ਧੁੱਪ ਤੋਂ ਹਾਈਡ੍ਰੋਜਨ। ਜਵਾਬ ਮੈਂ ਆਪਣੇ ਛੋਟੇ ਮਾਡਲਾਂ ਨਾਲ ਕੱਢੇ। ਮੇਰਾ ਇਨ੍ਹਾਂ ਕੰਪਨੀਆਂ ਨਾਲ ਕੋਈ ਸੰਬੰਧ ਨਹੀਂ ਤੇ ਨਾ ਹੀ ਉਨ੍ਹਾਂ ਨੇ ਇਹ ਕੰਮ ਪਰਖਿਆ।",
        "desc": "ਪੰਜ ਛੋਟੇ ਮਾਡਲ: ਸਸਤੀ ਬਿਜਲੀ ਤੋਂ ਗਰਮੀ ਜਾਂ ਹਾਈਡ੍ਰੋਜਨ, ਗੱਡੀਆਂ ਲਈ ਹਾਈਡ੍ਰੋਜਨ ਦੀ ਟੈਂਕੀ, ਹਵਾ ਦੀ ਬਿਜਲੀ ਤੇ ਬੈਟਰੀ, ਭਰੀਆਂ ਤਾਰਾਂ ਤੇ ਧੁੱਪ ਤੋਂ ਹਾਈਡ੍ਰੋਜਨ।",
        "C11": (
            "ਸਸਤੀ ਬਿਜਲੀ ਤੋਂ ਗਰਮੀ ਜਾਂ ਹਾਈਡ੍ਰੋਜਨ",
            "Volkswagen ਕੰਪਨੀ ਨੇ Wolfsburg ਸ਼ਹਿਰ ਦੇ ਆਪਣੇ ਬਿਜਲੀ ਘਰ ਕੋਲੇ ਤੋਂ ਗੈਸ ਉੱਤੇ ਕਰ ਦਿੱਤੇ। ਉੱਥੋਂ ਬਿਜਲੀ ਤੇ ਗਰਮੀ ਮਿਲਦੀ। ਜੇ ਇਹੋ ਜਿਹੀ ਥਾਂ ਨੂੰ ਸਸਤੀ ਬਿਜਲੀ ਮਿਲੇ ਤਾਂ ਉਹ ਗਰਮੀ ਬਣਾਵੇ ਜਾਂ ਹਾਈਡ੍ਰੋਜਨ?",
            "ਬਹੁਤੀ ਵਾਰ ਗਰਮੀ। 20 EUR/MWh ਫ਼ੀਸਾਂ ਨਾਲ ਬਿਜਲੀ ਵਾਲਾ ਬਾਇਲਰ 2025 ’ਚ {h20} ਘੰਟੇ ਫ਼ਾਇਦੇ ’ਚ ਰਹਿੰਦਾ। ਹਾਈਡ੍ਰੋਜਨ ਦੀਆਂ ਮਸ਼ੀਨਾਂ ਬਹੁਤ ਮਹਿੰਗੀਆਂ, ਸੋ ਓਨੀ ਕਮਾਈ ਤਾਂ ਹੀ ਜੇ ਹਾਈਡ੍ਰੋਜਨ {need} ਯੂਰੋ ਕਿਲੋ ਵਿਕੇ। ਸਾਫ਼ ਬਿਜਲੀ ਦੀ 1 MWh ਗਰਮੀ ਬਣ ਕੇ {ch} ਕਿਲੋ CO₂ ਬਚਾਉਂਦੀ ਤੇ ਹਾਈਡ੍ਰੋਜਨ ਬਣ ਕੇ {cg} ਕਿਲੋ।",
            "ਬਾਇਲਰ ਦੇ ਬਰਾਬਰ ਆਉਣ ਲਈ ਹਾਈਡ੍ਰੋਜਨ ਦਾ ਭਾਅ, ਯੂਰੋ ਪ੍ਰਤੀ ਕਿਲੋ",
            "ਮੰਨਿਆ ਹੋਇਆ: ਗੈਸ 35 EUR/MWh, CO₂ 80 ਯੂਰੋ ਟਨ, ਬਾਇਲਰ 150 ਯੂਰੋ ਤੇ ਹਾਈਡ੍ਰੋਜਨ ਦੀ ਮਸ਼ੀਨ 2,000 ਯੂਰੋ ਪ੍ਰਤੀ kW, 7 % ਵਿਆਜ ਤੇ 20 ਸਾਲ। ਇਸ ਹਿਸਾਬ ਨਾਲ 1 MWh ਬਿਜਲੀ ਦੀ ਗਰਮੀ {hv} ਯੂਰੋ ਦੀ। ਗੈਸ 25 ਜਾਂ 50 EUR/MWh ਹੋਵੇ ਤਾਂ ਹਾਈਡ੍ਰੋਜਨ {g25} ਜਾਂ {g50} ਯੂਰੋ ਕਿਲੋ ਚਾਹੀਦੀ। ਮਸ਼ੀਨਾਂ ਦੀ ਵਾਧੂ ਗਰਮੀ ਨਹੀਂ ਗਿਣੀ। ਇਹ Volkswagen ਦੀ ਕੋਈ ਯੋਜਨਾ ਨਹੀਂ।",
        ),
        "C12": (
            "ਹਾਈਡ੍ਰੋਜਨ ਵਾਲੀਆਂ ਗੱਡੀਆਂ ਲਈ ਟੈਂਕੀ",
            "BMW ਕੰਪਨੀ Leipzig ਸ਼ਹਿਰ ਦੀ ਫ਼ੈਕਟਰੀ ’ਚ ਮਾਲ ਚੁੱਕਣ ਵਾਲੀਆਂ 230 ਤੋਂ ਵੱਧ ਗੱਡੀਆਂ ਹਾਈਡ੍ਰੋਜਨ ਨਾਲ ਚਲਾਉਂਦੀ। ਜੇ ਹਾਈਡ੍ਰੋਜਨ ਉੱਥੇ ਹੀ ਬਣੇ ਤਾਂ ਟੈਂਕੀ ਨਾਲ ਮਸ਼ੀਨ ਕਿੰਨੀ ਛੋਟੀ ਹੋ ਸਕਦੀ, ਤੇ CO₂ ਕਿੰਨੀ ਨਿਕਲੇ?",
            "ਗੱਡੀਆਂ ਨੂੰ ਕੰਮ ਵਾਲੇ ਦਿਨ ਲਗਭਗ {kg} ਕਿਲੋ ਚਾਹੀਦੀ। ਟੈਂਕੀ ਤੋਂ ਬਿਨਾਂ {p0} MW ਦੀ ਮਸ਼ੀਨ ਲੱਗਦੀ, 100 ਕਿਲੋ ਵਾਲੀ ਟੈਂਕੀ ਨਾਲ ਸਿਰਫ਼ {p100} MW। ਆਮ ਬਿਜਲੀ ਨਾਲ ਲੋੜ ਵੇਲੇ ਬਣਾਈਏ ਤਾਂ ਇੱਕ ਕਿਲੋ ਪਿੱਛੇ {fix} ਕਿਲੋ CO₂, ਸਭ ਤੋਂ ਸਾਫ਼ ਘੰਟਿਆਂ ’ਚ {clean} ਕਿਲੋ। ਗੈਸ ਤੋਂ ਬਣਾਈਏ ਤਾਂ {grey} ਕਿਲੋ।",
            "ਸਭ ਤੋਂ ਛੋਟੀ ਮਸ਼ੀਨ MW ’ਚ, ਟੈਂਕੀ ਮੁਤਾਬਕ",
            "ਮੰਨਿਆ ਹੋਇਆ: ਇੱਕ ਗੱਡੀ ਨੂੰ ਦਿਨ ਦੀ 1.5 ਕਿਲੋ, ਕਿਸੇ ਹੋਰ ਥਾਂ ਦੀ ਛਪੀ ਖ਼ਬਰ ਤੋਂ, ਕੰਮ ਵਾਲੇ ਦਿਨ ਦੋ ਸ਼ਿਫ਼ਟਾਂ ਤੇ ਸ਼ਿਫ਼ਟ ਬਦਲਣ ਵੇਲੇ ਵੱਧ ਭਰਾਈ। ਹਰ ਘੰਟੇ ਦੀ CO₂ ਜਰਮਨੀ ਦੀ ਮਾਪੀ ਹੋਈ ਬਿਜਲੀ ਤੋਂ ਗਿਣੀ। ਔਸਤ {mix} ਗ੍ਰਾਮ ਪ੍ਰਤੀ kWh। ਬਾਹਰੋਂ ਆਈ ਬਿਜਲੀ ਨਹੀਂ ਗਿਣੀ। ਸਾਲ ਦੀ ਔਸਤ ਨਾਲ ਹਰ ਤਰੀਕੇ ਦਾ ਜਵਾਬ {avg} ਕਿਲੋ ਹੀ ਆਉਂਦਾ, ਘੰਟੇ-ਘੰਟੇ ਦੇ ਹਿਸਾਬ ਨਾਲ ਫ਼ਰਕ ਦਿਸਦਾ। ਸਭ ਤੋਂ ਸਸਤੇ ਘੰਟਿਆਂ ’ਚ {low} ਕਿਲੋ। Leipzig ਦੀ ਫ਼ੈਕਟਰੀ ਹਾਈਡ੍ਰੋਜਨ ਖ਼ਰੀਦਦੀ ਤੇ ਉੱਥੇ ਪਾਈਪ ਵੀ ਆ ਰਹੀ।",
        ),
        "C13": (
            "ਹਵਾ ਦੀ ਬਿਜਲੀ ਘੰਟੇ-ਘੰਟੇ",
            "Mercedes-Benz ਦੀ Papenburg ਵਾਲੀ ਥਾਂ, ਜਿੱਥੇ ਕਾਰਾਂ ਪਰਖਦੇ, ਉੱਥੇ 140 MW ਦੀਆਂ ਪੌਣ ਚੱਕੀਆਂ ਲੱਗ ਰਹੀਆਂ। ਜਰਮਨੀ ’ਚ ਕੰਪਨੀ ਨੂੰ ਸਾਲ ਦੀ ਜਿੰਨੀ ਬਿਜਲੀ ਚਾਹੀਦੀ, ਉਹਦਾ ਲਗਭਗ 20 % ਇੱਥੋਂ ਆ ਸਕਦਾ। ਜਿਹਨੂੰ ਹਰ ਵੇਲੇ ਇੱਕੋ ਜਿਹੀ ਬਿਜਲੀ ਚਾਹੀਦੀ, ਉਹ ਉਸੇ ਘੰਟੇ ਕਿੰਨੀ ਵਰਤ ਸਕਦਾ, ਤੇ ਬੈਟਰੀ ਦਾ ਫ਼ਾਇਦਾ?",
            "ਜੇ ਲੋੜ ਸਾਲ ਦੀ ਓਨੀ ਹੀ ਹੋਵੇ ਜਿੰਨੀ ਬਿਜਲੀ ਬਣਦੀ, ਤਾਂ ਵੀ ਉਸੇ ਘੰਟੇ ਸਿਰਫ਼ {direct} % ਮਿਲਦੀ। 4 ਘੰਟੇ ਵਾਲੀ ਬੈਟਰੀ ਨਾਲ {with4} %। ਬੈਟਰੀ ਤਾਂ ਹੀ ਪੁੱਗਦੀ ਜੇ ਹਰ ਵਾਧੂ MWh ਘੱਟੋ-ਘੱਟ {lost} ਯੂਰੋ ਦੀ ਹੋਵੇ, ਭਾਵੇਂ ਵਾਧੂ ਬਿਜਲੀ ਉਂਝ ਅਜਾਈਂ ਜਾਂਦੀ ਹੋਵੇ।",
            "ਲੋੜ ਦਾ ਹਿੱਸਾ ਜਿਹੜਾ ਹਵਾ ਤੋਂ ਪੂਰਾ ਹੁੰਦਾ, ਬੈਟਰੀ ਮੁਤਾਬਕ",
            "ਹਵਾ ਦੇ ਅੰਕੜੇ 2025 ਦੇ ਮੌਸਮ ਤੋਂ। ਮੰਨਿਆ ਹੋਇਆ: ਚੱਕੀਆਂ ਸਾਲ ’ਚ {fh} ਘੰਟੇ ਪੂਰੀਆਂ ਚੱਲਦੀਆਂ, ਲੋੜ ਹਰ ਵੇਲੇ {load} MW, ਬੈਟਰੀ 88 % ਵਾਪਸ ਦਿੰਦੀ ਤੇ 110 ਯੂਰੋ ਪ੍ਰਤੀ kWh, 7 % ਵਿਆਜ ਤੇ 20 ਸਾਲ। ਜੇ ਵਾਧੂ ਬਿਜਲੀ ਵਿਕ ਸਕੇ ਤਾਂ ਹਰ MWh {sell} ਯੂਰੋ ਦੀ ਚਾਹੀਦੀ। ਬੈਟਰੀ ਅੱਧੇ ਮੁੱਲ ਦੀ ਹੋਵੇ ਤਾਂ {half} ਯੂਰੋ। 48 ਘੰਟੇ ਵਾਲੀ ਬੈਟਰੀ ਨਾਲ ਵੀ ਸਿਰਫ਼ {two} %, ਕਿਉਂਕਿ ਕਈ ਵਾਰ ਹਵਾ ਕਈ-ਕਈ ਦਿਨ ਨਹੀਂ ਚੱਲਦੀ। ਅਸਲੀ ਫ਼ੈਕਟਰੀਆਂ ਦੀ ਲੋੜ ਇੱਕੋ ਜਿਹੀ ਨਹੀਂ ਹੁੰਦੀ।",
        ),
        "C14": (
            "ਭਰੀਆਂ ਤਾਰਾਂ ਤੋਂ ਪਹਿਲਾਂ ਹਾਈਡ੍ਰੋਜਨ ਦੀਆਂ ਮਸ਼ੀਨਾਂ",
            "ਇਟਲੀ ਦੀਆਂ ਬਿਜਲੀ ਦੀਆਂ ਤਾਰਾਂ Terna ਕੰਪਨੀ ਸਾਂਭਦੀ। ਉਹ ਕਹਿੰਦੀ ਕਿ ਦੱਖਣ ਤੋਂ ਉੱਤਰ ਵਾਲੀਆਂ ਤਾਰਾਂ ਅੱਗੇ ਜਾ ਕੇ ਹੋਰ ਘੰਟੇ ਭਰੀਆਂ ਰਹਿਣਗੀਆਂ। ਜਿਹੜੀ ਬਿਜਲੀ ਫਸ ਜਾਂਦੀ, ਉਹ ਹਾਈਡ੍ਰੋਜਨ ਦੀਆਂ ਮਸ਼ੀਨਾਂ ਕਿੱਥੇ ਵਰਤ ਸਕਦੀਆਂ?",
            "ਸਿਰਫ਼ ਭਰੀਆਂ ਤਾਰਾਂ ਤੋਂ ਦੱਖਣ ਵਾਲੇ ਪਾਸੇ। ਜੇ ਹਵਾ ਤੇ ਧੁੱਪ ਦੀ ਬਿਜਲੀ 2023 ਨਾਲੋਂ ਦੁੱਗਣੀ ਹੋ ਜਾਵੇ ਤਾਂ ਮਾਡਲ ’ਚ ਸਾਲ ਦੀ {twh} TWh ਫਸਦੀ, ਤੇ ਦੱਖਣ ’ਚ 500 MW ਦੀਆਂ ਮਸ਼ੀਨਾਂ {south} ਘੰਟੇ ਪੂਰੀਆਂ ਚੱਲਦੀਆਂ। ਉੱਤਰ ਵਾਲੇ ਪਾਸੇ ਕੁਝ ਨਹੀਂ ਮਿਲਦਾ। 2,000 ਘੰਟਿਆਂ ਲਈ ਇਹ ਬਿਜਲੀ 2023 ਨਾਲੋਂ {grow} ਗੁਣਾ ਚਾਹੀਦੀ।",
            "ਦੱਖਣ ’ਚ 500 MW ਦੀਆਂ ਮਸ਼ੀਨਾਂ ਦੇ ਪੂਰੇ ਘੰਟੇ, ਹਵਾ ਤੇ ਧੁੱਪ ਦੀ ਬਿਜਲੀ ਮੁਤਾਬਕ",
            "ਮਾਡਲ ’ਚ ਇਟਲੀ ਦੇ ਤਿੰਨ ਸੂਬੇ ਆ: Puglia, Basilicata ਤੇ Molise, 2023 ਦੇ ਅਖ਼ੀਰ ’ਚ {gw} GW ਹਵਾ ਤੇ ਧੁੱਪ ਦੀ ਬਿਜਲੀ, ਤੇ 4,000 MW ਦੀਆਂ ਤਾਰਾਂ। ਅੱਜ ਲਗਭਗ ਕੁਝ ਨਹੀਂ ਫਸਦਾ। 600 MW ਦੀ ਨਵੀਂ ਤਾਰ {line} TWh ਬਚਾਉਂਦੀ ਤੇ ਮਸ਼ੀਨਾਂ {es} TWh ਵਰਤਦੀਆਂ। ਇੱਕੋ ਥਾਂ ਦੀ ਹਵਾ ਸਾਰੇ ਇਲਾਕੇ ਲਈ ਮੰਨੀ, ਸੋ ਸਿਖਰ ਅਸਲ ਨਾਲੋਂ ਉੱਚੇ। ਤਿੰਨ ਗੁਣਾ ਬਿਜਲੀ ਨਾਲ ਜੇ ਲੋੜ 20 % ਵੱਧ ਜਾਂ ਘੱਟ ਹੋਵੇ ਤਾਂ {three} ਦੀ ਥਾਂ {d120} ਜਾਂ {d80} ਘੰਟੇ। Calabria ਦੀ ਬਿਜਲੀ, ਬੈਟਰੀਆਂ ਤੇ ਹੋਰ ਬਿਜਲੀ ਘਰ ਨਹੀਂ ਗਿਣੇ।",
        ),
        "C15": (
            "ਧੁੱਪ ਤੋਂ ਹਾਈਡ੍ਰੋਜਨ: ਸਿਰਫ਼ ਸੂਰਜ ਕਾਫ਼ੀ ਨਹੀਂ",
            "Edison ਤੇ ਉਹਦੇ ਸਾਥੀਆਂ ਨੇ ਇਟਲੀ ਦੇ Brindisi ’ਚ 60 MW ਤੇ Taranto ’ਚ 100 MW ਦੀਆਂ ਮਸ਼ੀਨਾਂ ਸੋਚੀਆਂ, ਸਾਲ ਦੀ ਲਗਭਗ 26 ਕਰੋੜ m³ ਹਾਈਡ੍ਰੋਜਨ ਲਈ। ਕੀ ਧੁੱਪ ਦੀ ਬਿਜਲੀ ਕਾਫ਼ੀ ਆ?",
            "ਨਹੀਂ। ਏਨੀ ਹਾਈਡ੍ਰੋਜਨ ਲਈ ਮਸ਼ੀਨਾਂ ਸਾਲ ’ਚ ਲਗਭਗ {nh} ਘੰਟੇ ਪੂਰੀਆਂ ਚੱਲਣ। ਇੱਕ MW ਮਸ਼ੀਨ ਪਿੱਛੇ 1.7 MW ਪੈਨਲ ਹੋਣ ਤਾਂ ਸੂਰਜ ਲਗਭਗ {own} ਘੰਟੇ ਦਿੰਦਾ। ਫਿਰ ਹਾਈਡ੍ਰੋਜਨ {sun} ਯੂਰੋ ਕਿਲੋ। ਬਾਕੀ ਸਾਫ਼ ਬਿਜਲੀ 80 EUR/MWh ਉੱਤੇ ਖ਼ਰੀਦੀਏ ਤਾਂ {buy} ਯੂਰੋ ਕਿਲੋ, ਕਿਉਂਕਿ ਮਸ਼ੀਨਾਂ ਘੱਟ ਵਿਹਲੀਆਂ ਰਹਿੰਦੀਆਂ।",
            "ਹਾਈਡ੍ਰੋਜਨ ਦਾ ਖ਼ਰਚਾ ਯੂਰੋ ਪ੍ਰਤੀ ਕਿਲੋ, ਇੱਕ MW ਮਸ਼ੀਨ ਪਿੱਛੇ ਪੈਨਲਾਂ ਮੁਤਾਬਕ",
            "ਛਪੀ ਯੋਜਨਾ ’ਚ ਹੋਰ ਥਾਵਾਂ ਦੀ ਸਾਫ਼ ਬਿਜਲੀ ਖ਼ਰੀਦਣ ਦੀ ਗੱਲ ਵੀ ਆ। 1.7 ਦਾ ਅੰਕੜਾ ਪਹਿਲੀ ਯੋਜਨਾ ਤੋਂ: 220 MW ਮਸ਼ੀਨਾਂ ਤੇ 380 MW ਪੈਨਲ। ਮੰਨਿਆ ਹੋਇਆ: ਮਸ਼ੀਨਾਂ 2,000 ਯੂਰੋ ਤੇ ਪੈਨਲ 700 ਯੂਰੋ ਪ੍ਰਤੀ kW, 7 % ਵਿਆਜ ਤੇ 20 ਸਾਲ। ਮੌਸਮ 2025 ਦਾ, Brindisi ਦਾ। ਖ਼ਰੀਦੀ ਬਿਜਲੀ ਤੋਂ ਬਿਨਾਂ ਸਭ ਤੋਂ ਵਧੀਆ {best} MW ਪੈਨਲ, {bc} ਯੂਰੋ ਕਿਲੋ। ਮਸ਼ੀਨਾਂ 1,000 ਯੂਰੋ ਪ੍ਰਤੀ kW ਹੋਣ ਤਾਂ ਸਿਰਫ਼ ਧੁੱਪ ਨਾਲ {k1} ਯੂਰੋ ਕਿਲੋ। ਯੋਜਨਾ ਸਾਲ ਦੀ {t} ਟਨ ਹਾਈਡ੍ਰੋਜਨ ਬਣਦੀ।",
        ),
        "b11": ["ਬਿਨਾਂ ਫ਼ੀਸ", "ਫ਼ੀਸ 20 EUR/MWh", "ਫ਼ੀਸ 40 EUR/MWh", "ਮਸ਼ੀਨਾਂ ਦੇ ਖ਼ਰਚੇ ਬਿਨਾਂ"],
        "b12": "ਬਿਨਾਂ ਟੈਂਕੀ",
        "b13": ["ਬਿਨਾਂ ਬੈਟਰੀ", "{} ਘੰਟੇ"],
        "b14": "{} ਗੁਣਾ",
        "b15": ["{} MW", "1.7 + ਖ਼ਰੀਦੀ"],
        "open": "C11 ਤੋਂ C15 ਖੋਲ੍ਹੋ",
        "chkT": "{n} ਮੁਕਾਬਲੇ, {ok} ਠੀਕ, {bad} ਗ਼ਲਤ। ਮਾਡਲ GAMS ’ਚ ਤੇ Python ਦੇ ਦੂਜੇ ਤਰੀਕੇ ਨਾਲ ਦੂਜੀ ਵਾਰ ਗਿਣੇ।",
        "licT": "ਮੇਰਾ ਕੋਡ ਤੇ ਲਿਖਤ: MIT ਲਾਇਸੰਸ। ਬਿਜਲੀ ਦੇ ਭਾਅ ਤੇ ਅੰਕੜੇ: Bundesnetzagentur, SMARD.de, CC BY 4.0। ਮੌਸਮ: Copernicus ਦਾ ERA5, Open-Meteo.com ਤੋਂ, CC BY 4.0। ਕੰਪਨੀਆਂ ਦੇ ਨਾਂ ਸਿਰਫ਼ ਇਹ ਦੱਸਦੇ ਕਿ ਸਵਾਲ ਕਿੱਥੋਂ ਆਇਆ। ਮੇਰਾ ਉਨ੍ਹਾਂ ਨਾਲ ਕੋਈ ਸੰਬੰਧ ਨਹੀਂ, ਕੋਈ ਲੋਗੋ ਨਹੀਂ ਤੇ ਛਪੀ ਜਾਣਕਾਰੀ ਤੋਂ ਬਿਨਾਂ ਕੋਈ ਅੰਕੜਾ ਨਹੀਂ।",
        "s": [
            "ਬਿਜਲੀ ਦੇ ਭਾਅ ਤੇ ਅੰਕੜੇ: Bundesnetzagentur, SMARD.de",
            "ਮੌਸਮ: ERA5, Open-Meteo.com",
            "Wolfsburg: Volkswagen",
            "Leipzig: BMW Group",
            "ਇੱਕ ਗੱਡੀ ਦੀ ਹਾਈਡ੍ਰੋਜਨ: Modern Materials Handling",
            "ਦਬਾਉਣ ਦੀ ਬਿਜਲੀ: ਅਮਰੀਕਾ ਦਾ ਊਰਜਾ ਵਿਭਾਗ",
            "2025 ’ਚ ਬਾਲਣ ਦੀ CO₂: Umweltbundesamt (ਜਰਮਨ)",
            "Papenburg: Mercedes-Benz",
            "ਬੈਟਰੀ ਦਾ ਖ਼ਰਚਾ: Ember",
            "2028 ਲਈ ਤਾਰਾਂ ਦੀ ਹੱਦ: Terna, ਇਟਲੀ ਦੇ ਮੰਤਰਾਲੇ ਦੇ ਕਾਗਜ਼ ’ਚ (ਇਤਾਲਵੀ)",
            "ਭਰੀਆਂ ਤੇ ਨਵੀਆਂ ਤਾਰਾਂ: Terna (ਇਤਾਲਵੀ)",
            "ਸੂਬਿਆਂ ਦੀਆਂ ਪੌਣ ਚੱਕੀਆਂ ਤੇ ਪੈਨਲ: Terna (ਇਤਾਲਵੀ)",
            "ਸੂਬਿਆਂ ’ਚ ਬਣੀ ਬਿਜਲੀ: Terna (ਇਤਾਲਵੀ)",
            "ਸੂਬਿਆਂ ਦੀ ਲੋੜ: Terna (ਇਤਾਲਵੀ)",
            "Brindisi ਤੇ Taranto: European Hydrogen Observatory",
            "220 MW ਤੇ 380 MW ਪੈਨਲ: Saipem",
            "ਮਸ਼ੀਨਾਂ ਦਾ ਖ਼ਰਚਾ: IEA",
        ],
    },
}
# badges and short labels are the same as for C01 to C05
T = {
    code: {
        **{
            k: v
            for k, v in ONE[code].items()
            if k
            in (
                "ev",
                "rel",
                "lim",
                "chk",
                "chkM",
                "cols",
                "lic",
                "src",
                "fig",
                "sources",
            )
        },
        **t,
    }
    for code, t in T.items()
}


def bars(i, code):
    """Label, value, decimals, unit of every bar. A fifth entry makes the bar grey."""
    t = T[code]
    comma = "," if code in ("de", "it") else "."

    def point(x):
        return f"{round(x, 2 if x == c15["best"] else 1):g}".replace(".", comma)

    if i == "C11":
        return [
            *((n, v, 1, "") for n, v in zip(t["b11"], c11["h2_needed"].values())),
            (t["b11"][3], c11["same_running"], 1, "", "grey"),
        ]
    if i == "C12":
        return [
            (t["b12"] if k == "0" else f"{k} kg", v, 1, " MW")
            for k, v in c12["peak"].items()
        ]
    if i == "C13":
        return [
            (t["b13"][0], c13["direct"] * 100, 0, " %"),
            *(
                (t["b13"][1].format(k), c13["size"][k]["match"] * 100, 0, " %")
                for k in ("4", "12", "24", "48")
            ),
        ]
    if i == "C14":
        return [
            (t["b14"].format(point(float(k))), v["hours"], 0, "")
            for k, v in c14["growth"].items()
        ]
    r = c15["ratio"]
    return [
        *(
            (t["b15"][0].format(point(x)), r[k]["eur_kg"], 1, "")
            for k, x in (
                ("1", 1),
                ("plan", c15["plan_ratio"]),
                ("best", c15["best"]),
                ("4", 4),
            )
        ),
        (t["b15"][1], c15["bought"]["eur_kg"], 1, "", "grey"),
    ]


companies3 = Studies(
    IDS,
    T,
    N,
    CHECKS,
    bars,
    EVIDENCE,
    "c11-c15",
    "company-questions-3",
    "companies-3",
    "company_batch3_gate.png",
    (1650, 1800),
    SOURCES,
    RELATED,
)
