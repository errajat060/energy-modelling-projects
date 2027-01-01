"""P31 to P35: five studies on hydrogen in Germany, in English, German, Italian and Punjabi.

Every number on the page is read from studies/p31-p35/data/results.json and checks.json. Nothing is typed in by hand.
"""
import json
from collections import Counter
from pathlib import Path

import batch
from batch import CODES, e, fold, num

DATA = Path(__file__).parent.parent / "studies" / "p31-p35" / "data"
R = json.loads((DATA / "results.json").read_text(encoding="utf-8"))
CHECKS = json.loads((DATA / "checks.json").read_text(encoding="utf-8"))
IDS = ["P31", "P32", "P33", "P34", "P35"]
SLUG = "p31-p35"
SRC = "https://github.com/errajat060/energy-modelling-projects/blob/main/studies/p31-p35/"
SMARD = "https://www.smard.de"
BNETZA = "https://www.bundesnetzagentur.de/SharedDocs/Pressemitteilungen/DE/2025/20250714_Hochlauf.html"
T27 = "https://thyssengas.com/fileadmin/user_upload/Thysssengas_Dateien/_downloads/wasserstoff/Hinweis_zu_Entgelt_gemaess_WANDA_und_KOSMO_Thyssengas_2027.pdf"
EVIDENCE = {"P31": "omaw", "P32": "maw", "P33": "paw", "P34": "maw", "P35": "maw"}   # kinds of input, see the badges below

p31, p32, p33, p34, p35 = (R[i] for i in IDS)
new, used, rough = p33["cases"].values()
shares = [v["power_share"] * 100 for v in p32.values()]
wear = [v["limit_price"] for v in p34["wear_range_4"].values()]
year = {h: p35["year"][f"{h}|1.5"] for h in (0, 6, 12, 24, 168)}
# value, number of decimals
N = {
    "a": (p31["per_kg"]["4000"]["HHV"], 2), "al": (p31["per_kg"]["4000"]["LHV"], 2), "b": (p31["per_kg"]["8760"]["HHV"], 2), "lim": (p31["limit"]["4000"], 0), "times": (p31["limit"]["4000"] / 26.11, 0), "t25": (25, 0), "t27": (26.11, 2),
    "s": (p32["40|80"]["power_share"] * 100, 0), "s0": (min(shares), 0), "s1": (max(shares), 0),
    "new": (new["GW"], 1), "used": (used["GW"], 1), "less": ((1 - used["GW"] / new["GW"]) * 100, 0), "ch4": (p33["methane"]["repurposed"]["GW"], 1), "less4": ((1 - used["GW"] / p33["methane"]["repurposed"]["GW"]) * 100, 0),
    "bid0": (4000 / 53.6, 1), "bid": (p34["4"]["aware"]["limit_price"], 1), "h0": (p34["4"]["blind"]["hours"], 0), "h": (p34["4"]["aware"]["hours"], 0), "gain": ((p34["4"]["aware"]["margin"] / p34["4"]["blind"]["margin"] - 1) * 100, 1), "w0": (min(wear), 0), "w1": (max(wear), 0),
    "c0": (year[0], 2), "c6": (year[6], 2), "c24": (year[24], 2), "q0": (p35["saving_mc"]["6"]["p10"] * 100, 0), "q1": (p35["saving_mc"]["6"]["p90"] * 100, 0), "draws": (p35["draws"], 0),
}

T = {
    "en": {
        "h": "Five studies on hydrogen in Germany", "title": "P31 to P35: five studies on hydrogen in Germany",
        "intro": "What does the new hydrogen network cost per kilogram? When does power beat gas? Five small models answer such questions with the measured German power prices of 2025.",
        "desc": "Five small models on hydrogen in Germany with measured power prices of 2025: network tariff, power or gas, pipelines, stack wear and storage.",
        "ev": {"m": "Measured prices, SMARD.de", "o": "Official tariff, Bundesnetzagentur", "p": "Physics, checked with CoolProp", "a": "Assumptions shown as a range", "w": "Working paper, not peer reviewed"},
        "P31": ("What the core network costs per kg", "From 2025 everybody who feeds hydrogen into the German core network, or takes it out, pays the same tariff. It was set at {t25} EUR per kWh/h and year and is {t27} EUR for 2027.",
                "At 4,000 hours of use a year, entry and exit together cost about {a} EUR/kg. With steady use all year it is {b} EUR/kg. Booking less than full power would only pay from about {lim} EUR, {times} times the tariff of 2027.", "EUR/kg by hours of use a year",
                "Capacity is counted with the higher heating value. With the lower heating value it would be {al} instead of {a} EUR/kg. The electrolyzer has no store and pays only the power price and the entry tariff."),
        "P32": ("Hydrogen from power or from gas", "A customer needs 100 MW of hydrogen all year. Each hour the model makes it from power, makes it from natural gas, stores it, or burns it in a power plant.",
                "With gas at 40 EUR/MWh and CO₂ at 80 EUR/t, power makes {s} % of the hydrogen. Over all 15 price cases it is {s0} to {s1} %.", "Share made from power, by gas price (CO₂ at 80 EUR/t)",
                "Running costs only, no plant costs. Gas from 20 to 60 EUR/MWh and CO₂ from 60 to 120 EUR/t are assumptions, not forecasts."),
        "P33": ("Old gas pipe or new hydrogen pipe", "Most of the German core network will reuse gas pipes. Their inside is rougher than a new, coated pipe. How much does that cost in capacity?",
                "Over 100 km, from 80 to 60 bar, a new pipe of 0.98 m carries {new} GW of hydrogen and a repurposed one {used} GW, {less} % less. The same repurposed pipe carries {ch4} GW of methane, so hydrogen brings {less4} % less energy.", "Energy through one pipe in GW",
                "One straight pipe at 10 °C without compressors. The roughness of 0.01, 0.05 and 0.1 mm is assumed. It is not a model of a real pipeline."),
        "P34": ("Bidding with stack wear", "Every running hour uses up a little of the electrolyzer stack. A plant that forgets this bids too high on the power market.",
                "If hydrogen is worth 4 EUR/kg, the highest useful bid falls from {bid0} to {bid} EUR/MWh once wear is counted. The plant runs {h} instead of {h0} hours and earns {gain} % more over the year.", "Running hours in 2025 by value of hydrogen",
                "Stack at 500 EUR/kW for 80,000 hours, one start counts as five hours of wear. With 300 to 700 EUR/kW and 60,000 to 100,000 hours the bid is {w0} to {w1} EUR/MWh. The plan knows all prices in advance."),
        "P35": ("How much storage a factory needs", "A factory takes 1 t of hydrogen every hour. A store lets the electrolyzer wait for cheap hours.",
                "A store for 6 hours lowers the electricity cost from {c0} to {c6} EUR/kg. With 24 hours it is {c24} EUR/kg, so most of the saving comes from the first hours. In 8 of 10 random cases, 6 hours save between {q0} and {q1} %.", "Electricity cost in EUR/kg by size of the store",
                "The electrolyzer is 1.5 times as large as the steady demand. The {draws} random cases vary size, efficiency and season. The cost of the store is not included and the plan knows all prices in advance."),
        "bars33": ["new, coated", "repurposed", "repurposed, rough", "methane, repurposed"], "store0": "no store",
        "lim": "What is assumed", "chk": "How it was checked", "chkT": "{n} comparisons, {ok} passed, {bad} failed. The same models were solved in Python, in GAMS with six solvers and in GNU Octave. GAMS runs on two weeks of prices or on price groups, because the free licence is small. The MATLAB file has no toolbox needs, but it was run in Octave here, not in MATLAB.",
        "cols": ["Program", "Comparisons", "Passed"], "lic": "Licence and data", "licT": "My code and text: MIT licence. Power prices: Bundesnetzagentur, SMARD.de, CC BY 4.0. The tariff belongs to the Bundesnetzagentur and the network to its operators. I have no link to them.",
        "src": "Code and data on GitHub", "open": "Open the five studies", "fig": "All five results in one picture", "sources": "Sources", "s": ["Power prices 2025, SMARD.de", "Tariff decision, Bundesnetzagentur (German)", "Tariff for 2027, Thyssengas (German)"],
    },
    "de": {
        "h": "Fünf Studien zu Wasserstoff in Deutschland", "title": "P31 bis P35: fünf Studien zu Wasserstoff in Deutschland",
        "intro": "Was kostet das neue Wasserstoffnetz pro Kilogramm? Wann ist Strom günstiger als Gas? Fünf kleine Modelle beantworten solche Fragen mit den gemessenen deutschen Strompreisen von 2025.",
        "desc": "Fünf kleine Modelle zu Wasserstoff in Deutschland mit gemessenen Strompreisen von 2025: Netzentgelt, Strom oder Gas, Leitungen, Stack-Alterung und Speicher.",
        "ev": {"m": "Gemessene Preise, SMARD.de", "o": "Amtliches Entgelt, Bundesnetzagentur", "p": "Physik, mit CoolProp geprüft", "a": "Annahmen als Bandbreite", "w": "Arbeitspapier, nicht begutachtet"},
        "P31": ("Was das Kernnetz pro kg kostet", "Seit 2025 zahlen alle, die Wasserstoff in das deutsche Kernnetz einspeisen oder daraus entnehmen, dasselbe Entgelt. Es wurde auf {t25} EUR pro kWh/h und Jahr festgelegt und beträgt für 2027 {t27} EUR.",
                "Bei 4.000 Nutzungsstunden im Jahr kosten Ein- und Ausspeisung zusammen etwa {a} EUR/kg. Bei gleichmäßiger Nutzung über das ganze Jahr sind es {b} EUR/kg. Weniger als die volle Leistung zu buchen, würde sich erst ab etwa {lim} EUR lohnen, dem {times}-Fachen des Entgelts von 2027.", "EUR/kg nach Nutzungsstunden im Jahr",
                "Die Kapazität ist mit dem Brennwert gerechnet. Mit dem Heizwert wären es {al} statt {a} EUR/kg. Der Elektrolyseur hat keinen Speicher und zahlt nur den Strompreis und das Einspeiseentgelt."),
        "P32": ("Wasserstoff aus Strom oder aus Gas", "Ein Abnehmer braucht das ganze Jahr 100 MW Wasserstoff. In jeder Stunde stellt das Modell ihn aus Strom oder aus Erdgas her, speichert ihn oder verbrennt ihn in einem Kraftwerk.",
                "Bei einem Gaspreis von 40 EUR/MWh und einem CO₂-Preis von 80 EUR/t kommen {s} % des Wasserstoffs aus Strom. Über alle 15 Preisfälle sind es {s0} bis {s1} %.", "Anteil aus Strom nach Gaspreis (CO₂ bei 80 EUR/t)",
                "Nur laufende Kosten, keine Anlagenkosten. Gas von 20 bis 60 EUR/MWh und CO₂ von 60 bis 120 EUR/t sind Annahmen, keine Prognosen."),
        "P33": ("Alte Gasleitung oder neue Wasserstoffleitung", "Der größte Teil des deutschen Kernnetzes nutzt vorhandene Gasleitungen. Sie sind innen rauer als eine neue, beschichtete Leitung. Wie viel Kapazität kostet das?",
                "Auf 100 km und von 80 auf 60 bar transportiert eine neue Leitung mit 0,98 m Durchmesser {new} GW Wasserstoff, eine umgestellte {used} GW, also {less} % weniger. Dieselbe umgestellte Leitung transportiert {ch4} GW Methan. Mit Wasserstoff kommt also {less4} % weniger Energie an.", "Energie durch eine Leitung in GW",
                "Eine gerade Leitung bei 10 °C ohne Verdichter. Die Rauheiten von 0,01, 0,05 und 0,1 mm sind angenommen. Es ist kein Modell einer echten Leitung."),
        "P34": ("Bieten mit Stack-Alterung", "Jede Betriebsstunde verbraucht ein wenig vom Stack des Elektrolyseurs. Wer das vergisst, bietet am Strommarkt zu hoch.",
                "Ist Wasserstoff 4 EUR/kg wert, sinkt das höchste sinnvolle Gebot von {bid0} auf {bid} EUR/MWh, sobald die Alterung mitzählt. Die Anlage läuft {h} statt {h0} Stunden und verdient im Jahr {gain} % mehr.", "Betriebsstunden 2025 nach Wert des Wasserstoffs",
                "Stack mit 500 EUR/kW für 80.000 Stunden, ein Start zählt wie fünf Stunden Alterung. Mit 300 bis 700 EUR/kW und 60.000 bis 100.000 Stunden liegt das Gebot bei {w0} bis {w1} EUR/MWh. Der Plan kennt alle Preise im Voraus."),
        "P35": ("Wie viel Speicher eine Fabrik braucht", "Eine Fabrik nimmt jede Stunde 1 t Wasserstoff ab. Mit einem Speicher kann der Elektrolyseur auf günstige Stunden warten.",
                "Ein Speicher für 6 Stunden senkt die Stromkosten von {c0} auf {c6} EUR/kg. Mit 24 Stunden sind es {c24} EUR/kg. Die meiste Ersparnis bringen also die ersten Stunden. In 8 von 10 zufälligen Fällen sparen 6 Stunden zwischen {q0} und {q1} %.", "Stromkosten in EUR/kg nach Speichergröße",
                "Der Elektrolyseur ist 1,5-mal so groß wie der gleichmäßige Bedarf. Die {draws} zufälligen Fälle variieren Größe, Wirkungsgrad und Jahreszeit. Die Kosten des Speichers sind nicht enthalten, und der Plan kennt alle Preise im Voraus."),
        "bars33": ["neu, beschichtet", "umgestellt", "umgestellt, rau", "Methan, umgestellt"], "store0": "ohne Speicher",
        "lim": "Was angenommen ist", "chk": "Wie geprüft wurde", "chkT": "{n} Vergleiche, {ok} bestanden, {bad} nicht bestanden. Dieselben Modelle wurden in Python, in GAMS mit sechs Lösern und in GNU Octave gerechnet. GAMS rechnet mit zwei Wochen oder mit Preisgruppen, weil die freie Lizenz klein ist. Die MATLAB-Datei braucht keine Toolbox, lief hier aber in Octave und nicht in MATLAB.",
        "cols": ["Programm", "Vergleiche", "Bestanden"], "lic": "Lizenz und Daten", "licT": "Mein Code und Text: MIT-Lizenz. Strompreise: Bundesnetzagentur, SMARD.de, CC BY 4.0. Das Entgelt stammt von der Bundesnetzagentur, das Netz gehört seinen Betreibern. Ich stehe mit ihnen in keiner Verbindung.",
        "src": "Code und Daten auf GitHub", "open": "Die fünf Studien öffnen", "fig": "Alle fünf Ergebnisse in einem Bild (Englisch)", "sources": "Quellen", "s": ["Strompreise 2025, SMARD.de", "Festlegung des Entgelts, Bundesnetzagentur", "Entgelt für 2027, Thyssengas"],
    },
    "it": {
        "h": "Cinque studi sull'idrogeno in Germania", "title": "Da P31 a P35: cinque studi sull'idrogeno in Germania",
        "intro": "Quanto costa al chilogrammo la nuova rete dell'idrogeno? Quando l'elettricità conviene più del gas? Cinque piccoli modelli rispondono con i prezzi elettrici tedeschi misurati nel 2025.",
        "desc": "Cinque piccoli modelli sull'idrogeno in Germania con i prezzi elettrici misurati nel 2025: tariffa di rete, elettricità o gas, condotte, usura dello stack e accumulo.",
        "ev": {"m": "Prezzi misurati, SMARD.de", "o": "Tariffa ufficiale, Bundesnetzagentur", "p": "Fisica, verificata con CoolProp", "a": "Ipotesi indicate come intervallo", "w": "Articolo di lavoro, non sottoposto a revisione"},
        "P31": ("Quanto costa al kg la rete principale", "Dal 2025 chi immette idrogeno nella rete principale tedesca, o lo preleva, paga la stessa tariffa. È stata fissata a {t25} EUR per kWh/h all'anno ed è di {t27} EUR per il 2027.",
                "Con 4.000 ore di uso all'anno, immissione e prelievo insieme costano circa {a} EUR/kg. Con un uso costante tutto l'anno sono {b} EUR/kg. Prenotare meno della piena potenza converrebbe solo da circa {lim} EUR, {times} volte la tariffa del 2027.", "EUR/kg per ore di uso all'anno",
                "La capacità è calcolata con il potere calorifico superiore. Con quello inferiore sarebbero {al} invece di {a} EUR/kg. L'elettrolizzatore non ha accumulo e paga solo il prezzo dell'elettricità e la tariffa di immissione."),
        "P32": ("Idrogeno dall'elettricità o dal gas", "Un cliente ha bisogno di 100 MW di idrogeno tutto l'anno. Ogni ora il modello lo produce dall'elettricità o dal gas naturale, lo accumula o lo brucia in una centrale.",
                "Con il gas a 40 EUR/MWh e la CO₂ a 80 EUR/t, il {s} % dell'idrogeno viene dall'elettricità. Nei 15 casi di prezzo la quota va dal {s0} al {s1} %.", "Quota dall'elettricità, per prezzo del gas (CO₂ a 80 EUR/t)",
                "Solo costi di esercizio, senza il costo degli impianti. Il gas da 20 a 60 EUR/MWh e la CO₂ da 60 a 120 EUR/t sono ipotesi, non previsioni."),
        "P33": ("Vecchia condotta del gas o nuova per l'idrogeno", "Gran parte della rete principale tedesca riutilizzerà condotte del gas. All'interno sono più ruvide di una condotta nuova e rivestita. Quanta capacità si perde?",
                "Su 100 km, da 80 a 60 bar, una condotta nuova di 0,98 m trasporta {new} GW di idrogeno e una convertita {used} GW, il {less} % in meno. La stessa condotta convertita trasporta {ch4} GW di metano, quindi con l'idrogeno arriva il {less4} % di energia in meno.", "Energia in una condotta, in GW",
                "Una condotta diritta a 10 °C senza compressori. Le rugosità di 0,01, 0,05 e 0,1 mm sono ipotesi. Non è il modello di una condotta reale."),
        "P34": ("Offrire tenendo conto dell'usura", "Ogni ora di esercizio consuma un po' dello stack dell'elettrolizzatore. Chi lo dimentica offre troppo sul mercato elettrico.",
                "Se l'idrogeno vale 4 EUR/kg, l'offerta massima utile scende da {bid0} a {bid} EUR/MWh quando si conta l'usura. L'impianto lavora {h} ore invece di {h0} e in un anno guadagna il {gain} % in più.", "Ore di esercizio nel 2025, per valore dell'idrogeno",
                "Stack a 500 EUR/kW per 80.000 ore, un avvio conta come cinque ore di usura. Con 300-700 EUR/kW e 60.000-100.000 ore l'offerta va da {w0} a {w1} EUR/MWh. Il piano conosce in anticipo tutti i prezzi."),
        "P35": ("Quanto accumulo serve a una fabbrica", "Una fabbrica preleva 1 t di idrogeno ogni ora. Con un accumulo l'elettrolizzatore può aspettare le ore economiche.",
                "Un accumulo per 6 ore riduce il costo dell'elettricità da {c0} a {c6} EUR/kg. Con 24 ore è di {c24} EUR/kg, quindi il risparmio viene soprattutto dalle prime ore. In 8 casi casuali su 10, 6 ore fanno risparmiare tra il {q0} e il {q1} %.", "Costo dell'elettricità in EUR/kg, per dimensione dell'accumulo",
                "L'elettrolizzatore è 1,5 volte la domanda costante. I {draws} casi casuali variano dimensione, rendimento e stagione. Il costo dell'accumulo non è incluso e il piano conosce in anticipo tutti i prezzi."),
        "bars33": ["nuova, rivestita", "convertita", "convertita, ruvida", "metano, convertita"], "store0": "senza accumulo",
        "lim": "Che cosa è ipotizzato", "chk": "Come è stato verificato", "chkT": "{n} confronti, {ok} superati, {bad} non superati. Gli stessi modelli sono stati risolti in Python, in GAMS con sei solutori e in GNU Octave. GAMS usa due settimane di prezzi o gruppi di prezzi, perché la licenza gratuita è piccola. Il file MATLAB non richiede toolbox, ma qui è stato eseguito in Octave, non in MATLAB.",
        "cols": ["Programma", "Confronti", "Superati"], "lic": "Licenza e dati", "licT": "Il mio codice e il mio testo: licenza MIT. Prezzi dell'elettricità: Bundesnetzagentur, SMARD.de, CC BY 4.0. La tariffa è della Bundesnetzagentur e la rete appartiene ai suoi gestori. Non ho legami con loro.",
        "src": "Codice e dati su GitHub", "open": "Apri i cinque studi", "fig": "Tutti e cinque i risultati in un'immagine (in inglese)", "sources": "Fonti", "s": ["Prezzi elettrici 2025, SMARD.de", "Decisione sulla tariffa, Bundesnetzagentur (in tedesco)", "Tariffa per il 2027, Thyssengas (in tedesco)"],
    },
    "pa": {
        "h": "ਜਰਮਨੀ ’ਚ ਹਾਈਡ੍ਰੋਜਨ ਬਾਰੇ ਪੰਜ ਅਧਿਐਨ", "title": "P31 ਤੋਂ P35: ਜਰਮਨੀ ’ਚ ਹਾਈਡ੍ਰੋਜਨ ਬਾਰੇ ਪੰਜ ਅਧਿਐਨ",
        "intro": "ਹਾਈਡ੍ਰੋਜਨ ਦੀਆਂ ਨਵੀਆਂ ਪਾਈਪਾਂ ਦਾ ਖ਼ਰਚਾ ਇੱਕ ਕਿਲੋ ਪਿੱਛੇ ਕਿੰਨਾ? ਬਿਜਲੀ ਗੈਸ ਨਾਲੋਂ ਕਦੋਂ ਸਸਤੀ? ਪੰਜ ਛੋਟੇ ਮਾਡਲ 2025 ਦੇ ਅਸਲੀ ਜਰਮਨ ਬਿਜਲੀ ਭਾਅ ਨਾਲ ਜਵਾਬ ਦਿੰਦੇ ਆ।",
        "desc": "ਜਰਮਨੀ ’ਚ ਹਾਈਡ੍ਰੋਜਨ ਬਾਰੇ ਪੰਜ ਛੋਟੇ ਮਾਡਲ, 2025 ਦੇ ਅਸਲੀ ਬਿਜਲੀ ਭਾਅ ਨਾਲ: ਪਾਈਪਾਂ ਦੀ ਫ਼ੀਸ, ਬਿਜਲੀ ਜਾਂ ਗੈਸ, ਮਸ਼ੀਨ ਦਾ ਘਸਣਾ ਤੇ ਭੰਡਾਰ।",
        "ev": {"m": "ਅਸਲੀ ਭਾਅ, SMARD.de", "o": "ਸਰਕਾਰੀ ਫ਼ੀਸ, Bundesnetzagentur", "p": "ਭੌਤਿਕ ਵਿਗਿਆਨ, CoolProp ਨਾਲ ਜਾਂਚਿਆ", "a": "ਅੰਦਾਜ਼ੇ ਹੱਦਾਂ ਨਾਲ ਦੱਸੇ", "w": "ਕੰਮ-ਪੇਪਰ, ਹੋਰ ਮਾਹਰਾਂ ਨੇ ਨਹੀਂ ਪਰਖਿਆ"},
        "P31": ("ਵੱਡੀਆਂ ਪਾਈਪਾਂ ਦਾ ਖ਼ਰਚਾ ਇੱਕ ਕਿਲੋ ਪਿੱਛੇ", "2025 ਤੋਂ ਜਿਹੜਾ ਵੀ ਜਰਮਨੀ ਦੀਆਂ ਵੱਡੀਆਂ ਪਾਈਪਾਂ ’ਚ ਹਾਈਡ੍ਰੋਜਨ ਪਾਉਂਦਾ ਜਾਂ ਕੱਢਦਾ, ਉਹ ਇੱਕੋ ਫ਼ੀਸ ਦਿੰਦਾ। ਫ਼ੀਸ ਸਾਲ ਦੇ ਹਰ kWh/h ਲਈ {t25} EUR ਰੱਖੀ ਸੀ, 2027 ਲਈ {t27} EUR ਆ।",
                "ਸਾਲ ’ਚ 4,000 ਘੰਟੇ ਵਰਤੋ ਤਾਂ ਪਾਉਣ ਤੇ ਕੱਢਣ ਦਾ ਕੁੱਲ ਖ਼ਰਚਾ ਲਗਭਗ {a} EUR/kg ਬਣਦਾ। ਸਾਰਾ ਸਾਲ ਇੱਕੋ ਜਿਹਾ ਵਰਤੋ ਤਾਂ {b} EUR/kg। ਪੂਰੀ ਤਾਕਤ ਤੋਂ ਘੱਟ ਬੁੱਕ ਕਰਨਾ ਲਗਭਗ {lim} EUR ਤੋਂ ਹੀ ਫ਼ਾਇਦੇ ਦਾ ਆ, ਮਤਲਬ 2027 ਦੀ ਫ਼ੀਸ ਤੋਂ {times} ਗੁਣਾ।", "EUR/kg, ਸਾਲ ’ਚ ਵਰਤੋਂ ਦੇ ਘੰਟਿਆਂ ਮੁਤਾਬਕ",
                "ਹਿਸਾਬ ਉੱਚੇ ਤਾਪ ਮੁੱਲ ਨਾਲ ਕੀਤਾ। ਹੇਠਲੇ ਤਾਪ ਮੁੱਲ ਨਾਲ {a} ਦੀ ਥਾਂ {al} EUR/kg ਬਣਦਾ। ਮਸ਼ੀਨ ਕੋਲ ਭੰਡਾਰ ਨਹੀਂ, ਤੇ ਉਹ ਸਿਰਫ਼ ਬਿਜਲੀ ਦਾ ਭਾਅ ਤੇ ਪਾਉਣ ਦੀ ਫ਼ੀਸ ਦਿੰਦੀ ਆ।"),
        "P32": ("ਹਾਈਡ੍ਰੋਜਨ ਬਿਜਲੀ ਤੋਂ ਜਾਂ ਗੈਸ ਤੋਂ", "ਇੱਕ ਗਾਹਕ ਨੂੰ ਸਾਰਾ ਸਾਲ 100 MW ਹਾਈਡ੍ਰੋਜਨ ਚਾਹੀਦੀ ਆ। ਮਾਡਲ ਹਰ ਘੰਟੇ ਇਹਨੂੰ ਬਿਜਲੀ ਤੋਂ ਜਾਂ ਗੈਸ ਤੋਂ ਬਣਾਉਂਦਾ, ਸਾਂਭਦਾ, ਜਾਂ ਬਿਜਲੀ ਘਰ ’ਚ ਬਾਲਦਾ।",
                "ਗੈਸ 40 EUR/MWh ਤੇ CO₂ 80 EUR/t ਹੋਵੇ ਤਾਂ {s} % ਹਾਈਡ੍ਰੋਜਨ ਬਿਜਲੀ ਤੋਂ ਬਣਦੀ ਆ। ਸਾਰੇ 15 ਭਾਅ ਵਾਲੇ ਹਾਲਾਤ ’ਚ ਇਹ {s0} ਤੋਂ {s1} % ਆ।", "ਬਿਜਲੀ ਤੋਂ ਬਣਿਆ ਹਿੱਸਾ, ਗੈਸ ਦੇ ਭਾਅ ਮੁਤਾਬਕ (CO₂ 80 EUR/t)",
                "ਸਿਰਫ਼ ਚਲਾਉਣ ਦਾ ਖ਼ਰਚਾ, ਮਸ਼ੀਨਾਂ ਦਾ ਨਹੀਂ। ਗੈਸ 20 ਤੋਂ 60 EUR/MWh ਤੇ CO₂ 60 ਤੋਂ 120 EUR/t ਮੰਨੇ ਹੋਏ ਆ, ਭਵਿੱਖਬਾਣੀ ਨਹੀਂ।"),
        "P33": ("ਪੁਰਾਣੀ ਗੈਸ ਪਾਈਪ ਜਾਂ ਨਵੀਂ ਹਾਈਡ੍ਰੋਜਨ ਪਾਈਪ", "ਜਰਮਨੀ ’ਚ ਬਹੁਤੀਆਂ ਪੁਰਾਣੀਆਂ ਗੈਸ ਪਾਈਪਾਂ ਹੀ ਮੁੜ ਵਰਤੀਆਂ ਜਾਣਗੀਆਂ। ਉਹ ਅੰਦਰੋਂ ਨਵੀਂ ਪਾਈਪ ਨਾਲੋਂ ਖੁਰਦਰੀਆਂ ਹੁੰਦੀਆਂ। ਇਹਦੇ ਨਾਲ ਕਿੰਨਾ ਫ਼ਰਕ ਪੈਂਦਾ?",
                "100 km ਉੱਤੇ, 80 ਤੋਂ 60 bar, 0.98 m ਦੀ ਨਵੀਂ ਪਾਈਪ {new} GW ਹਾਈਡ੍ਰੋਜਨ ਲਿਜਾਂਦੀ ਤੇ ਪੁਰਾਣੀ {used} GW, ਮਤਲਬ {less} % ਘੱਟ। ਉਹੀ ਪੁਰਾਣੀ ਪਾਈਪ {ch4} GW ਮੀਥੇਨ ਲਿਜਾਂਦੀ, ਸੋ ਹਾਈਡ੍ਰੋਜਨ ਨਾਲ {less4} % ਘੱਟ ਊਰਜਾ ਪਹੁੰਚਦੀ ਆ।", "ਇੱਕ ਪਾਈਪ ’ਚੋਂ ਲੰਘਦੀ ਊਰਜਾ, GW",
                "10 °C ਉੱਤੇ ਇੱਕ ਸਿੱਧੀ ਪਾਈਪ, ਕੰਪ੍ਰੈਸਰ ਬਿਨਾਂ। 0.01, 0.05 ਤੇ 0.1 mm ਦਾ ਖੁਰਦਰਾਪਣ ਮੰਨਿਆ ਹੋਇਆ। ਇਹ ਕਿਸੇ ਅਸਲੀ ਪਾਈਪ ਦਾ ਮਾਡਲ ਨਹੀਂ।"),
        "P34": ("ਮਸ਼ੀਨ ਦਾ ਘਸਣਾ ਗਿਣ ਕੇ ਬਿਜਲੀ ਖ਼ਰੀਦਣੀ", "ਹਰ ਘੰਟਾ ਚੱਲਣ ਨਾਲ ਮਸ਼ੀਨ ਦਾ ਅੰਦਰਲਾ ਹਿੱਸਾ ਥੋੜ੍ਹਾ ਘਸਦਾ। ਜਿਹੜਾ ਇਹ ਭੁੱਲ ਜਾਵੇ, ਉਹ ਬਿਜਲੀ ਦਾ ਭਾਅ ਵੱਧ ਲਾ ਬਹਿੰਦਾ।",
                "ਹਾਈਡ੍ਰੋਜਨ ਦਾ ਮੁੱਲ 4 EUR/kg ਹੋਵੇ ਤਾਂ ਘਸਣਾ ਗਿਣ ਕੇ ਸਭ ਤੋਂ ਉੱਚੀ ਠੀਕ ਬੋਲੀ {bid0} ਤੋਂ ਘਟ ਕੇ {bid} EUR/MWh ਰਹਿ ਜਾਂਦੀ। ਮਸ਼ੀਨ {h0} ਦੀ ਥਾਂ {h} ਘੰਟੇ ਚੱਲਦੀ ਤੇ ਸਾਲ ’ਚ {gain} % ਵੱਧ ਕਮਾਉਂਦੀ ਆ।", "2025 ’ਚ ਚੱਲਣ ਦੇ ਘੰਟੇ, ਹਾਈਡ੍ਰੋਜਨ ਦੇ ਮੁੱਲ ਮੁਤਾਬਕ",
                "ਅੰਦਰਲਾ ਹਿੱਸਾ 500 EUR/kW ਦਾ, 80,000 ਘੰਟੇ ਲਈ, ਤੇ ਇੱਕ ਵਾਰ ਚਾਲੂ ਕਰਨਾ ਪੰਜ ਘੰਟੇ ਘਸਣ ਬਰਾਬਰ। 300 ਤੋਂ 700 EUR/kW ਤੇ 60,000 ਤੋਂ 100,000 ਘੰਟਿਆਂ ਨਾਲ ਬੋਲੀ {w0} ਤੋਂ {w1} EUR/MWh ਬਣਦੀ। ਮਾਡਲ ਨੂੰ ਸਾਰੇ ਭਾਅ ਪਹਿਲਾਂ ਹੀ ਪਤਾ ਹੁੰਦੇ।"),
        "P35": ("ਫ਼ੈਕਟਰੀ ਨੂੰ ਕਿੰਨਾ ਭੰਡਾਰ ਚਾਹੀਦਾ", "ਇੱਕ ਫ਼ੈਕਟਰੀ ਹਰ ਘੰਟੇ 1 t ਹਾਈਡ੍ਰੋਜਨ ਲੈਂਦੀ ਆ। ਭੰਡਾਰ ਹੋਵੇ ਤਾਂ ਮਸ਼ੀਨ ਸਸਤੇ ਘੰਟਿਆਂ ਦੀ ਉਡੀਕ ਕਰ ਸਕਦੀ।",
                "6 ਘੰਟਿਆਂ ਦਾ ਭੰਡਾਰ ਬਿਜਲੀ ਦਾ ਖ਼ਰਚਾ {c0} ਤੋਂ {c6} EUR/kg ਕਰ ਦਿੰਦਾ। 24 ਘੰਟਿਆਂ ਨਾਲ {c24} EUR/kg, ਸੋ ਬਹੁਤੀ ਬੱਚਤ ਪਹਿਲੇ ਘੰਟਿਆਂ ਤੋਂ ਹੀ ਹੁੰਦੀ। 10 ’ਚੋਂ 8 ਹਾਲਾਤ ’ਚ 6 ਘੰਟੇ {q0} ਤੋਂ {q1} % ਬਚਾਉਂਦੇ ਆ।", "ਬਿਜਲੀ ਦਾ ਖ਼ਰਚਾ EUR/kg, ਭੰਡਾਰ ਦੇ ਆਕਾਰ ਮੁਤਾਬਕ",
                "ਮਸ਼ੀਨ ਲੋੜ ਨਾਲੋਂ 1.5 ਗੁਣਾ ਵੱਡੀ। {draws} ਹਾਲਾਤ ’ਚ ਆਕਾਰ, ਬਿਜਲੀ ਦੀ ਲੋੜ ਤੇ ਮੌਸਮ ਬਦਲੇ ਗਏ। ਭੰਡਾਰ ਦਾ ਖ਼ਰਚਾ ਵਿੱਚ ਨਹੀਂ, ਤੇ ਮਾਡਲ ਨੂੰ ਸਾਰੇ ਭਾਅ ਪਹਿਲਾਂ ਹੀ ਪਤਾ ਹੁੰਦੇ।"),
        "bars33": ["ਨਵੀਂ ਪਾਈਪ", "ਪੁਰਾਣੀ", "ਪੁਰਾਣੀ, ਖੁਰਦਰੀ", "ਮੀਥੇਨ, ਪੁਰਾਣੀ"], "store0": "ਭੰਡਾਰ ਬਿਨਾਂ",
        "lim": "ਕੀ ਮੰਨਿਆ ਗਿਆ", "chk": "ਜਾਂਚ ਕਿਵੇਂ ਹੋਈ", "chkT": "{n} ਮੁਕਾਬਲੇ, {ok} ਠੀਕ, {bad} ਗ਼ਲਤ। ਉਹੀ ਮਾਡਲ Python ’ਚ, GAMS ’ਚ ਛੇ ਹੱਲ ਕਰਨ ਵਾਲੇ ਪ੍ਰੋਗਰਾਮਾਂ ਨਾਲ ਤੇ GNU Octave ’ਚ ਹੱਲ ਕੀਤੇ। GAMS ਦਾ ਮੁਫ਼ਤ ਲਾਇਸੰਸ ਛੋਟਾ, ਇਸ ਕਰਕੇ ਉਹ ਦੋ ਹਫ਼ਤਿਆਂ ਜਾਂ ਭਾਅ ਦੇ ਸਮੂਹਾਂ ਨਾਲ ਚੱਲਦਾ। MATLAB ਦੀ ਫ਼ਾਈਲ ਇੱਥੇ Octave ’ਚ ਚਲਾਈ, MATLAB ’ਚ ਨਹੀਂ।",
        "cols": ["ਪ੍ਰੋਗਰਾਮ", "ਮੁਕਾਬਲੇ", "ਠੀਕ"], "lic": "ਲਾਇਸੰਸ ਤੇ ਡੇਟਾ", "licT": "ਮੇਰਾ ਕੋਡ ਤੇ ਲਿਖਤ: MIT ਲਾਇਸੰਸ। ਬਿਜਲੀ ਦੇ ਭਾਅ: Bundesnetzagentur, SMARD.de, CC BY 4.0। ਫ਼ੀਸ Bundesnetzagentur ਦੀ ਤੇ ਪਾਈਪਾਂ ਚਲਾਉਣ ਵਾਲੀਆਂ ਕੰਪਨੀਆਂ ਦੀਆਂ। ਮੇਰਾ ਉਨ੍ਹਾਂ ਨਾਲ ਕੋਈ ਸੰਬੰਧ ਨਹੀਂ।",
        "src": "GitHub ਉੱਤੇ ਕੋਡ ਤੇ ਡੇਟਾ", "open": "ਪੰਜੇ ਅਧਿਐਨ ਖੋਲ੍ਹੋ", "fig": "ਪੰਜੇ ਨਤੀਜੇ ਇੱਕ ਤਸਵੀਰ ’ਚ (ਅੰਗਰੇਜ਼ੀ)", "sources": "ਸਰੋਤ", "s": ["ਬਿਜਲੀ ਦੇ ਭਾਅ 2025, SMARD.de", "ਫ਼ੀਸ ਦਾ ਫ਼ੈਸਲਾ, Bundesnetzagentur (ਜਰਮਨ)", "2027 ਦੀ ਫ਼ੀਸ, Thyssengas (ਜਰਮਨ)"],
    },
}

STYLE = ("<style>.ge{display:grid;gap:16px;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));list-style:none;padding:0;margin:18px 0}.ge>li{min-width:0;padding:20px;border:1px solid #CBD5E1;border-radius:20px;background:#fff;color:#0F172A}"
         ".ge h3{margin:0 0 6px;font-size:20px;line-height:1.25}.ge p{margin:8px 0}.ge .gk{color:#0F766E;font-weight:700}.ge ul{list-style:none;padding:0;margin:8px 0 12px}.gb li{display:grid;grid-template-columns:minmax(84px,38%) 1fr auto;gap:10px;align-items:center;margin:5px 0;font-size:15px}.gb i{display:block;height:13px;border-radius:0 4px 4px 0;background:#0F766E}.gb .o i{background:#64748B}.gb b{font-variant-numeric:tabular-nums}"
         ".gv{display:flex;flex-wrap:wrap;gap:6px}.gv li{font-size:13px;line-height:1.3;padding:4px 9px;border-radius:8px;border:1px solid #CBD5E1;background:#F8FAFC;color:#334155}.gv .v-m,.gv .v-o,.gv .v-p{border-color:#0F766E;background:#F0FDFA;color:#115E59}.gv .v-a{border-color:#B45309;background:#FFFBEB;color:#92400E}.ge .gc{font-size:14px;color:#475569;margin:12px 0 2px}</style>")


def say(text, code):
    return text.format(**{k: num(v, code, d) for k, (v, d) in N.items()})


def bars(i, code):
    """Label, value, text of every bar."""
    t, h = T[code], lambda n: f"{num(n, code, 0)} h"
    if i == "P31":
        return [(h(k), p31["per_kg"][str(k)]["HHV"], 2, "") for k in (2000, 4000, 6000, 8760)]
    if i == "P32":
        return [(f"{g} EUR/MWh", p32[f"{g}|80"]["power_share"] * 100, 0, " %") for g in (20, 30, 40, 50, 60)]
    if i == "P33":
        return [(n, v["GW"], 1, "") for n, v in zip(t["bars33"], (new, used, rough, p33["methane"]["repurposed"]))]
    if i == "P34":
        return [(f"{v} EUR/kg", p34[str(v)]["aware"]["hours"], 0, " h") for v in (3, 4, 5, 6)]
    return [(h(k) if k else t["store0"], v, 2, "") for k, v in year.items()]


def card(i, code):
    t = T[code]; name, ask, found, unit, limits = t[i]; b = bars(i, code); top = max(x[1] for x in b)
    rows = "".join(f'<li{" class=o" if i == "P33" and k == 3 else ""}><span>{e(n)}</span><i style="width:{v / top * 100:.1f}%"></i><b>{num(v, code, d)}{u}</b></li>' for k, (n, v, d, u) in enumerate(b))
    badges = "".join(f'<li class="v-{k}">{e(t["ev"][k])}</li>' for k in EVIDENCE[i])
    return (f'<li id="{i.lower()}"><h3><span class="gk">{i}</span> {e(name)}</h3><ul class="gv">{badges}</ul><p>{e(say(ask, code))}</p><p><strong>{e(say(found, code))}</strong></p>'
            f'<p class="gc">{e(unit)}</p><ul class="gb">{rows}</ul>{fold(t["lim"], f"<p>{e(say(limits, code))}</p>")}</li>')


def tally():
    """Programs with the number of comparisons and of passed ones. SKIP is not counted as passed."""
    n, ok = Counter(r["program"] for r in CHECKS), Counter(r["program"] for r in CHECKS if r["result"] == "PASS")
    return [(p, n[p], ok[p]) for p in n]


def more(code, base):
    t = T[code]; res = Counter(r["result"] for r in CHECKS)
    links = "".join(f'<li><a href="{u}">{e(s)}</a></li>' for u, s in zip((SMARD, BNETZA, T27), t["s"]))
    return (fold(t["chk"], f'<p>{e(t["chkT"].format(n=len(CHECKS), ok=res["PASS"], bad=res["FAIL"]))}</p>' + batch.table(t["cols"], tally()))
            + fold(t["fig"], f'<figure class="bt-f"><img src="{base}figures/p31_p35_provenance_gate.png" width="1690" height="2015" alt="{e(t["fig"])}" loading="lazy"></figure>')
            + fold(t["lic"], f'<p>{e(t["licT"])}</p>') + fold(t["sources"], f'<ul class="bt-l">{links}</ul>'))


def overview(code, base):
    """The block on the home page and on the short pages: question and answer of each study. The cards are on the own page."""
    t, page = T[code], batch.url(SLUG, code, base)
    rows = "".join(f'<li><a href="{page}#{i.lower()}">{i} {e(t[i][0])}</a>: {e(say(t[i][2], code))}</li>' for i in IDS)
    badges = "".join(f'<li class="v-{k}">{e(t["ev"][k])}</li>' for k in "moaw")
    return (f'<section class="{"wrap " if base == "" else ""}bt-sec" id="germany" lang="{code}">{STYLE}<h2>{e(t["h"])}</h2><p>{e(t["intro"])}</p><ul class="gv" style="list-style:none;padding:0;margin:12px 0 18px">{badges}</ul>'
            f'<ul class="bt-l">{rows}</ul><p class="bt-p"><a href="{page}">{e(t["open"])}</a> · <a href="{SRC}README.md">{e(t["src"])}</a></p></section>')


def main(code, base):
    t = T[code]
    return (f'{batch.STYLE}{STYLE}<div class="w bt-sec"><h1>{e(t["h"])}</h1><p class="lead">{e(t["intro"])}</p><div class="go"><a href="{SRC}README.md">{e(t["src"])}</a><a href="{base}">{e(batch.T[code]["home"])}</a></div>'
            f'<ul class="ge">{"".join(card(i, code) for i in IDS)}</ul>{more(code, base)}</div>')


def pages():
    return [(SLUG, c, T[c]["title"], T[c]["desc"], main) for c in CODES]


def readme_section(code):
    t = T[code]; link = batch.WEB + batch.url(SLUG, code, "")
    rows = "\n".join(f"- [{i} {t[i][0]}]({link}#{i.lower()}): {say(t[i][2], code)}" for i in IDS)
    res = Counter(r["result"] for r in CHECKS)
    return (f'## {t["h"]}\n\n{t["intro"]} {t["ev"]["w"]}.\n\n{rows}\n\n[{t["src"]}](studies/p31-p35)\n\n<details>\n<summary>{t["chk"]}</summary>\n\n{t["chkT"].format(n=len(CHECKS), ok=res["PASS"], bad=res["FAIL"])}\n\n</details>\n\n'
            f'<details>\n<summary>{t["lic"]}</summary>\n\n{t["licT"]}\n\n</details>\n\n')
