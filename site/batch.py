"""P26 to P30: five hydrogen dispatch sites (three in Germany, two in Italy), in English, German, Italian and Punjabi.

All inputs are synthetic and illustrative. The numbers come from studies/p26-p30/data, see studies/p26-p30/README.md.
Only tools that produced results are listed as used. MATLAB R2026b ran an ODE storage check only (no Optimization Toolbox, so no LP results).
"""
import html
import json
from pathlib import Path

HERE = Path(__file__).parent
DATA = HERE.parent / "studies" / "p26-p30" / "data"
INPUTS = json.loads((DATA / "p26_p30_inputs.json").read_text(encoding="utf-8"))
RESULTS = json.loads((DATA / "p26_p30_results_python.json").read_text(encoding="utf-8"))
REGRESSION = json.loads((DATA / "p26_p30_regression.json").read_text(encoding="utf-8"))
GAMS = {"P26": 57236.17, "P27": 118436.21, "P28": 92146.22, "P29": 44751.27, "P30": 84638.08}
IDS = list(INPUTS)
SLUG = {i: i.lower() for i in IDS}
PAPER = "paper-p26-p30"
WEB = "https://errajat060.github.io/energy-modelling-projects/"
GITSRC = "https://github.com/errajat060/energy-modelling-projects/blob/main/studies/p26-p30/"
CODES = ("en", "de", "it", "pa")
PV = {"P26": .35, "P27": .15, "P28": .20, "P29": .70, "P30": .25}


def num(v, code, d=2):
    s = f"{v:,.{d}f}"
    return s.replace(",", "\u202f").replace(".", ",") if code in ("de", "it") else s


# Everything that changes with the language. The numbers are the same in all four.
T = {
    "en": {
        "h": "Five new hydrogen dispatch sites", "sub": "P26 to P30, Germany and Italy",
        "intro": "Five small linear programs. Each one schedules an electrolyzer with a hydrogen store over 24 hours, so that a fixed daily demand is met at the lowest electricity cost. Three sites are in Germany and two in Italy.",
        "syn": "Synthetic illustrative inputs, not measured market data.", "wp": "Working paper, not peer reviewed",
        "site": "Site", "cost": "Electricity cost (EUR/kg H₂)", "flh": "Full-load hours per day", "unit": "Power only, without plant, grid fees and taxes.",
        "names": {"P26": "Lausitz", "P27": "Ruhr area", "P28": "Cavern corridor", "P29": "Southern Italy, PV and hydrogen", "P30": "Northern Italy hub"},
        "country": {"DE": "Germany", "IT": "Italy"},
        "what": {"P26": "A sector-coupled electrolyzer in the Lausitz region with a mid-size store.", "P27": "An industrial cluster in the Ruhr area with a small store and a high daily demand.",
                 "P28": "A site at a salt cavern corridor with a large store.", "P29": "A solar-powered site in southern Italy. A large PV share lowers the midday price.",
                 "P30": "A hub in northern Italy with a higher mean price and little PV."},
        "figH": "Result of the five sites", "fig1": "Left: electricity cost per kg of hydrogen of the five solved models. Right: optimal electrolyzer power over 24 hours.",
        "regH": "A fast copy of the model: regression", "regT": "3,000 random scenarios were solved and split 75 to 25. Three regression models learned the cost per kg. Scores on the held-out quarter:",
        "regN": "The scores are high because the cost of this model is a smooth function of its inputs. They show that the copy is accurate for this model, not that the model matches reality.",
        "reg": ["Model", "Held-out R²", "Mean error (EUR/kg)"], "regM": {"Ridge poly(2)": "Ridge, degree 2", "Ridge poly(3)": "Ridge, degree 3", "Gradient boosting": "Gradient boosting"},
        "figR": "Regression: predicted against solved cost, held-out scenarios.",
        "swH": "Software used", "swT": "Only tools that produced the results above are listed as used.",
        "sw": [("GAMS 55", "Solved the linear program of all five sites. All five were optimal. The lowest cost matches the Python result to within 0.05 EUR per day."),
               ("Python 3.14, SciPy 1.18 (HiGHS)", "Solved all five sites again and made the dispatch data."),
               ("scikit-learn 1.9", "Trained the three regression models."),
               ("Matplotlib", "Drew both figures."),
               ("Playwright 1.66, Chromium", "Opened these pages in a browser to look at them."),
               ("MATLAB R2026b", "ODE storage check only (end storage 795.2 MWh, ramp penalty 428.9). The Optimization Toolbox is not installed, so no LP result comes from MATLAB.")],
        "macH": "Computer used", "mac": "Apple M2 MacBook, macOS 27.3.1, two displays (built-in 2560 × 1664 and external 1920 × 1080), connected to AC power during the runs.",
        "licH": "Licence and data", "lic": "Original code and text: MIT licence. No data of other parties is used here. If German day-ahead prices from SMARD.de, Bundesnetzagentur are added later, they will carry the attribution CC BY 4.0. No ownership of other people's work is claimed.",
        "ppH": "Working paper", "ppT": "Optimal Electrolyzer Dispatch for Five Hydrogen Sites in Germany and Italy: LP Solutions and a Surrogate Regression. Not peer reviewed.",
        "open": "Open the page", "read": "Read the working paper", "src": "Source files on GitHub", "over": "Overview", "home": "Back to the website", "others": "Other sites",
        "in": "Inputs", "out": "Results", "rows": ["Electrolyzer", "Electricity per kg", "Store", "Daily demand", "Store at start of day", "Lowest daily cost, GAMS", "Lowest daily cost, HiGHS", "Cost per kg", "Full-load hours", "Midday PV share, peak"],
        "u": ["MW", "kWh/kg", "t", "t of H₂", "t", "EUR", "EUR", "EUR/kg", "h", ""],
        "disp": "Electrolyzer power over 24 hours", "hour": "hour", "tools": "Tools used for this site", "toolsT": "GAMS 55 and Python with SciPy HiGHS solved it, Matplotlib drew the chart. Both solvers found the same lowest cost.",
        "skip": "Skip to content", "langs": "Language", "contact": "Contact", "note": "Original code: MIT licence. Working paper, not peer reviewed. Synthetic illustrative inputs.", "locale": "en_GB",
    },
    "de": {
        "h": "Fünf neue Wasserstoff-Standorte", "sub": "P26 bis P30, Deutschland und Italien",
        "intro": "Fünf kleine lineare Programme. Jedes plant einen Elektrolyseur mit Wasserstoffspeicher über 24 Stunden, sodass ein fester Tagesbedarf zu den niedrigsten Stromkosten gedeckt wird. Drei Standorte liegen in Deutschland, zwei in Italien.",
        "syn": "Synthetische Beispieldaten, keine gemessenen Marktdaten.", "wp": "Arbeitspapier, nicht begutachtet",
        "site": "Standort", "cost": "Stromkosten (EUR/kg H₂)", "flh": "Volllaststunden pro Tag", "unit": "Nur Strom, ohne Anlage, Netzentgelte und Steuern.",
        "names": {"P26": "Lausitz", "P27": "Ruhrgebiet", "P28": "Kavernen-Korridor", "P29": "Süditalien, Solar und Wasserstoff", "P30": "Norditalien, Hub"},
        "country": {"DE": "Deutschland", "IT": "Italien"},
        "what": {"P26": "Ein sektorgekoppelter Elektrolyseur in der Lausitz mit mittelgroßem Speicher.", "P27": "Ein Industriecluster im Ruhrgebiet mit kleinem Speicher und hohem Tagesbedarf.",
                 "P28": "Ein Standort an einem Salzkavernen-Korridor mit großem Speicher.", "P29": "Ein Solar-Standort in Süditalien. Ein hoher PV-Anteil senkt den Mittagspreis.",
                 "P30": "Ein Hub in Norditalien mit höherem Durchschnittspreis und wenig PV."},
        "figH": "Ergebnis der fünf Standorte", "fig1": "Links: Stromkosten pro kg Wasserstoff der fünf gelösten Modelle. Rechts: optimale Leistung des Elektrolyseurs über 24 Stunden.",
        "regH": "Eine schnelle Kopie des Modells: Regression", "regT": "3.000 zufällige Szenarien wurden gelöst und im Verhältnis 75 zu 25 geteilt. Drei Regressionsmodelle lernten die Kosten pro kg. Werte auf dem zurückgehaltenen Viertel:",
        "regN": "Die Werte sind hoch, weil die Kosten dieses Modells eine glatte Funktion der Eingaben sind. Sie zeigen, dass die Kopie für dieses Modell genau ist, nicht dass das Modell die Wirklichkeit trifft.",
        "reg": ["Modell", "R² (zurückgehalten)", "Mittlerer Fehler (EUR/kg)"], "regM": {"Ridge poly(2)": "Ridge, Grad 2", "Ridge poly(3)": "Ridge, Grad 3", "Gradient boosting": "Gradient Boosting"},
        "figR": "Regression: vorhergesagte gegen gelöste Kosten, zurückgehaltene Szenarien.",
        "swH": "Verwendete Software", "swT": "Als verwendet sind nur Programme aufgeführt, die die obigen Ergebnisse geliefert haben.",
        "sw": [("GAMS 55", "Löste das lineare Programm aller fünf Standorte. Alle fünf waren optimal. Die niedrigsten Kosten stimmen mit Python auf 0,05 EUR pro Tag überein."),
               ("Python 3.14, SciPy 1.18 (HiGHS)", "Löste alle fünf Standorte erneut und erzeugte die Einsatzdaten."),
               ("scikit-learn 1.9", "Trainierte die drei Regressionsmodelle."),
               ("Matplotlib", "Zeichnete beide Abbildungen."),
               ("Playwright 1.66, Chromium", "Öffnete diese Seiten im Browser zur Ansicht."),
               ("MATLAB R2026b", "Nur ODE-Speicherprüfung (Endspeicher 795,2 MWh, Rampenstrafe 428,9). Die Optimization Toolbox ist nicht installiert, daher stammt kein LP-Ergebnis aus MATLAB.")],
        "macH": "Verwendeter Rechner", "mac": "Apple M2 MacBook, macOS 27.3.1, zwei Bildschirme (eingebaut 2560 × 1664 und extern 1920 × 1080), während der Läufe am Netzstrom.",
        "licH": "Lizenz und Daten", "lic": "Eigener Code und Text: MIT-Lizenz. Hier werden keine Daten Dritter verwendet. Falls später deutsche Day-Ahead-Preise von SMARD.de, Bundesnetzagentur hinzukommen, werden sie mit CC BY 4.0 genannt. Es wird kein Eigentum an der Arbeit anderer beansprucht.",
        "ppH": "Arbeitspapier", "ppT": "Optimaler Elektrolyseur-Einsatz für fünf Wasserstoff-Standorte in Deutschland und Italien: LP-Lösungen und eine Ersatz-Regression. Nicht begutachtet.",
        "open": "Seite öffnen", "read": "Arbeitspapier lesen", "src": "Quelldateien auf GitHub", "over": "Übersicht", "home": "Zurück zur Website", "others": "Andere Standorte",
        "in": "Eingaben", "out": "Ergebnisse", "rows": ["Elektrolyseur", "Strom pro kg", "Speicher", "Tagesbedarf", "Speicher zu Tagesbeginn", "Niedrigste Tageskosten, GAMS", "Niedrigste Tageskosten, HiGHS", "Kosten pro kg", "Volllaststunden", "PV-Anteil mittags, Spitze"],
        "u": ["MW", "kWh/kg", "t", "t H₂", "t", "EUR", "EUR", "EUR/kg", "h", ""],
        "disp": "Leistung des Elektrolyseurs über 24 Stunden", "hour": "Stunde", "tools": "Verwendete Programme für diesen Standort", "toolsT": "GAMS 55 und Python mit SciPy HiGHS haben es gelöst, Matplotlib zeichnete das Diagramm. Beide Löser fanden dieselben niedrigsten Kosten.",
        "skip": "Direkt zum Inhalt", "langs": "Sprache", "contact": "Kontakt", "note": "Eigener Code: MIT-Lizenz. Arbeitspapier, nicht begutachtet. Synthetische Beispieldaten.", "locale": "de_DE",
    },
    "it": {
        "h": "Cinque nuovi siti a idrogeno", "sub": "Da P26 a P30, Germania e Italia",
        "intro": "Cinque piccoli programmi lineari. Ognuno pianifica per 24 ore un elettrolizzatore con un serbatoio di idrogeno, in modo da coprire una domanda giornaliera fissa al costo minimo dell'elettricità. Tre siti sono in Germania e due in Italia.",
        "syn": "Dati sintetici a scopo illustrativo, non dati di mercato misurati.", "wp": "Articolo di lavoro, non sottoposto a revisione",
        "site": "Sito", "cost": "Costo dell'elettricità (EUR/kg H₂)", "flh": "Ore a pieno carico al giorno", "unit": "Solo elettricità, senza impianto, oneri di rete e imposte.",
        "names": {"P26": "Lusazia", "P27": "Area della Ruhr", "P28": "Corridoio delle caverne", "P29": "Sud Italia, fotovoltaico e idrogeno", "P30": "Hub nel Nord Italia"},
        "country": {"DE": "Germania", "IT": "Italia"},
        "what": {"P26": "Un elettrolizzatore accoppiato ai settori in Lusazia, con un serbatoio medio.", "P27": "Un polo industriale nella Ruhr con un piccolo serbatoio e una domanda giornaliera alta.",
                 "P28": "Un sito lungo un corridoio di caverne saline con un grande serbatoio.", "P29": "Un sito solare nel Sud Italia. Una grande quota di fotovoltaico abbassa il prezzo di mezzogiorno.",
                 "P30": "Un hub nel Nord Italia con prezzo medio più alto e poco fotovoltaico."},
        "figH": "Risultato dei cinque siti", "fig1": "A sinistra: costo dell'elettricità per kg di idrogeno dei cinque modelli risolti. A destra: potenza ottimale dell'elettrolizzatore nelle 24 ore.",
        "regH": "Una copia veloce del modello: la regressione", "regT": "Sono stati risolti 3.000 scenari casuali, divisi 75 a 25. Tre modelli di regressione hanno imparato il costo per kg. Valori sul quarto tenuto da parte:",
        "regN": "I valori sono alti perché il costo di questo modello è una funzione liscia dei suoi dati. Mostrano che la copia è precisa per questo modello, non che il modello corrisponda alla realtà.",
        "reg": ["Modello", "R² (test)", "Errore medio (EUR/kg)"], "regM": {"Ridge poly(2)": "Ridge, grado 2", "Ridge poly(3)": "Ridge, grado 3", "Gradient boosting": "Gradient boosting"},
        "figR": "Regressione: costo previsto contro costo risolto, scenari di test.",
        "swH": "Software usato", "swT": "Sono indicati come usati solo i programmi che hanno prodotto i risultati qui sopra.",
        "sw": [("GAMS 55", "Ha risolto il programma lineare di tutti e cinque i siti. Tutti e cinque erano ottimali. Il costo minimo coincide con Python entro 0,05 EUR al giorno."),
               ("Python 3.14, SciPy 1.18 (HiGHS)", "Ha risolto di nuovo i cinque siti e creato i dati di esercizio."),
               ("scikit-learn 1.9", "Ha addestrato i tre modelli di regressione."),
               ("Matplotlib", "Ha disegnato le due figure."),
               ("Playwright 1.66, Chromium", "Ha aperto queste pagine in un browser per controllarle."),
               ("MATLAB R2026b", "Solo verifica ODE dell'accumulo (accumulo finale 795,2 MWh, penalità di rampa 428,9). L'Optimization Toolbox non è installata, quindi nessun risultato LP viene da MATLAB.")],
        "macH": "Computer usato", "mac": "Apple M2 MacBook, macOS 27.3.1, due schermi (integrato 2560 × 1664 ed esterno 1920 × 1080), collegato alla rete elettrica durante le esecuzioni.",
        "licH": "Licenza e dati", "lic": "Codice e testo originali: licenza MIT. Qui non si usano dati di terzi. Se in seguito si aggiungeranno i prezzi day-ahead tedeschi di SMARD.de, Bundesnetzagentur, saranno indicati con CC BY 4.0. Non si rivendica la proprietà del lavoro di altri.",
        "ppH": "Articolo di lavoro", "ppT": "Esercizio ottimale dell'elettrolizzatore per cinque siti a idrogeno in Germania e Italia: soluzioni LP e una regressione surrogata. Non sottoposto a revisione.",
        "open": "Apri la pagina", "read": "Leggi l'articolo di lavoro", "src": "File sorgente su GitHub", "over": "Panoramica", "home": "Torna al sito", "others": "Altri siti",
        "in": "Dati di ingresso", "out": "Risultati", "rows": ["Elettrolizzatore", "Elettricità per kg", "Serbatoio", "Domanda giornaliera", "Serbatoio a inizio giornata", "Costo minimo giornaliero, GAMS", "Costo minimo giornaliero, HiGHS", "Costo per kg", "Ore a pieno carico", "Quota FV a mezzogiorno, picco"],
        "u": ["MW", "kWh/kg", "t", "t di H₂", "t", "EUR", "EUR", "EUR/kg", "h", ""],
        "disp": "Potenza dell'elettrolizzatore nelle 24 ore", "hour": "ora", "tools": "Programmi usati per questo sito", "toolsT": "Lo hanno risolto GAMS 55 e Python con SciPy HiGHS, Matplotlib ha disegnato il grafico. Entrambi i solutori hanno trovato lo stesso costo minimo.",
        "skip": "Vai al contenuto", "langs": "Lingua", "contact": "Contatti", "note": "Codice originale: licenza MIT. Articolo di lavoro, non sottoposto a revisione. Dati sintetici a scopo illustrativo.", "locale": "it_IT",
    },
    "pa": {
        "h": "ਪੰਜ ਨਵੀਆਂ ਹਾਈਡ੍ਰੋਜਨ ਥਾਵਾਂ", "sub": "P26 ਤੋਂ P30, ਜਰਮਨੀ ਅਤੇ ਇਟਲੀ",
        "intro": "ਪੰਜ ਛੋਟੇ ਰੇਖਿਕ ਪ੍ਰੋਗਰਾਮ। ਹਰ ਇੱਕ 24 ਘੰਟਿਆਂ ਲਈ ਹਾਈਡ੍ਰੋਜਨ ਭੰਡਾਰ ਵਾਲੇ ਇਲੈਕਟ੍ਰੋਲਾਈਜ਼ਰ ਦੀ ਯੋਜਨਾ ਬਣਾਉਂਦਾ ਹੈ, ਤਾਂ ਜੋ ਰੋਜ਼ ਦੀ ਤੈਅ ਮੰਗ ਸਭ ਤੋਂ ਘੱਟ ਬਿਜਲੀ ਖ਼ਰਚ ਨਾਲ ਪੂਰੀ ਹੋਵੇ। ਤਿੰਨ ਥਾਵਾਂ ਜਰਮਨੀ ਵਿੱਚ ਅਤੇ ਦੋ ਇਟਲੀ ਵਿੱਚ ਹਨ।",
        "syn": "ਬਣਾਉਟੀ ਉਦਾਹਰਨ ਡੇਟਾ, ਮਾਪਿਆ ਹੋਇਆ ਬਾਜ਼ਾਰੀ ਡੇਟਾ ਨਹੀਂ।", "wp": "ਕੰਮ-ਪੇਪਰ, ਸਮੀਖਿਆ ਨਹੀਂ ਹੋਈ",
        "site": "ਥਾਂ", "cost": "ਬਿਜਲੀ ਦਾ ਖ਼ਰਚ (EUR/kg H₂)", "flh": "ਪੂਰੇ ਲੋਡ ਦੇ ਘੰਟੇ ਰੋਜ਼", "unit": "ਸਿਰਫ਼ ਬਿਜਲੀ, ਪਲਾਂਟ, ਗਰਿੱਡ ਫ਼ੀਸ ਅਤੇ ਟੈਕਸ ਤੋਂ ਬਿਨਾਂ।",
        "names": {"P26": "ਲਾਉਜ਼ਿਟਸ", "P27": "ਰੂਹਰ ਖੇਤਰ", "P28": "ਗੁਫ਼ਾ ਗਲਿਆਰਾ", "P29": "ਦੱਖਣੀ ਇਟਲੀ, ਸੂਰਜੀ ਅਤੇ ਹਾਈਡ੍ਰੋਜਨ", "P30": "ਉੱਤਰੀ ਇਟਲੀ ਹੱਬ"},
        "country": {"DE": "ਜਰਮਨੀ", "IT": "ਇਟਲੀ"},
        "what": {"P26": "ਲਾਉਜ਼ਿਟਸ ਵਿੱਚ ਦدرمਿਆਨੇ ਭੰਡਾਰ ਵਾਲਾ ਇਲੈਕਟ੍ਰੋਲਾਈਜ਼ਰ।", "P27": "ਰੂਹਰ ਖੇਤਰ ਵਿੱਚ ਉਦਯੋਗੀ ਗੁੱਟ, ਛੋਟਾ ਭੰਡਾਰ ਅਤੇ ਵੱਧ ਰੋਜ਼ਾਨਾ ਮੰਗ।",
                 "P28": "ਲੂਣ ਦੀਆਂ ਗੁਫ਼ਾਵਾਂ ਦੇ ਗਲਿਆਰੇ ਕੋਲ ਵੱਡੇ ਭੰਡਾਰ ਵਾਲੀ ਥਾਂ।", "P29": "ਦੱਖਣੀ ਇਟਲੀ ਵਿੱਚ ਸੂਰਜੀ ਬਿਜਲੀ ਵਾਲੀ ਥਾਂ। ਵੱਧ ਸੂਰਜੀ ਹਿੱਸਾ ਦੁਪਹਿਰ ਦਾ ਭਾਅ ਘਟਾਉਂਦਾ ਹੈ।",
                 "P30": "ਉੱਤਰੀ ਇਟਲੀ ਦਾ ਹੱਬ, ਔਸਤ ਭਾਅ ਵੱਧ ਅਤੇ ਸੂਰਜੀ ਬਿਜਲੀ ਘੱਟ।"},
        "figH": "ਪੰਜ ਥਾਵਾਂ ਦਾ ਨਤੀਜਾ", "fig1": "ਖੱਬੇ: ਹੱਲ ਹੋਏ ਪੰਜ ਮਾਡਲਾਂ ਵਿੱਚ ਪ੍ਰਤੀ ਕਿਲੋ ਹਾਈਡ੍ਰੋਜਨ ਬਿਜਲੀ ਦਾ ਖ਼ਰਚ। ਸੱਜੇ: 24 ਘੰਟਿਆਂ ਵਿੱਚ ਇਲੈਕਟ੍ਰੋਲਾਈਜ਼ਰ ਦੀ ਸਭ ਤੋਂ ਵਧੀਆ ਸ਼ਕਤੀ।",
        "regH": "ਮਾਡਲ ਦੀ ਤੇਜ਼ ਨਕਲ: ਰਿਗਰੈਸ਼ਨ", "regT": "3,000 ਬੇਤਰਤੀਬੇ ਹਾਲਾਤ ਹੱਲ ਕੀਤੇ ਅਤੇ 75 ਤੇ 25 ਵਿੱਚ ਵੰਡੇ। ਤਿੰਨ ਰਿਗਰੈਸ਼ਨ ਮਾਡਲਾਂ ਨੇ ਪ੍ਰਤੀ ਕਿਲੋ ਖ਼ਰਚ ਸਿੱਖਿਆ। ਰੱਖੇ ਹੋਏ ਚੌਥੇ ਹਿੱਸੇ ਉੱਤੇ ਅੰਕ:",
        "regN": "ਅੰਕ ਉੱਚੇ ਹਨ ਕਿਉਂਕਿ ਇਸ ਮਾਡਲ ਦਾ ਖ਼ਰਚ ਇਸ ਦੇ ਇਨਪੁੱਟ ਦਾ ਸੁਚਾਰੂ ਫੰਕਸ਼ਨ ਹੈ। ਇਹ ਦੱਸਦੇ ਹਨ ਕਿ ਨਕਲ ਇਸ ਮਾਡਲ ਲਈ ਸਹੀ ਹੈ, ਇਹ ਨਹੀਂ ਕਿ ਮਾਡਲ ਅਸਲੀਅਤ ਨਾਲ ਮੇਲ ਖਾਂਦਾ ਹੈ।",
        "reg": ["ਮਾਡਲ", "R² (ਰੱਖਿਆ ਹਿੱਸਾ)", "ਔਸਤ ਗ਼ਲਤੀ (EUR/kg)"], "regM": {"Ridge poly(2)": "ਰਿਜ, ਦਰਜਾ 2", "Ridge poly(3)": "ਰਿਜ, ਦਰਜਾ 3", "Gradient boosting": "ਗਰੇਡੀਐਂਟ ਬੂਸਟਿੰਗ"},
        "figR": "ਰਿਗਰੈਸ਼ਨ: ਅੰਦਾਜ਼ਾ ਲਾਇਆ ਖ਼ਰਚ ਬਨਾਮ ਹੱਲ ਕੀਤਾ ਖ਼ਰਚ, ਰੱਖੇ ਹੋਏ ਹਾਲਾਤ।",
        "swH": "ਵਰਤਿਆ ਸਾਫ਼ਟਵੇਅਰ", "swT": "ਸਿਰਫ਼ ਉਹੀ ਪ੍ਰੋਗਰਾਮ ਵਰਤੇ ਹੋਏ ਦੱਸੇ ਹਨ ਜਿਨ੍ਹਾਂ ਨੇ ਉੱਪਰਲੇ ਨਤੀਜੇ ਦਿੱਤੇ।",
        "sw": [("GAMS 55", "ਪੰਜਾਂ ਥਾਵਾਂ ਦਾ ਰੇਖਿਕ ਪ੍ਰੋਗਰਾਮ ਹੱਲ ਕੀਤਾ। ਸਾਰੇ ਪੰਜ ਸਭ ਤੋਂ ਵਧੀਆ ਨਿਕਲੇ। ਸਭ ਤੋਂ ਘੱਟ ਖ਼ਰਚ Python ਨਾਲ ਰੋਜ਼ 0.05 EUR ਦੇ ਅੰਦਰ ਮਿਲਦਾ ਹੈ।"),
               ("Python 3.14, SciPy 1.18 (HiGHS)", "ਪੰਜੇ ਥਾਵਾਂ ਮੁੜ ਹੱਲ ਕੀਤੀਆਂ ਅਤੇ ਚਲਾਉਣ ਦਾ ਡੇਟਾ ਬਣਾਇਆ।"),
               ("scikit-learn 1.9", "ਤਿੰਨ ਰਿਗਰੈਸ਼ਨ ਮਾਡਲ ਸਿਖਾਏ।"),
               ("Matplotlib", "ਦੋਵੇਂ ਤਸਵੀਰਾਂ ਬਣਾਈਆਂ।"),
               ("Playwright 1.66, Chromium", "ਇਹ ਪੰਨੇ ਬ੍ਰਾਊਜ਼ਰ ਵਿੱਚ ਖੋਲ੍ਹ ਕੇ ਵੇਖੇ।"),
               ("MATLAB R2026b", "ਸਿਰਫ਼ ODE ਭੰਡਾਰ ਜਾਂਚ (ਅੰਤਿਮ ਭੰਡਾਰ 795.2 MWh, ਰੈਂਪ ਜੁਰਮਾਨਾ 428.9)। Optimization Toolbox ਲੱਗੀ ਨਹੀਂ, ਇਸ ਲਈ ਕੋਈ LP ਨਤੀਜਾ MATLAB ਤੋਂ ਨਹੀਂ।")],
        "macH": "ਵਰਤਿਆ ਕੰਪਿਊਟਰ", "mac": "Apple M2 MacBook, macOS 27.3.1, ਦੋ ਸਕਰੀਨਾਂ (ਅੰਦਰੂਨੀ 2560 × 1664 ਅਤੇ ਬਾਹਰੀ 1920 × 1080), ਚਲਾਉਣ ਵੇਲੇ ਬਿਜਲੀ ਨਾਲ ਜੁੜਿਆ।",
        "licH": "ਲਾਇਸੰਸ ਅਤੇ ਡੇਟਾ", "lic": "ਆਪਣਾ ਕੋਡ ਅਤੇ ਲਿਖਤ: MIT ਲਾਇਸੰਸ। ਇੱਥੇ ਹੋਰਨਾਂ ਦਾ ਡੇਟਾ ਨਹੀਂ ਵਰਤਿਆ। ਜੇ ਬਾਅਦ ਵਿੱਚ SMARD.de, Bundesnetzagentur ਦੇ ਜਰਮਨ ਭਾਅ ਜੋੜੇ ਗਏ, ਤਾਂ ਉਨ੍ਹਾਂ ਨਾਲ CC BY 4.0 ਦਾ ਹਵਾਲਾ ਹੋਵੇਗਾ। ਹੋਰਨਾਂ ਦੇ ਕੰਮ ਉੱਤੇ ਕੋਈ ਮਾਲਕੀ ਦਾ ਦਾਅਵਾ ਨਹੀਂ।",
        "ppH": "ਕੰਮ-ਪੇਪਰ", "ppT": "ਜਰਮਨੀ ਅਤੇ ਇਟਲੀ ਦੀਆਂ ਪੰਜ ਹਾਈਡ੍ਰੋਜਨ ਥਾਵਾਂ ਲਈ ਇਲੈਕਟ੍ਰੋਲਾਈਜ਼ਰ ਦੀ ਸਭ ਤੋਂ ਵਧੀਆ ਯੋਜਨਾ: LP ਹੱਲ ਅਤੇ ਬਦਲਵੀਂ ਰਿਗਰੈਸ਼ਨ। ਸਮੀਖਿਆ ਨਹੀਂ ਹੋਈ।",
        "open": "ਪੰਨਾ ਖੋਲ੍ਹੋ", "read": "ਕੰਮ-ਪੇਪਰ ਪੜ੍ਹੋ", "src": "GitHub ਉੱਤੇ ਸਰੋਤ ਫ਼ਾਈਲਾਂ", "over": "ਝਲਕ", "home": "ਵੈੱਬਸਾਈਟ ਉੱਤੇ ਵਾਪਸ", "others": "ਹੋਰ ਥਾਵਾਂ",
        "in": "ਇਨਪੁੱਟ", "out": "ਨਤੀਜੇ", "rows": ["ਇਲੈਕਟ੍ਰੋਲਾਈਜ਼ਰ", "ਪ੍ਰਤੀ ਕਿਲੋ ਬਿਜਲੀ", "ਭੰਡਾਰ", "ਰੋਜ਼ਾਨਾ ਮੰਗ", "ਦਿਨ ਦੀ ਸ਼ੁਰੂਆਤ ਵਿੱਚ ਭੰਡਾਰ", "ਸਭ ਤੋਂ ਘੱਟ ਰੋਜ਼ਾਨਾ ਖ਼ਰਚ, GAMS", "ਸਭ ਤੋਂ ਘੱਟ ਰੋਜ਼ਾਨਾ ਖ਼ਰਚ, HiGHS", "ਪ੍ਰਤੀ ਕਿਲੋ ਖ਼ਰਚ", "ਪੂਰੇ ਲੋਡ ਦੇ ਘੰਟੇ", "ਦੁਪਹਿਰ ਦਾ ਸੂਰਜੀ ਹਿੱਸਾ, ਸਿਖਰ"],
        "u": ["MW", "kWh/kg", "t", "t H₂", "t", "EUR", "EUR", "EUR/kg", "h", ""],
        "disp": "24 ਘੰਟਿਆਂ ਵਿੱਚ ਇਲੈਕਟ੍ਰੋਲਾਈਜ਼ਰ ਦੀ ਸ਼ਕਤੀ", "hour": "ਘੰਟਾ", "tools": "ਇਸ ਥਾਂ ਲਈ ਵਰਤੇ ਪ੍ਰੋਗਰਾਮ", "toolsT": "GAMS 55 ਅਤੇ SciPy HiGHS ਵਾਲੇ Python ਨੇ ਇਹ ਹੱਲ ਕੀਤਾ, Matplotlib ਨੇ ਚਾਰਟ ਬਣਾਇਆ। ਦੋਵਾਂ ਹੱਲਕਾਰਾਂ ਨੇ ਇੱਕੋ ਘੱਟੋ-ਘੱਟ ਖ਼ਰਚ ਲੱਭਿਆ।",
        "skip": "ਸਿੱਧਾ ਸਮੱਗਰੀ ਤੇ ਜਾਓ", "langs": "ਭਾਸ਼ਾ", "contact": "ਸੰਪਰਕ", "note": "ਆਪਣਾ ਕੋਡ: MIT ਲਾਇਸੰਸ। ਕੰਮ-ਪੇਪਰ, ਸਮੀਖਿਆ ਨਹੀਂ ਹੋਈ। ਬਣਾਉਟੀ ਉਦਾਹਰਨ ਡੇਟਾ।", "locale": "pa_IN",
    },
}
T["pa"]["what"]["P26"] = "ਲਾਉਜ਼ਿਟਸ ਵਿੱਚ ਦਰਮਿਆਨੇ ਭੰਡਾਰ ਵਾਲਾ ਇਲੈਕਟ੍ਰੋਲਾਈਜ਼ਰ।"

# The working paper, in the same four languages: (heading, paragraph list). Tables come from the data.
PAPER_TXT = {
    "en": {
        "title": "Optimal Electrolyzer Dispatch for Five Hydrogen Sites in Germany and Italy: LP Solutions and a Surrogate Regression",
        "meta": "Author: Rajat Kumar · Status: working paper, not peer reviewed · Code licence: MIT",
        "abs": ("Abstract", "We formulate a 24-hour linear program that schedules a grid- and PV-supplied electrolyzer with hydrogen storage to meet a fixed daily offtake at minimum electricity cost. Five stylised sites are solved: three in Germany (P26 Lausitz, P27 Ruhr, P28 cavern corridor) and two in Italy (P29 southern PV, P30 northern hub). All five solve to optimality in GAMS 55 and in SciPy/HiGHS, with objectives within 0.05 EUR per day. Electricity cost ranges from 3.73 to 6.51 EUR/kg H₂. A cubic ridge-regression surrogate trained on 3,000 solved scenarios reproduces the cost with held-out R² = 0.996 (mean error 0.07 EUR/kg). All inputs are synthetic and illustrative; results are not forecasts of real market outcomes."),
        "model": ("1. Model", ["Decision variables: electrolyzer power x(t) in MW between 0 and the capacity, and storage level s(t) in kg between 0 and the store size, for 24 hours.",
                              "Objective: minimise the sum of price(t) × x(t), where the price is the grid price scaled by one minus the PV share of that hour.",
                              "Balance: s(t) = s(t−1) + 1000 / e × x(t) − d(t), with e the electricity per kg (stack and compression) and d(t) the hourly offtake. The store at the end of the day must be at least the store at the start.",
                              "Left out: part-load efficiency, ramping, degradation, capital cost, water and grid fees. The cost is electricity only."]),
        "cases": ("2. Cases (synthetic inputs)", "The price profiles are sinusoidal daily shapes with noise around site-specific means of 95 to 135 EUR/MWh. They are not SMARD, Bundesnetzagentur or Terna data."),
        "res": ("3. Results", "GAMS 55 returned Optimal for all five; its objectives match HiGHS within the rounding of the input files (P26: 57,236.17 against 57,236.13 EUR). Southern Italy is cheapest because its assumed 70 % PV share cuts the price at midday. The northern hub is costliest because of its higher mean price and low PV share."),
        "reg": ("4. Surrogate regression", "3,000 random scenarios (mean price 70 to 150, daily amplitude 10 to 60, PV peak 0 to 0.8, capacity 25 to 80 MW, 50 to 60 kWh/kg, store 2 to 20 t, offtake 8 to 24 t per day) were solved and split 75 to 25. Gradient boosting ranks the mean price (0.50), the PV peak (0.19) and the offtake (0.13) highest. The high R² is expected: the cost is a smooth function of these inputs. It shows an accurate copy of this model, not that the model matches reality. Scores are as measured, with no tuning on the test set."),
        "soft": ("5. Software and environment", "GAMS 55 (linear program), Python 3.14 with SciPy 1.18 (HiGHS), scikit-learn 1.9 and Matplotlib (regression and figures), Playwright 1.66 with Chromium (page preview). Apple M2 MacBook, macOS 27.3.1, on AC power. MATLAB R2026b ran an ODE storage check only (end storage 795.2 MWh); the Optimization Toolbox is not installed, so no LP result comes from MATLAB."),
        "lim": ("6. Limits and next steps", "Synthetic prices, one day, electricity-only cost and one model structure. Next: openly licensed price data with attribution, part-load efficiency, degradation and capital cost for a full cost of hydrogen, and multi-day storage cycling."),
        "lic": ("Data and licences", "Original code and text: MIT. No data of other parties is used. If SMARD.de, Bundesnetzagentur data is added later, it will be attributed under CC BY 4.0. No ownership is claimed over the work of others."),
        "cols": ["Site", "Capacity (MW)", "kWh/kg", "Store (kg)", "Offtake (kg/day)", "PV share, peak"], "rc": ["Site", "Electricity cost (EUR/kg)", "Full-load hours per day"],
    },
    "de": {
        "title": "Optimaler Elektrolyseur-Einsatz für fünf Wasserstoff-Standorte in Deutschland und Italien: LP-Lösungen und eine Ersatz-Regression",
        "meta": "Autor: Rajat Kumar · Status: Arbeitspapier, nicht begutachtet · Code-Lizenz: MIT",
        "abs": ("Zusammenfassung", "Wir formulieren ein lineares Programm über 24 Stunden, das einen mit Netz- und PV-Strom versorgten Elektrolyseur mit Wasserstoffspeicher so einplant, dass eine feste Tagesabnahme zu minimalen Stromkosten gedeckt wird. Fünf vereinfachte Standorte werden gelöst: drei in Deutschland (P26 Lausitz, P27 Ruhr, P28 Kavernen-Korridor) und zwei in Italien (P29 Süditalien PV, P30 Norditalien Hub). Alle fünf sind in GAMS 55 und in SciPy/HiGHS optimal, die Zielwerte liegen innerhalb von 0,05 EUR pro Tag. Die Stromkosten reichen von 3,73 bis 6,51 EUR/kg H₂. Eine kubische Ridge-Regression, trainiert mit 3.000 gelösten Szenarien, gibt die Kosten mit R² = 0,996 auf zurückgehaltenen Daten wieder (mittlerer Fehler 0,07 EUR/kg). Alle Eingaben sind synthetisch und beispielhaft; die Ergebnisse sind keine Prognosen realer Märkte."),
        "model": ("1. Modell", ["Entscheidungsgrößen: Elektrolyseurleistung x(t) in MW zwischen 0 und der Kapazität sowie Speicherstand s(t) in kg zwischen 0 und der Speichergröße, für 24 Stunden.",
                              "Ziel: die Summe aus Preis(t) × x(t) minimieren, wobei der Preis der Netzpreis mal eins minus PV-Anteil der Stunde ist.",
                              "Bilanz: s(t) = s(t−1) + 1000 / e × x(t) − d(t), mit e als Strom pro kg (Stack und Verdichtung) und d(t) als stündlicher Abnahme. Der Speicher am Tagesende muss mindestens so voll sein wie am Anfang.",
                              "Nicht enthalten: Teillast-Wirkungsgrad, Laständerungsgrenzen, Alterung, Investitionskosten, Wasser und Netzentgelte. Die Kosten sind nur Stromkosten."]),
        "cases": ("2. Fälle (synthetische Eingaben)", "Die Preisprofile sind sinusförmige Tagesverläufe mit Rauschen um standortspezifische Mittelwerte von 95 bis 135 EUR/MWh. Es sind keine Daten von SMARD, der Bundesnetzagentur oder Terna."),
        "res": ("3. Ergebnisse", "GAMS 55 meldete für alle fünf Optimal; die Zielwerte stimmen mit HiGHS im Rahmen der Rundung der Eingabedateien überein (P26: 57.236,17 gegen 57.236,13 EUR). Süditalien ist am günstigsten, weil der angenommene PV-Anteil von 70 % den Preis mittags senkt. Der Hub in Norditalien ist am teuersten wegen des höheren Durchschnittspreises und des geringen PV-Anteils."),
        "reg": ("4. Ersatz-Regression", "3.000 zufällige Szenarien (mittlerer Preis 70 bis 150, Tagesamplitude 10 bis 60, PV-Spitze 0 bis 0,8, Kapazität 25 bis 80 MW, 50 bis 60 kWh/kg, Speicher 2 bis 20 t, Abnahme 8 bis 24 t pro Tag) wurden gelöst und 75 zu 25 geteilt. Gradient Boosting stuft den mittleren Preis (0,50), die PV-Spitze (0,19) und die Abnahme (0,13) am höchsten ein. Das hohe R² ist zu erwarten: Die Kosten sind eine glatte Funktion dieser Eingaben. Es zeigt eine genaue Kopie dieses Modells, nicht dass das Modell die Wirklichkeit trifft. Die Werte sind wie gemessen, ohne Abstimmung auf den Testdaten."),
        "soft": ("5. Software und Umgebung", "GAMS 55 (lineares Programm), Python 3.14 mit SciPy 1.18 (HiGHS), scikit-learn 1.9 und Matplotlib (Regression und Abbildungen), Playwright 1.66 mit Chromium (Seitenvorschau). Apple M2 MacBook, macOS 27.3.1, am Netzstrom. MATLAB R2026b führte nur eine ODE-Speicherprüfung aus (Endspeicher 795,2 MWh); die Optimization Toolbox ist nicht installiert, daher stammt kein LP-Ergebnis aus MATLAB."),
        "lim": ("6. Grenzen und nächste Schritte", "Synthetische Preise, ein Tag, nur Stromkosten und eine Modellstruktur. Als Nächstes: offen lizenzierte Preisdaten mit Quellenangabe, Teillast-Wirkungsgrad, Alterung und Investitionskosten für die vollen Wasserstoffkosten sowie Speicherzyklen über mehrere Tage."),
        "lic": ("Daten und Lizenzen", "Eigener Code und Text: MIT. Es werden keine Daten Dritter verwendet. Falls später Daten von SMARD.de, Bundesnetzagentur hinzukommen, werden sie mit CC BY 4.0 genannt. Es wird kein Eigentum an der Arbeit anderer beansprucht."),
        "cols": ["Standort", "Kapazität (MW)", "kWh/kg", "Speicher (kg)", "Abnahme (kg/Tag)", "PV-Anteil, Spitze"], "rc": ["Standort", "Stromkosten (EUR/kg)", "Volllaststunden pro Tag"],
    },
    "it": {
        "title": "Esercizio ottimale dell'elettrolizzatore per cinque siti a idrogeno in Germania e Italia: soluzioni LP e una regressione surrogata",
        "meta": "Autore: Rajat Kumar · Stato: articolo di lavoro, non sottoposto a revisione · Licenza del codice: MIT",
        "abs": ("Sintesi", "Formuliamo un programma lineare di 24 ore che pianifica un elettrolizzatore alimentato da rete e fotovoltaico, con serbatoio di idrogeno, per coprire un prelievo giornaliero fisso al costo minimo dell'elettricità. Sono risolti cinque siti semplificati: tre in Germania (P26 Lusazia, P27 Ruhr, P28 corridoio delle caverne) e due in Italia (P29 fotovoltaico al Sud, P30 hub al Nord). Tutti e cinque sono ottimali in GAMS 55 e in SciPy/HiGHS, con obiettivi entro 0,05 EUR al giorno. Il costo dell'elettricità va da 3,73 a 6,51 EUR/kg H₂. Una regressione ridge cubica, addestrata su 3.000 scenari risolti, riproduce il costo con R² = 0,996 sui dati di test (errore medio 0,07 EUR/kg). Tutti i dati sono sintetici e illustrativi; i risultati non sono previsioni di mercati reali."),
        "model": ("1. Modello", ["Variabili: potenza dell'elettrolizzatore x(t) in MW tra 0 e la capacità, e livello del serbatoio s(t) in kg tra 0 e la dimensione del serbatoio, per 24 ore.",
                              "Obiettivo: minimizzare la somma di prezzo(t) × x(t), dove il prezzo è il prezzo di rete moltiplicato per uno meno la quota fotovoltaica dell'ora.",
                              "Bilancio: s(t) = s(t−1) + 1000 / e × x(t) − d(t), con e l'elettricità per kg (stack e compressione) e d(t) il prelievo orario. A fine giornata il serbatoio deve essere almeno pieno come all'inizio.",
                              "Non incluso: rendimento a carico parziale, rampe, degrado, costo di capitale, acqua e oneri di rete. Il costo è solo elettricità."]),
        "cases": ("2. Casi (dati sintetici)", "I profili di prezzo sono andamenti giornalieri sinusoidali con rumore attorno a medie specifiche del sito, da 95 a 135 EUR/MWh. Non sono dati di SMARD, Bundesnetzagentur o Terna."),
        "res": ("3. Risultati", "GAMS 55 ha restituito Optimal per tutti e cinque; i suoi obiettivi coincidono con HiGHS entro l'arrotondamento dei file di ingresso (P26: 57.236,17 contro 57.236,13 EUR). Il Sud Italia è il più economico perché la quota fotovoltaica ipotizzata del 70 % abbassa il prezzo a mezzogiorno. L'hub del Nord è il più costoso per il prezzo medio più alto e la poca quota fotovoltaica."),
        "reg": ("4. Regressione surrogata", "Sono stati risolti 3.000 scenari casuali (prezzo medio 70–150, ampiezza giornaliera 10–60, picco FV 0–0,8, capacità 25–80 MW, 50–60 kWh/kg, serbatoio 2–20 t, prelievo 8–24 t al giorno), divisi 75 a 25. Il gradient boosting colloca in alto il prezzo medio (0,50), il picco FV (0,19) e il prelievo (0,13). L'R² alto è atteso: il costo è una funzione liscia di questi dati. Mostra una copia precisa di questo modello, non che il modello corrisponda alla realtà. I valori sono quelli misurati, senza ottimizzazione sui dati di test."),
        "soft": ("5. Software e ambiente", "GAMS 55 (programma lineare), Python 3.14 con SciPy 1.18 (HiGHS), scikit-learn 1.9 e Matplotlib (regressione e figure), Playwright 1.66 con Chromium (anteprima delle pagine). Apple M2 MacBook, macOS 27.3.1, collegato alla rete elettrica. MATLAB R2026b ha eseguito solo una verifica ODE dell'accumulo (accumulo finale 795,2 MWh); l'Optimization Toolbox non è installata, quindi nessun risultato LP viene da MATLAB."),
        "lim": ("6. Limiti e prossimi passi", "Prezzi sintetici, un solo giorno, costo della sola elettricità e una sola struttura di modello. Prossimi passi: dati di prezzo con licenza aperta e attribuzione, rendimento a carico parziale, degrado e costo di capitale per il costo pieno dell'idrogeno, cicli del serbatoio su più giorni."),
        "lic": ("Dati e licenze", "Codice e testo originali: MIT. Non si usano dati di terzi. Se in seguito si aggiungono dati di SMARD.de, Bundesnetzagentur, saranno indicati con CC BY 4.0. Non si rivendica la proprietà del lavoro di altri."),
        "cols": ["Sito", "Capacità (MW)", "kWh/kg", "Serbatoio (kg)", "Prelievo (kg/giorno)", "Quota FV, picco"], "rc": ["Sito", "Costo dell'elettricità (EUR/kg)", "Ore a pieno carico al giorno"],
    },
    "pa": {
        "title": "ਜਰਮਨੀ ਅਤੇ ਇਟਲੀ ਦੀਆਂ ਪੰਜ ਹਾਈਡ੍ਰੋਜਨ ਥਾਵਾਂ ਲਈ ਇਲੈਕਟ੍ਰੋਲਾਈਜ਼ਰ ਦੀ ਸਭ ਤੋਂ ਵਧੀਆ ਯੋਜਨਾ: LP ਹੱਲ ਅਤੇ ਬਦਲਵੀਂ ਰਿਗਰੈਸ਼ਨ",
        "meta": "ਲੇਖਕ: Rajat Kumar · ਹਾਲਤ: ਕੰਮ-ਪੇਪਰ, ਸਮੀਖਿਆ ਨਹੀਂ ਹੋਈ · ਕੋਡ ਲਾਇਸੰਸ: MIT",
        "abs": ("ਸਾਰ", "ਅਸੀਂ 24 ਘੰਟਿਆਂ ਦਾ ਰੇਖਿਕ ਪ੍ਰੋਗਰਾਮ ਬਣਾਇਆ, ਜੋ ਗਰਿੱਡ ਅਤੇ ਸੂਰਜੀ ਬਿਜਲੀ ਨਾਲ ਚੱਲਦੇ, ਹਾਈਡ੍ਰੋਜਨ ਭੰਡਾਰ ਵਾਲੇ ਇਲੈਕਟ੍ਰੋਲਾਈਜ਼ਰ ਦੀ ਯੋਜਨਾ ਇਸ ਤਰ੍ਹਾਂ ਬਣਾਉਂਦਾ ਹੈ ਕਿ ਰੋਜ਼ ਦੀ ਤੈਅ ਮੰਗ ਸਭ ਤੋਂ ਘੱਟ ਬਿਜਲੀ ਖ਼ਰਚ ਨਾਲ ਪੂਰੀ ਹੋਵੇ। ਪੰਜ ਸਰਲ ਥਾਵਾਂ ਹੱਲ ਕੀਤੀਆਂ: ਤਿੰਨ ਜਰਮਨੀ ਵਿੱਚ (P26 ਲਾਉਜ਼ਿਟਸ, P27 ਰੂਹਰ, P28 ਗੁਫ਼ਾ ਗਲਿਆਰਾ) ਅਤੇ ਦੋ ਇਟਲੀ ਵਿੱਚ (P29 ਦੱਖਣੀ ਸੂਰਜੀ, P30 ਉੱਤਰੀ ਹੱਬ)। ਸਾਰੀਆਂ ਪੰਜ GAMS 55 ਅਤੇ SciPy/HiGHS ਵਿੱਚ ਸਭ ਤੋਂ ਵਧੀਆ ਨਿਕਲੀਆਂ, ਟੀਚੇ ਦੇ ਮੁੱਲ ਰੋਜ਼ 0.05 EUR ਦੇ ਅੰਦਰ ਮਿਲਦੇ ਹਨ। ਬਿਜਲੀ ਦਾ ਖ਼ਰਚ 3.73 ਤੋਂ 6.51 EUR/kg H₂ ਤੱਕ ਹੈ। 3,000 ਹੱਲ ਹੋਏ ਹਾਲਾਤਾਂ ਤੇ ਸਿਖਾਈ ਘਣ ਰਿਜ ਰਿਗਰੈਸ਼ਨ ਰੱਖੇ ਡੇਟਾ ਉੱਤੇ R² = 0.996 ਨਾਲ ਖ਼ਰਚ ਦੁਹਰਾਉਂਦੀ ਹੈ (ਔਸਤ ਗ਼ਲਤੀ 0.07 EUR/kg)। ਸਾਰਾ ਇਨਪੁੱਟ ਬਣਾਉਟੀ ਅਤੇ ਉਦਾਹਰਨ ਲਈ ਹੈ; ਨਤੀਜੇ ਅਸਲੀ ਬਾਜ਼ਾਰ ਦੀ ਭਵਿੱਖਬਾਣੀ ਨਹੀਂ।"),
        "model": ("1. ਮਾਡਲ", ["ਫ਼ੈਸਲੇ ਦੇ ਮੁੱਲ: ਇਲੈਕਟ੍ਰੋਲਾਈਜ਼ਰ ਦੀ ਸ਼ਕਤੀ x(t) MW ਵਿੱਚ, 0 ਤੋਂ ਸਮਰੱਥਾ ਤੱਕ, ਅਤੇ ਭੰਡਾਰ ਦਾ ਪੱਧਰ s(t) kg ਵਿੱਚ, 0 ਤੋਂ ਭੰਡਾਰ ਦੇ ਆਕਾਰ ਤੱਕ, 24 ਘੰਟਿਆਂ ਲਈ।",
                               "ਟੀਚਾ: ਭਾਅ(t) × x(t) ਦਾ ਜੋੜ ਘੱਟੋ-ਘੱਟ ਕਰਨਾ, ਜਿੱਥੇ ਭਾਅ ਗਰਿੱਡ ਭਾਅ ਗੁਣਾ (ਇੱਕ ਮਨਫ਼ੀ ਉਸ ਘੰਟੇ ਦਾ ਸੂਰਜੀ ਹਿੱਸਾ) ਹੈ।",
                               "ਹਿਸਾਬ: s(t) = s(t−1) + 1000 / e × x(t) − d(t), ਜਿੱਥੇ e ਪ੍ਰਤੀ ਕਿਲੋ ਬਿਜਲੀ ਹੈ (ਸਟੈਕ ਅਤੇ ਦਬਾਅ) ਅਤੇ d(t) ਘੰਟੇ ਦੀ ਮੰਗ। ਦਿਨ ਦੇ ਅੰਤ ਵਿੱਚ ਭੰਡਾਰ ਸ਼ੁਰੂ ਜਿੰਨਾ ਘੱਟੋ-ਘੱਟ ਭਰਿਆ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ।",
                               "ਸ਼ਾਮਲ ਨਹੀਂ: ਅੰਸ਼ਕ ਲੋਡ ਦੀ ਕੁਸ਼ਲਤਾ, ਤੇਜ਼ੀ ਨਾਲ ਬਦਲਣ ਦੀਆਂ ਹੱਦਾਂ, ਘਿਸਾਈ, ਪੂੰਜੀ ਖ਼ਰਚ, ਪਾਣੀ ਅਤੇ ਗਰਿੱਡ ਫ਼ੀਸ। ਖ਼ਰਚ ਸਿਰਫ਼ ਬਿਜਲੀ ਦਾ ਹੈ।"]),
        "cases": ("2. ਹਾਲਾਤ (ਬਣਾਉਟੀ ਇਨਪੁੱਟ)", "ਭਾਅ ਦੇ ਪ੍ਰੋਫ਼ਾਈਲ ਦਿਨ ਦੇ ਸਾਈਨ-ਆਕਾਰ ਹਨ, ਥਾਂ ਅਨੁਸਾਰ 95 ਤੋਂ 135 EUR/MWh ਦੀ ਔਸਤ ਦੁਆਲੇ ਰੌਲੇ ਨਾਲ। ਇਹ SMARD, Bundesnetzagentur ਜਾਂ Terna ਦਾ ਡੇਟਾ ਨਹੀਂ ਹੈ।"),
        "res": ("3. ਨਤੀਜੇ", "GAMS 55 ਨੇ ਪੰਜਾਂ ਲਈ Optimal ਦਿੱਤਾ; ਇਸ ਦੇ ਟੀਚੇ ਦੇ ਮੁੱਲ ਇਨਪੁੱਟ ਫ਼ਾਈਲਾਂ ਦੇ ਗੋਲ ਕਰਨ ਦੇ ਅੰਦਰ HiGHS ਨਾਲ ਮਿਲਦੇ ਹਨ (P26: 57,236.17 ਬਨਾਮ 57,236.13 EUR)। ਦੱਖਣੀ ਇਟਲੀ ਸਭ ਤੋਂ ਸਸਤੀ ਹੈ ਕਿਉਂਕਿ ਮੰਨਿਆ 70 % ਸੂਰਜੀ ਹਿੱਸਾ ਦੁਪਹਿਰ ਦਾ ਭਾਅ ਘਟਾਉਂਦਾ ਹੈ। ਉੱਤਰੀ ਹੱਬ ਸਭ ਤੋਂ ਮਹਿੰਗਾ ਹੈ, ਕਿਉਂਕਿ ਔਸਤ ਭਾਅ ਵੱਧ ਅਤੇ ਸੂਰਜੀ ਹਿੱਸਾ ਘੱਟ ਹੈ।"),
        "reg": ("4. ਬਦਲਵੀਂ ਰਿਗਰੈਸ਼ਨ", "3,000 ਬੇਤਰਤੀਬੇ ਹਾਲਾਤ (ਔਸਤ ਭਾਅ 70 ਤੋਂ 150, ਦਿਨ ਦਾ ਉਤਾਰ-ਚੜ੍ਹਾਅ 10 ਤੋਂ 60, ਸੂਰਜੀ ਸਿਖਰ 0 ਤੋਂ 0.8, ਸਮਰੱਥਾ 25 ਤੋਂ 80 MW, 50 ਤੋਂ 60 kWh/kg, ਭੰਡਾਰ 2 ਤੋਂ 20 t, ਮੰਗ 8 ਤੋਂ 24 t ਰੋਜ਼) ਹੱਲ ਕੀਤੇ ਅਤੇ 75 ਤੇ 25 ਵਿੱਚ ਵੰਡੇ। ਗਰੇਡੀਐਂਟ ਬੂਸਟਿੰਗ ਔਸਤ ਭਾਅ (0.50), ਸੂਰਜੀ ਸਿਖਰ (0.19) ਅਤੇ ਮੰਗ (0.13) ਨੂੰ ਸਭ ਤੋਂ ਉੱਪਰ ਰੱਖਦੀ ਹੈ। ਉੱਚਾ R² ਉਮੀਦ ਮੁਤਾਬਕ ਹੈ: ਖ਼ਰਚ ਇਨ੍ਹਾਂ ਇਨਪੁੱਟਾਂ ਦਾ ਸੁਚਾਰੂ ਫੰਕਸ਼ਨ ਹੈ। ਇਹ ਇਸ ਮਾਡਲ ਦੀ ਸਹੀ ਨਕਲ ਦਿਖਾਉਂਦਾ ਹੈ, ਇਹ ਨਹੀਂ ਕਿ ਮਾਡਲ ਅਸਲੀਅਤ ਨਾਲ ਮੇਲ ਖਾਂਦਾ ਹੈ। ਅੰਕ ਮਾਪੇ ਅਨੁਸਾਰ ਹਨ, ਟੈਸਟ ਡੇਟਾ ਉੱਤੇ ਕੋਈ ਸੁਧਾਰ ਨਹੀਂ ਕੀਤਾ।"),
        "soft": ("5. ਸਾਫ਼ਟਵੇਅਰ ਅਤੇ ਮਾਹੌਲ", "GAMS 55 (ਰੇਖਿਕ ਪ੍ਰੋਗਰਾਮ), Python 3.14 ਨਾਲ SciPy 1.18 (HiGHS), scikit-learn 1.9 ਅਤੇ Matplotlib (ਰਿਗਰੈਸ਼ਨ ਅਤੇ ਤਸਵੀਰਾਂ), Playwright 1.66 ਨਾਲ Chromium (ਪੰਨੇ ਦੀ ਝਲਕ)। Apple M2 MacBook, macOS 27.3.1, ਬਿਜਲੀ ਨਾਲ ਜੁੜਿਆ। MATLAB R2026b ਨੇ ਸਿਰਫ਼ ODE ਭੰਡਾਰ ਜਾਂਚ ਚਲਾਈ (ਅੰਤਿਮ ਭੰਡਾਰ 795.2 MWh); Optimization Toolbox ਲੱਗੀ ਨਹੀਂ, ਇਸ ਲਈ ਕੋਈ LP ਨਤੀਜਾ MATLAB ਤੋਂ ਨਹੀਂ।"),
        "lim": ("6. ਹੱਦਾਂ ਅਤੇ ਅਗਲੇ ਕਦਮ", "ਬਣਾਉਟੀ ਭਾਅ, ਇੱਕ ਦਿਨ, ਸਿਰਫ਼ ਬਿਜਲੀ ਦਾ ਖ਼ਰਚ ਅਤੇ ਇੱਕ ਮਾਡਲ ਢਾਂਚਾ। ਅਗਲੇ ਕਦਮ: ਹਵਾਲੇ ਸਮੇਤ ਖੁੱਲ੍ਹੇ ਲਾਇਸੰਸ ਵਾਲਾ ਭਾਅ ਡੇਟਾ, ਅੰਸ਼ਕ ਲੋਡ ਦੀ ਕੁਸ਼ਲਤਾ, ਘਿਸਾਈ ਅਤੇ ਪੂੰਜੀ ਖ਼ਰਚ, ਅਤੇ ਕਈ ਦਿਨਾਂ ਦੇ ਭੰਡਾਰ ਚੱਕਰ।"),
        "lic": ("ਡੇਟਾ ਅਤੇ ਲਾਇਸੰਸ", "ਆਪਣਾ ਕੋਡ ਅਤੇ ਲਿਖਤ: MIT। ਹੋਰਨਾਂ ਦਾ ਡੇਟਾ ਨਹੀਂ ਵਰਤਿਆ। ਜੇ ਬਾਅਦ ਵਿੱਚ SMARD.de, Bundesnetzagentur ਦਾ ਡੇਟਾ ਜੋੜਿਆ ਗਿਆ, ਤਾਂ ਉਸ ਨਾਲ CC BY 4.0 ਦਾ ਹਵਾਲਾ ਹੋਵੇਗਾ। ਹੋਰਨਾਂ ਦੇ ਕੰਮ ਉੱਤੇ ਕੋਈ ਮਾਲਕੀ ਦਾ ਦਾਅਵਾ ਨਹੀਂ।"),
        "cols": ["ਥਾਂ", "ਸਮਰੱਥਾ (MW)", "kWh/kg", "ਭੰਡਾਰ (kg)", "ਮੰਗ (kg/ਦਿਨ)", "ਸੂਰਜੀ ਹਿੱਸਾ, ਸਿਖਰ"], "rc": ["ਥਾਂ", "ਬਿਜਲੀ ਦਾ ਖ਼ਰਚ (EUR/kg)", "ਪੂਰੇ ਲੋਡ ਦੇ ਘੰਟੇ ਰੋਜ਼"],
    },
}

SK = {
    "en": ("Skills, from the public GitHub account", "Counted on 16 public repositories of github.com/errajat060 with the GitHub language list. This is a list of what the code contains, not a rating of skill level.",
           ["GAMS: in 13 of 16 repositories", "MATLAB: in 12 of 16", "Python: in all 16", "TeX (papers): in 5", "Jupyter Notebook: in 3", "HTML and JavaScript: in this repository, for the website"],
           "Tools run for P26 to P30", "GAMS 55, Python 3.14 with SciPy 1.18 (HiGHS), scikit-learn 1.9 and Matplotlib, MATLAB R2026b (ODE check only), Playwright 1.66 with Chromium, Git and the GitHub CLI.",
           "Installed, and PyPSA used once", "PyPSA 1.4.0 with HiGHS was used for one cross-check of P26 (57,236.13 EUR, GAMS 57,236.17 EUR). Pyomo, oemof.solph, pandapower, CoolProp, Cantera and CVXPY are installed in a separate virtual environment, but no script has run them, so they are not listed as used."),
    "de": ("Fähigkeiten, aus dem öffentlichen GitHub-Konto", "Gezählt in 16 öffentlichen Repositories von github.com/errajat060 mit der GitHub-Sprachliste. Das ist eine Liste dessen, was der Code enthält, keine Bewertung eines Kenntnisstands.",
           ["GAMS: in 13 von 16 Repositories", "MATLAB: in 12 von 16", "Python: in allen 16", "TeX (Papers): in 5", "Jupyter Notebook: in 3", "HTML und JavaScript: in diesem Repository, für die Website"],
           "Für P26 bis P30 ausgeführte Werkzeuge", "GAMS 55, Python 3.14 mit SciPy 1.18 (HiGHS), scikit-learn 1.9 und Matplotlib, MATLAB R2026b (nur ODE-Prüfung), Playwright 1.66 mit Chromium, Git und die GitHub-CLI.",
           "Installiert, PyPSA einmal verwendet", "PyPSA 1.4.0 mit HiGHS wurde für eine Gegenprüfung von P26 verwendet (57.236,13 EUR, GAMS 57.236,17 EUR). Pyomo, oemof.solph, pandapower, CoolProp, Cantera und CVXPY sind in einer getrennten virtuellen Umgebung installiert, aber kein Skript hat sie ausgeführt; daher sind sie nicht als verwendet aufgeführt."),
    "it": ("Competenze, dall’account GitHub pubblico", "Conteggiate su 16 repository pubblici di github.com/errajat060 con l’elenco dei linguaggi di GitHub. È un elenco di ciò che contiene il codice, non una valutazione del livello.",
           ["GAMS: in 13 repository su 16", "MATLAB: in 12 su 16", "Python: in tutti e 16", "TeX (articoli): in 5", "Jupyter Notebook: in 3", "HTML e JavaScript: in questo repository, per il sito"],
           "Strumenti eseguiti per P26–P30", "GAMS 55, Python 3.14 con SciPy 1.18 (HiGHS), scikit-learn 1.9 e Matplotlib, MATLAB R2026b (solo verifica ODE), Playwright 1.66 con Chromium, Git e la GitHub CLI.",
           "Installati, PyPSA usato una volta", "PyPSA 1.4.0 con HiGHS è stato usato per un controllo incrociato di P26 (57.236,13 EUR, GAMS 57.236,17 EUR). Pyomo, oemof.solph, pandapower, CoolProp, Cantera e CVXPY sono installati in un ambiente virtuale separato, ma nessuno script li ha eseguiti, quindi non sono elencati come usati."),
    "pa": ("ਹੁਨਰ, ਜਨਤਕ GitHub ਖਾਤੇ ਤੋਂ", "github.com/errajat060 ਦੇ 16 ਜਨਤਕ ਰਿਪੋਜ਼ਿਟਰੀਆਂ ਵਿੱਚ GitHub ਦੀ ਭਾਸ਼ਾ ਸੂਚੀ ਨਾਲ ਗਿਣਿਆ। ਇਹ ਕੋਡ ਵਿੱਚ ਕੀ ਹੈ ਉਸ ਦੀ ਸੂਚੀ ਹੈ, ਹੁਨਰ ਦੇ ਪੱਧਰ ਦੀ ਦਰਜਾਬੰਦੀ ਨਹੀਂ।",
           ["GAMS: 16 ਵਿੱਚੋਂ 13 ਰਿਪੋਜ਼ਿਟਰੀਆਂ ਵਿੱਚ", "MATLAB: 16 ਵਿੱਚੋਂ 12 ਵਿੱਚ", "Python: ਸਾਰੀਆਂ 16 ਵਿੱਚ", "TeX (ਪੇਪਰ): 5 ਵਿੱਚ", "Jupyter Notebook: 3 ਵਿੱਚ", "HTML ਅਤੇ JavaScript: ਇਸ ਰਿਪੋਜ਼ਿਟਰੀ ਵਿੱਚ, ਵੈੱਬਸਾਈਟ ਲਈ"],
           "P26 ਤੋਂ P30 ਲਈ ਚਲਾਏ ਗਏ ਸੰਦ", "GAMS 55, Python 3.14 ਨਾਲ SciPy 1.18 (HiGHS), scikit-learn 1.9 ਅਤੇ Matplotlib, MATLAB R2026b (ਸਿਰਫ਼ ODE ਜਾਂਚ), Playwright 1.66 ਨਾਲ Chromium, Git ਅਤੇ GitHub CLI।",
           "ਲੱਗੇ ਹੋਏ, PyPSA ਇੱਕ ਵਾਰ ਵਰਤਿਆ", "PyPSA 1.4.0 ਨਾਲ HiGHS P26 ਦੀ ਇੱਕ ਦੂਜੀ ਜਾਂਚ ਲਈ ਵਰਤਿਆ ਗਿਆ (57,236.13 EUR, GAMS 57,236.17 EUR)। Pyomo, oemof.solph, pandapower, CoolProp, Cantera ਅਤੇ CVXPY ਵੱਖਰੇ ਵਰਚੁਅਲ ਮਾਹੌਲ ਵਿੱਚ ਲੱਗੇ ਹੋਏ ਹਨ, ਪਰ ਕਿਸੇ ਸਕ੍ਰਿਪਟ ਨੇ ਇਹਨਾਂ ਨੂੰ ਨਹੀਂ ਚਲਾਇਆ, ਇਸ ਲਈ ਇਹ ਵਰਤੇ ਹੋਏ ਵਜੋਂ ਨਹੀਂ ਲਿਖੇ।"),
}


def skills_block(code):
    h, n, items, h2, run, h3, inst = SK[code]
    li = "".join(f"<li>{html.escape(x)}</li>" for x in items)
    return (f'<h3>{html.escape(h)}</h3><p>{html.escape(n)}</p><ul class="bt-l">{li}</ul>'
            f'<h3>{html.escape(h2)}</h3><p>{html.escape(run)}</p><h3>{html.escape(h3)}</h3><p>{html.escape(inst)}</p>')


STYLE = ("<style>.bt{width:100%;border-collapse:collapse;margin-top:16px;font-size:16px}.bt th,.bt td{text-align:left;padding:10px 12px 10px 0;border-top:1px solid #CBD5E1;vertical-align:top}"
         ".bt td.n{font-variant-numeric:tabular-nums;white-space:nowrap}.bt-w{overflow-x:auto}.bt-f{margin:20px 0 0}.bt-f img{display:block;max-width:100%;height:auto;border:1px solid #CBD5E1;border-radius:10px;background:#fff}"
         ".bt-f figcaption,.bt-s{font-size:15px;color:#475569;margin-top:8px}.bt-b{display:inline-block;font-size:14px;font-weight:600;padding:2px 10px;border-radius:12px;border:1px solid #64748B;margin:0 8px 6px 0}"
         ".bt-p a{font-weight:600}.bt-p{margin:10px 0 0}.bt-d{margin-top:22px}.bt-d summary{cursor:pointer;font-weight:650}.bt-sec h3,.bt-d h3{margin:28px 0 0;font-size:21px;letter-spacing:-.02em}.bt-l{list-style:disc;padding-left:22px;margin-top:10px;max-width:46em}"
         ".bt-sec{max-width:46em}.bt-sec p{margin-top:10px}.bt svg{max-width:100%;height:auto}</style>")
e = html.escape


def url(slug, code, base):
    """Address of a page. base is the relative path from the calling page to the docs folder."""
    return f"{base}{slug}/" + ("" if code == "en" else code + "/")


def table(head, rows, cls="bt"):
    th = "".join(f"<th scope=\"col\">{e(h)}</th>" for h in head)
    body = "".join("<tr>" + "".join(f"<{'th scope=\"row\"' if i == 0 else 'td class=\"n\"'}>{e(str(c))}</{'th' if i == 0 else 'td'}>" for i, c in enumerate(r)) + "</tr>" for r in rows)
    return f'<div class="bt-w"><table class="{cls}"><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def figure(name, alt, caption, base):
    return f'<figure class="bt-f"><img src="{base}figures/{name}" width="1100" alt="{e(alt)}" loading="lazy"><figcaption>{e(caption)}</figcaption></figure>'


COUNTS = {}  # filled by build.py from the project data before any page is written

PROGRESS = {
    "en": ("Progress", "{total} projects and questions in all, {new} new in this batch, {pages} projects with their own page in four languages, {cases} case studies of other companies."),
    "de": ("Fortschritt", "Insgesamt {total} Projekte und Fragen, {new} neu in diesem Paket, {pages} Projekte mit eigener Seite in vier Sprachen, {cases} Fallstudien anderer Unternehmen."),
    "it": ("Avanzamento", "In tutto {total} progetti e domande, {new} nuovi in questo gruppo, {pages} progetti con una pagina propria in quattro lingue, {cases} casi di studio di altre aziende."),
    "pa": ("ਤਰੱਕੀ", "ਕੁੱਲ {total} ਪ੍ਰੋਜੈਕਟ ਤੇ ਸਵਾਲ, ਇਸ ਸਮੂਹ ’ਚ {new} ਨਵੇਂ, ਚਾਰ ਭਾਸ਼ਾਵਾਂ ’ਚ {pages} ਪ੍ਰੋਜੈਕਟਾਂ ਦਾ ਆਪਣਾ ਪੰਨਾ, {cases} ਹੋਰ ਕੰਪਨੀਆਂ ਦੇ ਕੇਸ ਅਧਿਐਨ।"),
}


def progress(code):
    h, line = PROGRESS[code]
    return f'<h3>{e(h)}</h3><p class="bt-p"><span class="bt-b">{e(line.format(**COUNTS))}</span></p>' if COUNTS else ""


def overview(code, base):  # base is '' only on the English home page
    """The block on the home page and on the short pages. base is the path to docs/ from the page."""
    t = T[code]
    rows = [(f'{i} {t["names"][i]}', num(RESULTS[i]["eur_per_kg_power"], code), num(RESULTS[i]["full_load_h"], code, 1)) for i in IDS]
    head = [t["site"], t["cost"], t["flh"]]
    links = "".join(f'<li><a href="{url(SLUG[i], code, base)}">{e(i)} {e(t["names"][i])}</a>: {e(t["what"][i])}</li>' for i in IDS)
    sw = "".join(f"<li><b>{e(a)}:</b> {e(b)}</li>" for a, b in t["sw"])
    regs = [(t["regM"][k], num(v["test_r2"], code, 3), num(v["test_mae_eur_per_kg"], code, 3)) for k, v in REGRESSION["models"].items()]
    return (f'<section class="{"wrap " if base == "" else ""}bt-sec" id="batch" lang="{code}">{STYLE}<h2>{e(t["h"])}</h2><p>{e(t["sub"])}. {e(t["intro"])}</p>{progress(code)}'
            f'<p class="bt-p"><span class="bt-b">{e(t["syn"])}</span><span class="bt-b">{e(t["wp"])}</span></p>'
            + table(head, rows) + f'<p class="bt-s">{e(t["unit"])} {e(t["syn"])}</p>'
            + figure("p26_p30_benchmarks.png", t["fig1"], t["fig1"] + " " + t["syn"], base)
            + f'<ul class="bt-l">{links}</ul>'
            + f'<h3>{e(t["regH"])}</h3><p>{e(t["regT"])}</p>' + table(t["reg"], regs) + f'<p class="bt-s">{e(t["regN"])}</p>'
            + figure("p26_p30_regression.png", t["figR"], t["figR"] + " " + t["syn"], base)
            + f'<h3>{e(t["swH"])}</h3><p>{e(t["swT"])}</p><ul class="bt-l">{sw}</ul>'
            + f'<h3>{e(t["macH"])}</h3><p>{e(t["mac"])}</p>' + skills_block(code) + f'<h3>{e(t["licH"])}</h3><p>{e(t["lic"])}</p>'
            + f'<h3>{e(t["ppH"])}</h3><p>{e(t["ppT"])}</p><p class="bt-p"><a href="{url(PAPER, code, base)}">{e(t["read"])}</a> · <a href="{GITSRC}">{e(t["src"])}</a></p></section>')


def step_svg(x, cap, t):
    w, h, l, b = 560, 200, 44, 28
    pts = []
    for k, v in enumerate(x):
        xa, xb = l + k * (w - l) / 24, l + (k + 1) * (w - l) / 24
        y = h - b - v / cap * (h - b - 12)
        pts.append(f"{xa:.1f},{y:.1f} {xb:.1f},{y:.1f}")
    ticks = "".join(f'<text x="{l + k * (w - l) / 24:.1f}" y="{h - 8}" font-size="11" fill="#475569" text-anchor="middle">{k}</text>' for k in range(0, 24, 6))
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{e(t["disp"])}"><path d="M{l} {h - b}H{w}M{l} 12V{h - b}" stroke="#94A3B8" fill="none"/>'
            f'<polyline points="{" ".join(pts)}" fill="none" stroke="#0F766E" stroke-width="2.4"/><text x="{l - 6}" y="20" font-size="11" fill="#475569" text-anchor="end">{cap}</text>'
            f'<text x="{l - 6}" y="{h - b}" font-size="11" fill="#475569" text-anchor="end">0</text>{ticks}<text x="{w}" y="{h - 8}" font-size="11" fill="#475569" text-anchor="end">{e(t["hour"])}</text></svg>')


def project_main(i, code, base):
    t, c, r = T[code], INPUTS[i], RESULTS[i]
    vals = [c["cap"], c["kwh"], c["smax"] / 1000, c["demand"] / 1000, c["s0"] / 1000, GAMS[i], r["cost_eur"], r["eur_per_kg_power"], r["full_load_h"], PV[i]]
    dec = [0, 0, 1, 1, 1, 2, 2, 2, 1, 2]
    fmt = lambda k: f"{num(vals[k], code, dec[k])} {t['u'][k]}".strip()
    ins = table([t["in"], ""], [(t["rows"][k], fmt(k)) for k in (0, 1, 2, 3, 4, 9)])
    out = table([t["out"], ""], [(t["rows"][k], fmt(k)) for k in (5, 6, 7, 8)])
    nav = "".join(f'<li><a href="{url(SLUG[j], code, base)}">{e(j)} {e(t["names"][j])}</a></li>' for j in IDS if j != i)
    return (f'{STYLE}<div class="w bt-sec"><h1>{e(i)} {e(t["names"][i])}</h1><p class="lead">{e(t["what"][i])} {e(t["country"][c["region"]])}.</p>'
            f'<p class="bt-p"><span class="bt-b">{e(t["syn"])}</span><span class="bt-b">{e(t["wp"])}</span></p>'
            f'<div class="go"><a href="{url(PAPER, code, base)}">{e(t["read"])}</a><a href="{base if code == "en" else base}#batch">{e(t["over"])}</a><a href="{base}">{e(t["home"])}</a></div>'
            f'{ins}{out}<p class="bt-s">{e(t["unit"])}</p><h3>{e(t["disp"])}</h3>{step_svg(r["x"], c["cap"], t)}<p class="bt-s">{e(t["syn"])}</p>'
            f'<h3>{e(t["tools"])}</h3><p>{e(t["toolsT"])}</p><h3>{e(t["macH"])}</h3><p>{e(t["mac"])}</p><h3>{e(t["licH"])}</h3><p>{e(t["lic"])}</p>'
            f'<h3>{e(t["others"])}</h3><ul class="bt-l">{nav}</ul><p class="bt-p"><a href="{GITSRC}">{e(t["src"])}</a></p></div>')


def paper_main(code, base):
    t, p = T[code], PAPER_TXT[code]
    sec = lambda k: f"<h3>{e(p[k][0])}</h3><p>{e(p[k][1])}</p>"
    cases = table(p["cols"], [(f'{i} {T[code]["names"][i]}', INPUTS[i]["cap"], INPUTS[i]["kwh"], num(INPUTS[i]["smax"], code, 0), num(INPUTS[i]["demand"], code, 0), num(PV[i], code)) for i in IDS])
    res = table(p["rc"], [(f'{i} {T[code]["names"][i]}', num(RESULTS[i]["eur_per_kg_power"], code), num(RESULTS[i]["full_load_h"], code, 1)) for i in IDS])
    regs = table(t["reg"], [(t["regM"][k], num(v["test_r2"], code, 3), num(v["test_mae_eur_per_kg"], code, 3)) for k, v in REGRESSION["models"].items()])
    model = "".join(f"<li>{e(x)}</li>" for x in p["model"][1])
    return (f'{STYLE}<div class="w bt-sec"><h1>{e(p["title"])}</h1><p class="who">{e(p["meta"])}</p><p class="bt-p"><span class="bt-b">{e(t["wp"])}</span><span class="bt-b">{e(t["syn"])}</span></p>'
            f'<div class="go"><a href="{base}#batch">{e(t["over"])}</a><a href="{GITSRC}paper.md">{e(t["src"])}</a></div>'
            f'{sec("abs")}<h3>{e(p["model"][0])}</h3><ul class="bt-l">{model}</ul>{sec("cases")}{cases}{sec("res")}{res}{figure("p26_p30_benchmarks.png", t["fig1"], t["fig1"] + " " + t["syn"], base)}'
            f'{sec("reg")}{regs}{figure("p26_p30_regression.png", t["figR"], t["figR"] + " " + t["syn"], base)}{sec("soft")}{sec("lim")}{sec("lic")}</div>')


def alternates(slug):
    return "".join(f'<link rel="alternate" hreflang="{c}" href="{WEB}{url(slug, c, "")}">' for c in CODES) + f'<link rel="alternate" hreflang="x-default" href="{WEB}{url(slug, "en", "")}">'


def switch_for(slug, current):
    """Language switcher of a new page: the same page in the other languages."""
    base = "../" if current == "en" else "../../"
    names = (("en", "English"), ("de", "Deutsch"), ("it", "Italiano"), ("pa", "ਪੰਜਾਬੀ"))
    return "".join(f'<a href="{url(slug, c, base)}" lang="{c}" hreflang="{c}"{" aria-current=page" if c == current else ""}>{n}</a>' for c, n in names)


def pages():
    """(slug, language, title, description, main builder) for every new page."""
    out = []
    for c in CODES:
        t = T[c]
        for i in IDS:
            out.append((SLUG[i], c, f'{i} {t["names"][i]}', f'{t["what"][i]} {t["syn"]}', lambda code, base, i=i: project_main(i, code, base)))
        out.append((PAPER, c, PAPER_TXT[c]["title"], t["ppT"], paper_main))
    return out


def all_paths():
    return [url(slug, c, "") for slug, c, *_ in pages()]


def readme_section(code):
    """The same content as a Markdown section for README.md, README.de.md, README.it.md and README.pa.md."""
    t = T[code]
    sk = SK[code]
    rows = "\n".join(f'- [{i} {t["names"][i]}]({WEB}{url(SLUG[i], code, "")}): {num(RESULTS[i]["eur_per_kg_power"], code)} {t["u"][7]}, {num(RESULTS[i]["full_load_h"], code, 1)} h' for i in IDS)
    sw = "\n".join(f"- **{a}:** {b}" for a, b in t["sw"])
    regs = "\n".join(f'- {t["regM"][k]}: R² {num(v["test_r2"], code, 3)}' for k, v in REGRESSION["models"].items())
    return (f'## {t["h"]}\n\n{t["sub"]}. {t["intro"]} {t["syn"]}\n\n{rows}\n\n[{t["read"]}]({WEB}{url(PAPER, code, "")}) · [{t["src"]}](studies/p26-p30)\n\n'
            f'### {t["regH"]}\n\n{regs}\n\n### {t["swH"]}\n\n{sw}\n\n### {t["macH"]}\n\n{t["mac"]}\n\n'
            f'### {sk[0]}\n\n{sk[1]}\n\n' + "\n".join(f"- {x}" for x in sk[2]) + f'\n\n{sk[3]}: {sk[4]}\n\n{sk[5]}: {sk[6]}\n\n### {t["licH"]}\n\n{t["lic"]}\n\n')
