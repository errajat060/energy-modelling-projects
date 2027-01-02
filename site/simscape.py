"""The section with the Simulink and Simscape models on the four home pages.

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
        "h": "Whole plants in Simulink and Simscape",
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
        "h": "Ganze Anlagen in Simulink und Simscape",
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
    "it": {
        "h": "Interi impianti in Simulink e Simscape",
        "p": "Due impianti di elettrolisi, due serbatoi di idrogeno, una cella a combustibile e un accumulo di calore come reti fisiche. Le linee blu sono elettriche, quelle arancioni portano calore e quelle viola portano idrogeno.",
        "zoom": "Apri l’immagine grande",
        "skills": "Competenze usate",
        "open": "Apri il modello",
        "paper": "Leggi l’articolo (PDF, in inglese)",
        "note": "Simscape e Python danno gli stessi risultati. Questo verifica i programmi, non un impianto reale. Strumenti di IA hanno aiutato. Gli articoli non hanno revisione paritaria.",
        "models": {
            "pem-electrolyzer-model": (
                "Impianto con elettrolizzatore PEM",
                "Quanta corrente sopporta il raffreddamento? A lungo circa 1.160 A. A 2.000 A lo stack arriverebbe a 94 °C.",
                "Schema Simscape: raddrizzatore, stack PEM, circuito dell’acqua con raffreddatore e linea dell’idrogeno, con tre regolatori PI",
                "Grafico: corrente, temperatura e pressione dopo un salto di carico, uguali in Simscape e Python",
                ["Componenti propri nel linguaggio Simscape", "Reti per elettricità, calore e gas", "Tre regolatori PI", "Modello costruito da uno script"],
            ),
            "alkaline-electrolysis-plant-balance": (
                "Impianto di elettrolisi alcalina",
                "Durante una fermata conviene tenere caldo l’impianto o lasciarlo raffreddare? Per 4 ore un riscaldatore consuma 9,0 kWh. Un riavvio richiede solo 0,6 kWh di elettricità in più.",
                "Schema Simscape: raddrizzatore, stack alcalino, accumulo di calore, tre perdite di calore e un regolatore PI per caldo e freddo",
                "Grafico: elettricità per tenere caldo l’impianto e per il riavvio, e il tempo fino a 80 °C",
                ["Componenti propri nel linguaggio Simscape", "Accumulo di calore, convezione e irraggiamento", "Regolazione PI per caldo e freddo", "Otto carichi e sette fermate con uno script"],
            ),
            "compressed-hydrogen-bunkering": (
                "Riempimento di un serbatoio di idrogeno",
                "Quanto si scalda il gas? A 350 bar arriva a 53 °C con una parete in acciaio e arriverebbe a 123 °C senza. Con la parete entra il 18 % di idrogeno in più.",
                "Schema Simscape: fonte di idrogeno, distributore e serbatoio in una rete di gas, con calore che passa da una parete in acciaio all’aria",
                "Grafico: temperatura del gas durante il riempimento, con e senza parete in acciaio",
                ["Rete di gas con idrogeno reale", "Calore attraverso una parete in acciaio", "Tabella con 729 stati del gas", "Undici casi con uno script"],
            ),
            "metal-hydride-tank-heat-transfer": (
                "Serbatoio a idruri metallici",
                "Quanto deve essere calda l’acqua per svuotare il serbatoio alla stessa velocità con cui si riempie? Circa 65 °C per uno strato di 10 mm. Con acqua a 20 °C lo svuotamento dura 47 minuti invece di 7.",
                "Schema Simscape: acqua, scambio termico e uno strato di idruro metallico che assorbe o rilascia idrogeno",
                "Grafico: tempo per svuotare lo strato con acqua da 20 a 80 °C, uguale in Simscape e Python",
                ["Componente proprio con 40 strati", "Scambio termico con una reazione chimica", "30 casi con uno script", "Si ferma da solo al 90 %"],
            ),
            "solar-hydrogen-microgrid-sizing": (
                "Cella a combustibile di una rete solare isolata",
                "Basta un rendimento fisso per dimensionare la rete? A piena potenza sì. Di notte la cella lavora a carico parziale e rende di più, quindi bastano 28,7 kW di solare invece di 31,2 kW. Se ventole e convertitore prendono il 10 % della potenza, sono 30,7 kW.",
                "Schema Simscape: cella a combustibile, sensore di corrente, condensatore e un convertitore che alimenta la rete isolata",
                "Grafico: elettricità per kg di idrogeno in base alla potenza, e le taglie migliori di solare, elettrolizzatore e cella a combustibile",
                ["Cella a combustibile in Simscape Electrical", "Componente proprio per il convertitore", "Curva usata in Python e GAMS", "Un giorno di funzionamento"],
            ),
            "electrolyzer-waste-heat-district-energy": (
                "Calore di scarto con un accumulo",
                "Un accumulo più grande è sempre meglio? No. Il migliore è di circa 20 m³, con 962 EUR per le quattro ore. Con 100 m³ sono 973 EUR, perché l’acqua diventa solo tiepida.",
                "Schema Simscape: calore di scarto di un elettrolizzatore, pompa di calore, accumulo d’acqua con perdita di calore e case",
                "Grafico: temperatura dell’accumulo in quattro ore, e il costo per diverse grandezze",
                ["Due componenti propri nel linguaggio Simscape", "Rete di calore con accumulo e perdita", "Pompa di calore che dipende dalla temperatura", "Otto grandezze con uno script"],
            ),
        },
    },
    "pa": {
        "h": "ਪੂਰੀਆਂ ਮਸ਼ੀਨਾਂ ਕੰਪਿਊਟਰ ’ਚ ਜੋੜੀਆਂ: Simulink ਤੇ Simscape",
        "p": "ਹਾਈਡ੍ਰੋਜਨ ਬਣਾਉਣ ਵਾਲੀਆਂ ਦੋ ਮਸ਼ੀਨਾਂ, ਦੋ ਟੈਂਕੀਆਂ, ਬਿਜਲੀ ਬਣਾਉਣ ਵਾਲਾ ਇੱਕ ਸੈੱਲ ਤੇ ਗਰਮ ਪਾਣੀ ਦੀ ਇੱਕ ਟੈਂਕੀ। ਨੀਲੀਆਂ ਲਾਈਨਾਂ ਬਿਜਲੀ ਦੀਆਂ ਨੇ, ਸੰਤਰੀ ਗਰਮੀ ਦੀਆਂ ਤੇ ਜਾਮਣੀ ਹਾਈਡ੍ਰੋਜਨ ਦੀਆਂ।",
        "zoom": "ਵੱਡੀ ਤਸਵੀਰ ਖੋਲ੍ਹੋ",
        "skills": "ਕਿਹੜਾ ਹੁਨਰ ਲੱਗਿਆ",
        "open": "ਮਾਡਲ ਖੋਲ੍ਹੋ (ਅੰਗਰੇਜ਼ੀ)",
        "paper": "ਲੇਖ ਪੜ੍ਹੋ (PDF, ਅੰਗਰੇਜ਼ੀ)",
        "note": "Simscape ਤੇ Python ਦੇ ਨੰਬਰ ਮਿਲਦੇ ਨੇ। ਇਸ ਨਾਲ ਹਿਸਾਬ ਦੀ ਪਰਖ ਹੁੰਦੀ ਆ, ਅਸਲੀ ਮਸ਼ੀਨ ਦੀ ਨਹੀਂ। AI ਨੇ ਵੀ ਮਦਦ ਕੀਤੀ। ਲੇਖ ਬਾਹਰਲੇ ਮਾਹਰਾਂ ਨੇ ਨਹੀਂ ਪਰਖੇ।",
        "models": {
            "pem-electrolyzer-model": (
                "PEM ਵਾਲੀ ਮਸ਼ੀਨ",
                "ਠੰਢਾ ਰੱਖਣ ਵਾਲਾ ਯੰਤਰ ਕਿੰਨਾ ਕਰੰਟ ਝੱਲ ਲੈਂਦਾ? ਲੰਮੇ ਸਮੇਂ ਲਈ ਲਗਭਗ 1,160 A। 2,000 A ’ਤੇ ਮਸ਼ੀਨ 94 °C ਤੱਕ ਗਰਮ ਹੋ ਜਾਊ।",
                "Simscape ਦਾ ਨਕਸ਼ਾ: ਬਿਜਲੀ, PEM ਮਸ਼ੀਨ, ਠੰਢੇ ਪਾਣੀ ਦਾ ਚੱਕਰ ਤੇ ਹਾਈਡ੍ਰੋਜਨ ਦੀ ਪਾਈਪ",
                "ਗ੍ਰਾਫ਼: ਜ਼ੋਰ ਵਧਾਉਣ ਤੋਂ ਬਾਅਦ ਕਰੰਟ, ਗਰਮੀ ਤੇ ਦਬਾਅ, Simscape ਤੇ Python ’ਚ ਇੱਕੋ ਜਿਹੇ",
                ["ਆਪਣੇ ਬਣਾਏ ਪੁਰਜ਼ੇ", "ਬਿਜਲੀ, ਗਰਮੀ ਤੇ ਗੈਸ ਇਕੱਠੀਆਂ", "ਤਿੰਨ ਆਟੋਮੈਟਿਕ ਕੰਟਰੋਲ", "ਮਾਡਲ ਕੋਡ ਨਾਲ ਬਣਦਾ"],
            ),
            "alkaline-electrolysis-plant-balance": (
                "ਐਲਕਲਾਈਨ ਮਸ਼ੀਨ",
                "ਮਸ਼ੀਨ ਬੰਦ ਹੋਵੇ ਤਾਂ ਗਰਮ ਰੱਖੀਏ ਜਾਂ ਠੰਢੀ ਹੋਣ ਦੇਈਏ? 4 ਘੰਟਿਆਂ ਲਈ ਹੀਟਰ 9.0 kWh ਖਾਂਦਾ। ਦੁਬਾਰਾ ਚਾਲੂ ਕਰਨ ’ਤੇ ਸਿਰਫ਼ 0.6 kWh ਵੱਧ ਬਿਜਲੀ ਲੱਗਦੀ ਆ।",
                "Simscape ਦਾ ਨਕਸ਼ਾ: ਬਿਜਲੀ, ਐਲਕਲਾਈਨ ਮਸ਼ੀਨ, ਗਰਮੀ ਦਾ ਭੰਡਾਰ ਤੇ ਗਰਮੀ ਨਿਕਲਣ ਦੇ ਤਿੰਨ ਰਾਹ",
                "ਗ੍ਰਾਫ਼: ਗਰਮ ਰੱਖਣ ਤੇ ਦੁਬਾਰਾ ਚਲਾਉਣ ਦੀ ਬਿਜਲੀ, ਤੇ 80 °C ਤੱਕ ਪਹੁੰਚਣ ਦਾ ਸਮਾਂ",
                ["ਆਪਣੇ ਬਣਾਏ ਪੁਰਜ਼ੇ", "ਗਰਮੀ ਸਾਂਭਣੀ ਤੇ ਗੁਆਉਣੀ", "ਗਰਮ ਠੰਢਾ ਆਪ ਕੰਟਰੋਲ ਹੁੰਦਾ", "ਅੱਠ ਜ਼ੋਰ ਤੇ ਸੱਤ ਵਾਰ ਬੰਦ"],
            ),
            "compressed-hydrogen-bunkering": (
                "ਹਾਈਡ੍ਰੋਜਨ ਦੀ ਟੈਂਕੀ ਭਰਨੀ",
                "ਗੈਸ ਕਿੰਨੀ ਗਰਮ ਹੁੰਦੀ ਆ? 350 bar ’ਤੇ ਸਟੀਲ ਦੀ ਕੰਧ ਨਾਲ 53 °C, ਤੇ ਕੰਧ ਨਾ ਹੋਵੇ ਤਾਂ 123 °C। ਕੰਧ ਨਾਲ 18 % ਵੱਧ ਹਾਈਡ੍ਰੋਜਨ ਪੈਂਦੀ ਆ।",
                "Simscape ਦਾ ਨਕਸ਼ਾ: ਹਾਈਡ੍ਰੋਜਨ, ਭਰਨ ਵਾਲਾ ਪੰਪ ਤੇ ਟੈਂਕੀ, ਗਰਮੀ ਸਟੀਲ ਦੀ ਕੰਧ ਰਾਹੀਂ ਬਾਹਰ ਜਾਂਦੀ",
                "ਗ੍ਰਾਫ਼: ਟੈਂਕੀ ਭਰਦੇ ਵੇਲੇ ਗੈਸ ਦੀ ਗਰਮੀ, ਸਟੀਲ ਦੀ ਕੰਧ ਨਾਲ ਤੇ ਬਿਨਾਂ",
                ["ਅਸਲੀ ਹਾਈਡ੍ਰੋਜਨ ਦੇ ਗੁਣ", "ਸਟੀਲ ਰਾਹੀਂ ਗਰਮੀ", "ਗੈਸ ਦੀਆਂ 729 ਹਾਲਤਾਂ", "ਗਿਆਰਾਂ ਹਾਲਤਾਂ ਦੀ ਪਰਖ"],
            ),
            "metal-hydride-tank-heat-transfer": (
                "ਧਾਤ ਵਾਲੀ ਟੈਂਕੀ",
                "ਟੈਂਕੀ ਜਿੰਨੀ ਛੇਤੀ ਭਰਦੀ ਆ, ਓਨੀ ਛੇਤੀ ਖਾਲੀ ਕਰਨ ਲਈ ਪਾਣੀ ਕਿੰਨਾ ਗਰਮ ਚਾਹੀਦਾ? ਲਗਭਗ 65 °C, ਜੇ ਤਹਿ 10 mm ਦੀ ਹੋਵੇ। 20 °C ਦੇ ਪਾਣੀ ਨਾਲ 47 ਮਿੰਟ ਲੱਗਦੇ, 7 ਦੀ ਥਾਂ।",
                "Simscape ਦਾ ਨਕਸ਼ਾ: ਪਾਣੀ, ਗਰਮੀ ਤੇ ਧਾਤ ਦੀ ਤਹਿ ਜਿਹੜੀ ਹਾਈਡ੍ਰੋਜਨ ਪੀਂਦੀ ਤੇ ਛੱਡਦੀ",
                "ਗ੍ਰਾਫ਼: 20 ਤੋਂ 80 °C ਦੇ ਪਾਣੀ ਨਾਲ ਟੈਂਕੀ ਖਾਲੀ ਹੋਣ ਦਾ ਸਮਾਂ, ਦੋਵਾਂ ਪ੍ਰੋਗਰਾਮਾਂ ’ਚ ਇੱਕੋ",
                ["ਆਪਣਾ ਬਣਾਇਆ ਪੁਰਜ਼ਾ, 40 ਤਹਿਆਂ", "ਗਰਮੀ ਤੇ ਰਸਾਇਣ ਇਕੱਠੇ", "30 ਹਾਲਤਾਂ ਦੀ ਪਰਖ", "90 % ’ਤੇ ਆਪ ਰੁਕ ਜਾਂਦਾ"],
            ),
            "solar-hydrogen-microgrid-sizing": (
                "ਸੂਰਜੀ ਪਿੰਡ ਦਾ ਬਿਜਲੀ ਵਾਲਾ ਸੈੱਲ",
                "ਕੀ ਇੱਕੋ ਪੱਕਾ ਨੰਬਰ ਲੈ ਕੇ ਹਿਸਾਬ ਠੀਕ ਆਉਂਦਾ? ਪੂਰੇ ਜ਼ੋਰ ’ਤੇ ਹਾਂ। ਰਾਤ ਨੂੰ ਸੈੱਲ ਹੌਲੀ ਚੱਲਦਾ ਤੇ ਵਧੀਆ ਕੰਮ ਕਰਦਾ, ਇਸ ਲਈ 28.7 kW ਦੇ ਸੂਰਜੀ ਪੈਨਲ ਕਾਫ਼ੀ ਨੇ, 31.2 kW ਨਹੀਂ। ਪੱਖੇ ਤੇ ਕਨਵਰਟਰ 10 % ਬਿਜਲੀ ਖਾਣ ਤਾਂ 30.7 kW।",
                "Simscape ਦਾ ਨਕਸ਼ਾ: ਬਿਜਲੀ ਬਣਾਉਣ ਵਾਲਾ ਸੈੱਲ, ਕਨਵਰਟਰ ਤੇ ਪਿੰਡ ਦੀ ਬਿਜਲੀ",
                "ਗ੍ਰਾਫ਼: ਇੱਕ ਕਿਲੋ ਹਾਈਡ੍ਰੋਜਨ ਤੋਂ ਕਿੰਨੀ ਬਿਜਲੀ, ਤੇ ਪੈਨਲਾਂ ਤੇ ਮਸ਼ੀਨਾਂ ਦੇ ਸਭ ਤੋਂ ਚੰਗੇ ਸਾਈਜ਼",
                ["ਬਿਜਲੀ ਬਣਾਉਣ ਵਾਲਾ ਸੈੱਲ", "ਆਪਣਾ ਬਣਾਇਆ ਕਨਵਰਟਰ", "Python ਤੇ GAMS ’ਚ ਵੀ ਵਰਤਿਆ", "ਪੂਰੇ ਇੱਕ ਦਿਨ ਦਾ ਹਿਸਾਬ"],
            ),
            "electrolyzer-waste-heat-district-energy": (
                "ਬਚੀ ਗਰਮੀ ਨਾਲ ਘਰ ਗਰਮ",
                "ਕੀ ਵੱਡੀ ਟੈਂਕੀ ਹਮੇਸ਼ਾ ਚੰਗੀ? ਨਹੀਂ। ਲਗਭਗ 20 m³ ਸਭ ਤੋਂ ਚੰਗੀ ਆ, ਚਾਰ ਘੰਟਿਆਂ ਦਾ ਖ਼ਰਚਾ 962 EUR। 100 m³ ਨਾਲ 973 EUR, ਕਿਉਂਕਿ ਪਾਣੀ ਸਿਰਫ਼ ਕੋਸਾ ਹੁੰਦਾ।",
                "Simscape ਦਾ ਨਕਸ਼ਾ: ਮਸ਼ੀਨ ਦੀ ਬਚੀ ਗਰਮੀ, ਹੀਟ ਪੰਪ, ਪਾਣੀ ਦੀ ਟੈਂਕੀ ਤੇ ਘਰ",
                "ਗ੍ਰਾਫ਼: ਚਾਰ ਘੰਟਿਆਂ ’ਚ ਟੈਂਕੀ ਦੀ ਗਰਮੀ, ਤੇ ਵੱਖ ਵੱਖ ਟੈਂਕੀਆਂ ਦਾ ਖ਼ਰਚਾ",
                ["ਦੋ ਆਪਣੇ ਬਣਾਏ ਪੁਰਜ਼ੇ", "ਗਰਮੀ ਦਾ ਪੂਰਾ ਚੱਕਰ", "ਗਰਮੀ ਮੁਤਾਬਕ ਬਦਲਦਾ ਹੀਟ ਪੰਪ", "ਅੱਠ ਟੈਂਕੀਆਂ ਦੀ ਪਰਖ"],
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
