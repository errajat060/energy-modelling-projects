"""The page where visitors enter the data of their own electrolyzer plant. The calculation runs in plant.js, in the browser.

It is the model annual_offtake of electrolyzer-day-ahead-market-2025; tests/test_plant.py compares both.
"""

import csv
import html
import json
from pathlib import Path

HERE = Path(__file__).parent
SLUG = "plant"
CODES = ("en", "de", "it", "pa")
REPO = "https://github.com/errajat060/electrolyzer-day-ahead-market-2025"
LINKEDIN = "https://www.linkedin.com/in/rajat-k-914028201/"
e = html.escape
# id, unit key, smallest, largest, step, start value, group
FIELDS = [
    ("mw", 0.01, 2000, "any", 1, 0), ("kwh", 40, 90, "any", 53.6, 0), ("h", 1000, 8760, "any", 4000, 0),
    ("fix", 0, 1000, "any", 60, 1), ("fee", 0, 300, "any", 0, 1),
    ("capex", 50, 10000, "any", 1886, 2), ("fom", 0, 20, "any", 4, 2), ("rate", 0, 25, "any", 7, 2), ("life", 1, 50, "any", 25, 2),
]
UNITS = {"mw": "MW", "kwh": "kWh/kg", "h": "h", "fix": "EUR/MWh", "fee": "EUR/MWh", "capex": "EUR/kW", "fom": "%", "rate": "%", "life": ""}
EXAMPLES = [{}, {"src": "f", "fix": 60}, {"fee": 30}]

T = {
    "en": {
        "again": "Opened with the market price. Choose your price file again to get the saved result.",
        "foot": "Original code: MIT licence. Student model, not peer reviewed.",
        "title": "Calculate your own hydrogen plant",
        "desc": "Enter the size, power price and investment of an electrolyzer and see the cost of hydrogen, the best running hours and the output of every month. Runs in your browser.",
        "h1": "Your plant, your numbers",
        "lead": "Enter the data of an electrolyzer. You see at once what the hydrogen costs, how many hours it should run and what it makes in every month.",
        "private": "The calculation runs in your browser. Your data is not sent to anybody.",
        "start": "Start with an example", "ex": ["Values of my study", "Fixed power price", "With grid fees"],
        "groups": ["The plant", "Electricity", "Investment"],
        "f": {"mw": "Size of the electrolyzer", "kwh": "Electricity per kg at full load", "h": "Running time at full load per year", "fix": "Price of your contract", "fee": "Grid fees and taxes on top",
              "capex": "Investment for the plant", "fom": "Upkeep per year, share of the investment", "rate": "Interest rate", "life": "Lifetime"},
        "years": "years", "slide": "Running time, slider",
        "srcs": "Where the price comes from", "src": {"m": "German market price, every hour of 2025", "f": "One fixed price", "o": "My own price file"},
        "file": "Choose a CSV file", "fileh": "One price in EUR/MWh per line, 8,760 lines for a year. With several columns, the last one counts. The file stays on your device.",
        "res": "Result", "unit": "EUR per kg of hydrogen", "parts": {"power": "Electricity", "fee": "Grid fees and taxes", "plant": "Plant and upkeep"},
        "out": {"kg": "Hydrogen per year", "h": "Hours in operation", "mwh": "Electricity per year", "paid": "Average price paid, without fees", "year": "Cost per year", "water": "Pure water per year, at least"},
        "use": "Use the best running time",
        "better": "The lowest cost is at {h} hours: {c} EUR/kg, which is {d} less.", "isbest": "This is the best running time for this plant.",
        "curve": "How long should the plant run?", "curvep": "Short: the plant costs too much per kg. Long: it also runs when power is expensive. Point at the line to read it and tap it to use that value.",
        "axis": "EUR per kg against hours at full load", "curvea": "Cost of hydrogen for each running time. Arrow keys read the line, Enter uses the value.", "k": ["your plant", "lowest cost"],
        "at": "{h} hours: {c} EUR/kg",
        "month": "Hydrogen in every month", "monthp": "In tonnes. The plant picks the cheapest hours of the year.", "flat": "With one fixed price all hours cost the same, so the model starts on 1 January and fills the year from there. The split over the months has no meaning in this case.",
        "save": "Save this plant", "link": "Copy link", "copy": "Copy summary", "csv": "Hourly plan as CSV", "print": "Print or PDF", "acts": "Keep and share",
        "cmp": "Compare your plants", "cmpp": "Up to four plants, saved only in this browser.", "cols": ["EUR per kg", "Tonnes per year", "Hours at full load"], "plant": "Plant", "now": "Now in the form", "open": "Open", "del": "Delete",
        "ask": "Would you like to go further?", "askp": "A real site has more: a tank, heat, fixed customers, own wind or solar power. Copy the summary and tell me about your plant on LinkedIn.", "send": "Copy summary and open LinkedIn",
        "how": "How it calculates", "howl": [
            "The plant buys power in the cheapest hours until the yearly amount is reached. At half load it needs about 10 % less power per kg than at full load.",
            "Investment is spread over the lifetime with the interest rate. Upkeep comes on top.",
            "It is the same calculation as in my study of the German power market 2025, and tests compare both.",
            "Left out: storage, start-up losses, ageing, compression, water costs, and the sale of oxygen or heat. The model knows all prices of the year in advance, so a real plant pays a little more.",
            "The start values for investment, upkeep and lifetime are from public technology data for 2030. The interest rate is my assumption. The fixed price and the grid fees in the examples are round numbers, not offers."],
        "note": "This is a student model for a first look. It is not a quote, a plant design or investment advice.", "code": "See the study and the code",
        "prices": "Prices: Bundesnetzagentur",
        "range": "Please enter a number from {a} to {b}.", "bad": "One value is missing or out of range. The result shows the last valid plant.",
        "filled": "Example filled in.", "set": "Running time set.", "saved": "Plant saved.", "nosave": "This browser does not allow saving.", "full": "Four plants are saved. Delete one first.", "opened": "{n} opened.", "gone": "{n} deleted.",
        "linked": "Link copied. It contains your numbers.", "linkown": "Link copied. Your price file is not part of it; the link uses the market price.", "copied": "Summary copied.", "nocopy": "Copying did not work in this browser.", "filed": "{n} saved.",
        "big": "This file is too large. 5 MB is the limit.", "count": "The file has {n} prices. A full year needs 8,760, or 8,784 in a leap year.", "fileok": "{f}: {n} prices in use.",
        "sum": "My hydrogen plant", "price": "Power price", "mail": "Calculated with a student model:",
        "band": "Have a plant in mind?", "bandp": "Enter its size, power price and investment. You see the cost of the hydrogen and the best running time at once.", "go": "Calculate your plant", "nav": "Calculate your plant",
    },
    "de": {
        "again": "Mit dem Börsenpreis geöffnet. Wählen Sie Ihre Preisdatei erneut aus, um das gespeicherte Ergebnis zu sehen.",
        "foot": "Eigener Code: MIT-Lizenz. Studentisches Modell, nicht von Fachleuten begutachtet.",
        "title": "Die eigene Wasserstoffanlage berechnen",
        "desc": "Größe, Strompreis und Investition eines Elektrolyseurs eingeben und sehen, was der Wasserstoff kostet, wie lange die Anlage laufen sollte und was sie jeden Monat erzeugt. Läuft im Browser.",
        "h1": "Ihre Anlage, Ihre Zahlen",
        "lead": "Geben Sie die Daten eines Elektrolyseurs ein. Sie sehen sofort, was der Wasserstoff kostet, wie viele Stunden die Anlage laufen sollte und was sie in jedem Monat erzeugt.",
        "private": "Gerechnet wird in Ihrem Browser. Ihre Daten werden an niemanden gesendet.",
        "start": "Mit einem Beispiel beginnen", "ex": ["Werte meiner Studie", "Fester Strompreis", "Mit Netzentgelten"],
        "groups": ["Die Anlage", "Strom", "Investition"],
        "f": {"mw": "Größe des Elektrolyseurs", "kwh": "Strom pro kg bei Volllast", "h": "Volllaststunden pro Jahr", "fix": "Preis Ihres Vertrags", "fee": "Netzentgelte und Steuern zusätzlich",
              "capex": "Investition für die Anlage", "fom": "Wartung pro Jahr, Anteil der Investition", "rate": "Zinssatz", "life": "Lebensdauer"},
        "years": "Jahre", "slide": "Volllaststunden, Schieberegler",
        "srcs": "Woher der Preis kommt", "src": {"m": "Deutscher Börsenpreis, jede Stunde 2025", "f": "Ein fester Preis", "o": "Eigene Preisdatei"},
        "file": "CSV-Datei auswählen", "fileh": "Ein Preis in EUR/MWh pro Zeile, 8.760 Zeilen für ein Jahr. Bei mehreren Spalten zählt die letzte. Die Datei bleibt auf Ihrem Gerät.",
        "res": "Ergebnis", "unit": "EUR pro kg Wasserstoff", "parts": {"power": "Strom", "fee": "Netzentgelte und Steuern", "plant": "Anlage und Wartung"},
        "out": {"kg": "Wasserstoff pro Jahr", "h": "Stunden in Betrieb", "mwh": "Strom pro Jahr", "paid": "Gezahlter Strompreis im Mittel, ohne Entgelte", "year": "Kosten pro Jahr", "water": "Reines Wasser pro Jahr, mindestens"},
        "use": "Beste Laufzeit übernehmen",
        "better": "Am günstigsten sind {h} Stunden: {c} EUR/kg, also {d} weniger.", "isbest": "Das ist die beste Laufzeit für diese Anlage.",
        "curve": "Wie lange sollte die Anlage laufen?", "curvep": "Zu kurz: Die Anlage kostet zu viel pro kg. Zu lang: Sie läuft auch bei teurem Strom. Zeigen Sie auf die Linie, um sie abzulesen, und tippen Sie, um den Wert zu übernehmen.",
        "axis": "EUR pro kg über den Volllaststunden", "curvea": "Wasserstoffkosten für jede Laufzeit. Die Pfeiltasten lesen die Linie ab, Enter übernimmt den Wert.", "k": ["Ihre Anlage", "niedrigste Kosten"],
        "at": "{h} Stunden: {c} EUR/kg",
        "month": "Wasserstoff in jedem Monat", "monthp": "In Tonnen. Die Anlage wählt die günstigsten Stunden des Jahres.", "flat": "Bei einem festen Preis kosten alle Stunden gleich viel. Das Modell beginnt deshalb am 1. Januar und füllt das Jahr von dort. Die Aufteilung auf die Monate hat hier keine Bedeutung.",
        "save": "Anlage speichern", "link": "Link kopieren", "copy": "Zusammenfassung kopieren", "csv": "Stundenplan als CSV", "print": "Drucken oder PDF", "acts": "Behalten und teilen",
        "cmp": "Ihre Anlagen im Vergleich", "cmpp": "Bis zu vier Anlagen, nur in diesem Browser gespeichert.", "cols": ["EUR pro kg", "Tonnen pro Jahr", "Volllaststunden"], "plant": "Anlage", "now": "Jetzt im Formular", "open": "Öffnen", "del": "Löschen",
        "ask": "Möchten Sie weiter gehen?", "askp": "An einem echten Standort kommt mehr dazu: ein Speicher, Wärme, feste Abnehmer, eigener Wind- oder Solarstrom. Kopieren Sie die Zusammenfassung und schreiben Sie mir auf LinkedIn von Ihrer Anlage.", "send": "Zusammenfassung kopieren und LinkedIn öffnen",
        "how": "So wird gerechnet", "howl": [
            "Die Anlage kauft Strom in den günstigsten Stunden, bis die Jahresmenge erreicht ist. Bei halber Last braucht sie etwa 10 % weniger Strom pro kg als bei voller Last.",
            "Die Investition wird mit dem Zinssatz auf die Lebensdauer verteilt. Dazu kommt die Wartung.",
            "Es ist dieselbe Rechnung wie in meiner Studie zum deutschen Strommarkt 2025, und Tests vergleichen beide.",
            "Nicht enthalten: Speicher, Anfahrverluste, Alterung, Verdichtung, Wasserkosten und der Verkauf von Sauerstoff oder Wärme. Das Modell kennt alle Preise des Jahres im Voraus. Eine echte Anlage zahlt deshalb etwas mehr.",
            "Die Startwerte für Investition, Wartung und Lebensdauer stammen aus öffentlichen Technologiedaten für 2030. Der Zinssatz ist meine Annahme. Der feste Preis und die Netzentgelte in den Beispielen sind runde Zahlen und keine Angebote."],
        "note": "Das ist ein studentisches Modell für einen ersten Blick. Es ist kein Angebot, keine Anlagenplanung und keine Anlageberatung.", "code": "Studie und Code ansehen",
        "prices": "Preise: Bundesnetzagentur",
        "range": "Bitte eine Zahl von {a} bis {b} eingeben.", "bad": "Ein Wert fehlt oder liegt außerhalb des Bereichs. Das Ergebnis zeigt die letzte gültige Anlage.",
        "filled": "Beispiel eingetragen.", "set": "Laufzeit übernommen.", "saved": "Anlage gespeichert.", "nosave": "Dieser Browser erlaubt kein Speichern.", "full": "Vier Anlagen sind gespeichert. Löschen Sie zuerst eine.", "opened": "{n} geöffnet.", "gone": "{n} gelöscht.",
        "linked": "Link kopiert. Er enthält Ihre Zahlen.", "linkown": "Link kopiert. Ihre Preisdatei ist nicht enthalten, der Link nutzt den Börsenpreis.", "copied": "Zusammenfassung kopiert.", "nocopy": "Kopieren hat in diesem Browser nicht geklappt.", "filed": "{n} gespeichert.",
        "big": "Diese Datei ist zu groß. Die Grenze liegt bei 5 MB.", "count": "Die Datei hat {n} Preise. Ein ganzes Jahr braucht 8.760, ein Schaltjahr 8.784.", "fileok": "{f}: {n} Preise werden genutzt.",
        "sum": "Meine Wasserstoffanlage", "price": "Strompreis", "mail": "Berechnet mit einem studentischen Modell:",
        "band": "Haben Sie eine Anlage im Kopf?", "bandp": "Geben Sie Größe, Strompreis und Investition ein. Sie sehen sofort die Kosten des Wasserstoffs und die beste Laufzeit.", "go": "Anlage berechnen", "nav": "Anlage berechnen",
    },
    "it": {
        "again": "Aperto con il prezzo di mercato. Scegliete di nuovo il vostro file per rivedere il risultato salvato.",
        "foot": "Codice originale: licenza MIT. Modello da studente, senza revisione paritaria.",
        "title": "Calcolate il vostro impianto a idrogeno",
        "desc": "Inserite taglia, prezzo dell’elettricità e investimento di un elettrolizzatore e vedete il costo dell’idrogeno, le ore di esercizio migliori e la produzione di ogni mese. Funziona nel browser.",
        "h1": "Il vostro impianto, i vostri numeri",
        "lead": "Inserite i dati di un elettrolizzatore. Vedete subito quanto costa l’idrogeno, per quante ore conviene farlo funzionare e quanto produce ogni mese.",
        "private": "Il calcolo avviene nel vostro browser. I vostri dati non vengono inviati a nessuno.",
        "start": "Cominciate da un esempio", "ex": ["Valori del mio studio", "Prezzo fisso dell’elettricità", "Con oneri di rete"],
        "groups": ["L’impianto", "Elettricità", "Investimento"],
        "f": {"mw": "Taglia dell’elettrolizzatore", "kwh": "Elettricità per kg a pieno carico", "h": "Ore a pieno carico all’anno", "fix": "Prezzo del vostro contratto", "fee": "Oneri di rete e imposte in aggiunta",
              "capex": "Investimento per l’impianto", "fom": "Manutenzione annua, quota dell’investimento", "rate": "Tasso d’interesse", "life": "Durata"},
        "years": "anni", "slide": "Ore a pieno carico, cursore",
        "srcs": "Da dove viene il prezzo", "src": {"m": "Prezzo di mercato tedesco, ogni ora del 2025", "f": "Un prezzo fisso", "o": "Un mio file di prezzi"},
        "file": "Scegliete un file CSV", "fileh": "Un prezzo in EUR/MWh per riga, 8.760 righe per un anno. Con più colonne conta l’ultima. Il file resta sul vostro dispositivo.",
        "res": "Risultato", "unit": "EUR per kg di idrogeno", "parts": {"power": "Elettricità", "fee": "Oneri di rete e imposte", "plant": "Impianto e manutenzione"},
        "out": {"kg": "Idrogeno all’anno", "h": "Ore di funzionamento", "mwh": "Elettricità all’anno", "paid": "Prezzo medio pagato, senza oneri", "year": "Costo all’anno", "water": "Acqua pura all’anno, almeno"},
        "use": "Usa le ore migliori",
        "better": "Il costo più basso è a {h} ore: {c} EUR/kg, cioè {d} in meno.", "isbest": "Queste sono le ore migliori per questo impianto.",
        "curve": "Per quante ore deve funzionare?", "curvep": "Poche ore: l’impianto pesa troppo su ogni kg. Troppe ore: lavora anche quando l’elettricità è cara. Puntate la linea per leggerla e toccatela per usare quel valore.",
        "axis": "EUR per kg in base alle ore a pieno carico", "curvea": "Costo dell’idrogeno per ogni durata di esercizio. Le frecce leggono la linea, Invio usa il valore.", "k": ["il vostro impianto", "costo più basso"],
        "at": "{h} ore: {c} EUR/kg",
        "month": "Idrogeno in ogni mese", "monthp": "In tonnellate. L’impianto sceglie le ore più economiche dell’anno.", "flat": "Con un prezzo fisso tutte le ore costano uguale, quindi il modello parte dal 1° gennaio e riempie l’anno da lì. In questo caso la divisione nei mesi non ha significato.",
        "save": "Salva l’impianto", "link": "Copia il link", "copy": "Copia il riepilogo", "csv": "Piano orario in CSV", "print": "Stampa o PDF", "acts": "Conservare e condividere",
        "cmp": "I vostri impianti a confronto", "cmpp": "Fino a quattro impianti, salvati solo in questo browser.", "cols": ["EUR per kg", "Tonnellate all’anno", "Ore a pieno carico"], "plant": "Impianto", "now": "Ora nel modulo", "open": "Apri", "del": "Elimina",
        "ask": "Volete andare oltre?", "askp": "Un sito reale ha di più: un serbatoio, calore, clienti fissi, elettricità eolica o solare propria. Copiate il riepilogo e raccontatemi il vostro impianto su LinkedIn.", "send": "Copia il riepilogo e apri LinkedIn",
        "how": "Come calcola", "howl": [
            "L’impianto compra elettricità nelle ore più economiche fino alla quantità annua. A metà carico consuma circa il 10 % in meno per kg rispetto al pieno carico.",
            "L’investimento è distribuito sulla durata con il tasso d’interesse. Si aggiunge la manutenzione.",
            "È lo stesso calcolo del mio studio sul mercato elettrico tedesco 2025, e dei test confrontano i due.",
            "Non inclusi: stoccaggio, perdite di avviamento, invecchiamento, compressione, costi dell’acqua e vendita di ossigeno o calore. Il modello conosce in anticipo tutti i prezzi dell’anno, quindi un impianto reale paga un po’ di più.",
            "I valori iniziali di investimento, manutenzione e durata vengono da dati tecnologici pubblici per il 2030. Il tasso d’interesse è una mia ipotesi. Il prezzo fisso e gli oneri di rete degli esempi sono numeri tondi, non offerte."],
        "note": "È un modello da studente per una prima idea. Non è un preventivo, un progetto di impianto o una consulenza sugli investimenti.", "code": "Vedi lo studio e il codice",
        "prices": "Prezzi: Bundesnetzagentur",
        "range": "Inserite un numero da {a} a {b}.", "bad": "Un valore manca o è fuori dai limiti. Il risultato mostra l’ultimo impianto valido.",
        "filled": "Esempio inserito.", "set": "Ore impostate.", "saved": "Impianto salvato.", "nosave": "Questo browser non permette di salvare.", "full": "Ci sono già quattro impianti salvati. Eliminatene uno.", "opened": "{n} aperto.", "gone": "{n} eliminato.",
        "linked": "Link copiato. Contiene i vostri numeri.", "linkown": "Link copiato. Il vostro file di prezzi non è incluso; il link usa il prezzo di mercato.", "copied": "Riepilogo copiato.", "nocopy": "In questo browser la copia non ha funzionato.", "filed": "{n} salvato.",
        "big": "Il file è troppo grande. Il limite è 5 MB.", "count": "Il file ha {n} prezzi. Un anno intero ne richiede 8.760, un anno bisestile 8.784.", "fileok": "{f}: {n} prezzi in uso.",
        "sum": "Il mio impianto a idrogeno", "price": "Prezzo dell’elettricità", "mail": "Calcolato con un modello da studente:",
        "band": "Avete in mente un impianto?", "bandp": "Inserite taglia, prezzo dell’elettricità e investimento. Vedete subito il costo dell’idrogeno e le ore migliori.", "go": "Calcola il tuo impianto", "nav": "Calcola il tuo impianto",
    },
    "pa": {
        "again": "ਮੰਡੀ ਵਾਲੇ ਭਾਅ ਨਾਲ ਖੋਲ੍ਹੀ ਆ। ਸਾਂਭਿਆ ਨਤੀਜਾ ਦੇਖਣ ਲਈ ਆਪਣੀ ਫ਼ਾਈਲ ਦੁਬਾਰਾ ਚੁਣੋ।",
        "foot": "ਆਪਣਾ ਕੋਡ: MIT ਲਾਇਸੈਂਸ। ਵਿਦਿਆਰਥੀ ਦਾ ਮਾਡਲ, ਬਾਹਰਲੇ ਮਾਹਰਾਂ ਨੇ ਨਹੀਂ ਪਰਖਿਆ।",
        "title": "ਆਪਣੀ ਹਾਈਡ੍ਰੋਜਨ ਮਸ਼ੀਨ ਦਾ ਹਿਸਾਬ ਲਾਓ",
        "desc": "ਮਸ਼ੀਨ ਦਾ ਸਾਈਜ਼, ਬਿਜਲੀ ਦਾ ਭਾਅ ਤੇ ਖ਼ਰਚਾ ਭਰੋ ਤੇ ਦੇਖੋ ਹਾਈਡ੍ਰੋਜਨ ਕਿੰਨੇ ਦੀ ਪੈਂਦੀ ਆ। ਸਾਰਾ ਹਿਸਾਬ ਤੁਹਾਡੇ ਫ਼ੋਨ ’ਚ ਹੀ ਹੁੰਦਾ।",
        "h1": "ਤੁਹਾਡੀ ਮਸ਼ੀਨ, ਤੁਹਾਡੇ ਨੰਬਰ",
        "lead": "ਮਸ਼ੀਨ ਦੀ ਜਾਣਕਾਰੀ ਭਰੋ। ਉਸੇ ਵੇਲੇ ਪਤਾ ਲੱਗ ਜਾਂਦਾ ਹਾਈਡ੍ਰੋਜਨ ਕਿੰਨੇ ਦੀ ਪੈਂਦੀ ਆ, ਮਸ਼ੀਨ ਕਿੰਨੇ ਘੰਟੇ ਚਲਾਉਣੀ ਚਾਹੀਦੀ ਆ ਤੇ ਹਰ ਮਹੀਨੇ ਕਿੰਨੀ ਬਣਦੀ ਆ।",
        "private": "ਹਿਸਾਬ ਤੁਹਾਡੇ ਆਪਣੇ ਫ਼ੋਨ ਜਾਂ ਕੰਪਿਊਟਰ ’ਚ ਹੁੰਦਾ। ਤੁਹਾਡੇ ਨੰਬਰ ਕਿਸੇ ਨੂੰ ਨਹੀਂ ਭੇਜੇ ਜਾਂਦੇ।",
        "start": "ਕਿਸੇ ਮਿਸਾਲ ਤੋਂ ਸ਼ੁਰੂ ਕਰੋ", "ex": ["ਮੇਰੀ ਪੜ੍ਹਾਈ ਵਾਲੇ ਨੰਬਰ", "ਬਿਜਲੀ ਦਾ ਇੱਕੋ ਭਾਅ", "ਤਾਰਾਂ ਦੇ ਖ਼ਰਚੇ ਸਮੇਤ"],
        "groups": ["ਮਸ਼ੀਨ", "ਬਿਜਲੀ", "ਖ਼ਰਚਾ"],
        "f": {"mw": "ਮਸ਼ੀਨ ਦਾ ਸਾਈਜ਼", "kwh": "ਪੂਰੇ ਜ਼ੋਰ ’ਤੇ ਇੱਕ ਕਿਲੋ ਲਈ ਬਿਜਲੀ", "h": "ਸਾਲ ’ਚ ਪੂਰੇ ਜ਼ੋਰ ਦੇ ਘੰਟੇ", "fix": "ਤੁਹਾਡੀ ਬਿਜਲੀ ਦਾ ਭਾਅ", "fee": "ਉੱਤੋਂ ਤਾਰਾਂ ਦਾ ਖ਼ਰਚਾ ਤੇ ਟੈਕਸ",
              "capex": "ਮਸ਼ੀਨ ਲਾਉਣ ਦਾ ਖ਼ਰਚਾ", "fom": "ਸਾਲ ਦੀ ਸਾਂਭ ਸੰਭਾਲ, ਖ਼ਰਚੇ ਦਾ ਹਿੱਸਾ", "rate": "ਵਿਆਜ", "life": "ਮਸ਼ੀਨ ਦੀ ਉਮਰ"},
        "years": "ਸਾਲ", "slide": "ਘੰਟੇ ਘਟਾਓ ਵਧਾਓ",
        "srcs": "ਭਾਅ ਕਿੱਥੋਂ ਲੈਣਾ", "src": {"m": "ਜਰਮਨੀ ਦਾ ਮੰਡੀ ਵਾਲਾ ਭਾਅ, 2025 ਦਾ ਹਰ ਘੰਟਾ", "f": "ਇੱਕੋ ਭਾਅ", "o": "ਮੇਰੀ ਆਪਣੀ ਫ਼ਾਈਲ"},
        "file": "CSV ਫ਼ਾਈਲ ਚੁਣੋ", "fileh": "ਹਰ ਲਾਈਨ ’ਚ ਇੱਕ ਭਾਅ, EUR/MWh ’ਚ। ਪੂਰੇ ਸਾਲ ਦੀਆਂ 8,760 ਲਾਈਨਾਂ। ਕਾਲਮ ਕਈ ਹੋਣ ਤਾਂ ਆਖ਼ਰੀ ਗਿਣਿਆ ਜਾਂਦਾ। ਫ਼ਾਈਲ ਤੁਹਾਡੇ ਕੋਲ ਹੀ ਰਹਿੰਦੀ ਆ।",
        "res": "ਨਤੀਜਾ", "unit": "EUR ਇੱਕ ਕਿਲੋ ਹਾਈਡ੍ਰੋਜਨ ਦੇ", "parts": {"power": "ਬਿਜਲੀ", "fee": "ਤਾਰਾਂ ਦਾ ਖ਼ਰਚਾ ਤੇ ਟੈਕਸ", "plant": "ਮਸ਼ੀਨ ਤੇ ਸਾਂਭ ਸੰਭਾਲ"},
        "out": {"kg": "ਸਾਲ ਦੀ ਹਾਈਡ੍ਰੋਜਨ", "h": "ਕਿੰਨੇ ਘੰਟੇ ਚੱਲੀ", "mwh": "ਸਾਲ ਦੀ ਬਿਜਲੀ", "paid": "ਬਿਜਲੀ ਦਾ ਔਸਤ ਭਾਅ, ਖ਼ਰਚਿਆਂ ਤੋਂ ਬਿਨਾਂ", "year": "ਸਾਲ ਦਾ ਖ਼ਰਚਾ", "water": "ਸਾਲ ਦਾ ਸਾਫ਼ ਪਾਣੀ, ਘੱਟੋ ਘੱਟ"},
        "use": "ਸਭ ਤੋਂ ਚੰਗੇ ਘੰਟੇ ਲਾਓ",
        "better": "ਸਭ ਤੋਂ ਸਸਤੀ {h} ਘੰਟਿਆਂ ’ਤੇ ਪੈਂਦੀ ਆ: {c} EUR/kg, ਮਤਲਬ {d} ਘੱਟ।", "isbest": "ਇਸ ਮਸ਼ੀਨ ਲਈ ਇਹੀ ਘੰਟੇ ਸਭ ਤੋਂ ਚੰਗੇ ਨੇ।",
        "curve": "ਮਸ਼ੀਨ ਕਿੰਨੇ ਘੰਟੇ ਚਲਾਈਏ?", "curvep": "ਘੱਟ ਚਲਾਓ ਤਾਂ ਮਸ਼ੀਨ ਦਾ ਖ਼ਰਚਾ ਭਾਰੀ ਪੈਂਦਾ। ਬਹੁਤੀ ਚਲਾਓ ਤਾਂ ਮਹਿੰਗੀ ਬਿਜਲੀ ਵੀ ਲੈਣੀ ਪੈਂਦੀ। ਲਾਈਨ ’ਤੇ ਉਂਗਲ ਰੱਖ ਕੇ ਪੜ੍ਹੋ, ਦਬਾਓ ਤਾਂ ਉਹੀ ਘੰਟੇ ਲੱਗ ਜਾਂਦੇ।",
        "axis": "EUR ਇੱਕ ਕਿਲੋ ਦੇ, ਪੂਰੇ ਜ਼ੋਰ ਦੇ ਘੰਟਿਆਂ ਮੁਤਾਬਕ", "curvea": "ਹਰ ਘੰਟਿਆਂ ਲਈ ਹਾਈਡ੍ਰੋਜਨ ਦਾ ਖ਼ਰਚਾ। ਤੀਰਾਂ ਵਾਲੇ ਬਟਨਾਂ ਨਾਲ ਪੜ੍ਹੋ, Enter ਨਾਲ ਲਾਓ।", "k": ["ਤੁਹਾਡੀ ਮਸ਼ੀਨ", "ਸਭ ਤੋਂ ਸਸਤੀ"],
        "at": "{h} ਘੰਟੇ: {c} EUR/kg",
        "month": "ਹਰ ਮਹੀਨੇ ਦੀ ਹਾਈਡ੍ਰੋਜਨ", "monthp": "ਟਨਾਂ ’ਚ। ਮਸ਼ੀਨ ਸਾਲ ਦੇ ਸਭ ਤੋਂ ਸਸਤੇ ਘੰਟੇ ਚੁਣਦੀ ਆ।", "flat": "ਭਾਅ ਇੱਕੋ ਹੋਵੇ ਤਾਂ ਸਾਰੇ ਘੰਟੇ ਬਰਾਬਰ ਨੇ, ਇਸ ਲਈ ਹਿਸਾਬ 1 ਜਨਵਰੀ ਤੋਂ ਸ਼ੁਰੂ ਹੁੰਦਾ। ਇੱਥੇ ਮਹੀਨਿਆਂ ਦੀ ਵੰਡ ਦਾ ਕੋਈ ਮਤਲਬ ਨਹੀਂ।",
        "save": "ਮਸ਼ੀਨ ਸਾਂਭੋ", "link": "ਲਿੰਕ ਕਾਪੀ ਕਰੋ", "copy": "ਸਾਰ ਕਾਪੀ ਕਰੋ", "csv": "ਹਰ ਘੰਟੇ ਦਾ ਹਿਸਾਬ, CSV", "print": "ਛਾਪੋ ਜਾਂ PDF", "acts": "ਸਾਂਭੋ ਤੇ ਭੇਜੋ",
        "cmp": "ਆਪਣੀਆਂ ਮਸ਼ੀਨਾਂ ਮਿਲਾ ਕੇ ਦੇਖੋ", "cmpp": "ਚਾਰ ਮਸ਼ੀਨਾਂ ਤੱਕ, ਸਿਰਫ਼ ਇਸੇ ਬ੍ਰਾਊਜ਼ਰ ’ਚ ਸਾਂਭੀਆਂ ਜਾਂਦੀਆਂ।", "cols": ["EUR ਇੱਕ ਕਿਲੋ", "ਸਾਲ ਦੇ ਟਨ", "ਪੂਰੇ ਜ਼ੋਰ ਦੇ ਘੰਟੇ"], "plant": "ਮਸ਼ੀਨ", "now": "ਹੁਣ ਭਰੀ ਹੋਈ", "open": "ਖੋਲ੍ਹੋ", "del": "ਹਟਾਓ",
        "ask": "ਹੋਰ ਅੱਗੇ ਗੱਲ ਕਰਨੀ ਆ?", "askp": "ਅਸਲੀ ਥਾਂ ’ਤੇ ਹੋਰ ਵੀ ਕੁਝ ਹੁੰਦਾ: ਟੈਂਕੀ, ਗਰਮੀ, ਪੱਕੇ ਗਾਹਕ, ਆਪਣੀ ਹਵਾ ਜਾਂ ਧੁੱਪ ਦੀ ਬਿਜਲੀ। ਸਾਰ ਕਾਪੀ ਕਰੋ ਤੇ ਮੈਨੂੰ LinkedIn ’ਤੇ ਦੱਸੋ।", "send": "ਸਾਰ ਕਾਪੀ ਕਰੋ ਤੇ LinkedIn ਖੋਲ੍ਹੋ",
        "how": "ਹਿਸਾਬ ਕਿਵੇਂ ਲੱਗਦਾ", "howl": [
            "ਮਸ਼ੀਨ ਸਭ ਤੋਂ ਸਸਤੇ ਘੰਟਿਆਂ ’ਚ ਬਿਜਲੀ ਲੈਂਦੀ ਆ, ਜਦੋਂ ਤੱਕ ਸਾਲ ਦੀ ਹਾਈਡ੍ਰੋਜਨ ਪੂਰੀ ਨਾ ਹੋ ਜਾਵੇ। ਅੱਧੇ ਜ਼ੋਰ ’ਤੇ ਇੱਕ ਕਿਲੋ ਲਈ ਲਗਭਗ 10 % ਘੱਟ ਬਿਜਲੀ ਲੱਗਦੀ ਆ।",
            "ਮਸ਼ੀਨ ਦਾ ਖ਼ਰਚਾ ਵਿਆਜ ਸਮੇਤ ਉਹਦੀ ਉਮਰ ’ਤੇ ਵੰਡਿਆ ਜਾਂਦਾ। ਸਾਂਭ ਸੰਭਾਲ ਵੱਖਰੀ ਜੁੜਦੀ ਆ।",
            "ਇਹ ਉਹੀ ਹਿਸਾਬ ਆ ਜਿਹੜਾ ਮੇਰੀ 2025 ਦੀ ਜਰਮਨ ਬਿਜਲੀ ਵਾਲੀ ਪੜ੍ਹਾਈ ’ਚ ਆ, ਤੇ ਦੋਵੇਂ ਆਪਸ ’ਚ ਪਰਖੇ ਜਾਂਦੇ।",
            "ਇਹ ਨਹੀਂ ਗਿਣਿਆ: ਟੈਂਕੀ, ਮਸ਼ੀਨ ਚਾਲੂ ਕਰਨ ਦਾ ਨੁਕਸਾਨ, ਘਸਾਈ, ਦਬਾਅ ਵਧਾਉਣਾ, ਪਾਣੀ ਦਾ ਖ਼ਰਚਾ, ਆਕਸੀਜਨ ਜਾਂ ਗਰਮੀ ਵੇਚਣੀ। ਹਿਸਾਬ ਨੂੰ ਸਾਰੇ ਸਾਲ ਦੇ ਭਾਅ ਪਹਿਲਾਂ ਹੀ ਪਤਾ ਨੇ, ਇਸ ਲਈ ਅਸਲੀ ਮਸ਼ੀਨ ਨੂੰ ਥੋੜ੍ਹਾ ਵੱਧ ਪੈਂਦਾ।",
            "ਮਸ਼ੀਨ ਦਾ ਖ਼ਰਚਾ, ਸਾਂਭ ਸੰਭਾਲ ਤੇ ਉਮਰ 2030 ਦੇ ਸਰਵਜਨਕ ਅੰਕੜਿਆਂ ਤੋਂ ਲਏ ਨੇ। ਵਿਆਜ ਮੇਰਾ ਆਪਣਾ ਅੰਦਾਜ਼ਾ ਆ। ਮਿਸਾਲਾਂ ਵਾਲਾ ਇੱਕੋ ਭਾਅ ਤੇ ਤਾਰਾਂ ਦਾ ਖ਼ਰਚਾ ਸਿਰਫ਼ ਗੋਲ ਨੰਬਰ ਨੇ।"],
        "note": "ਇਹ ਇੱਕ ਵਿਦਿਆਰਥੀ ਦਾ ਮਾਡਲ ਆ, ਪਹਿਲੀ ਝਾਤ ਲਈ। ਇਹ ਪੱਕਾ ਭਾਅ, ਮਸ਼ੀਨ ਦਾ ਨਕਸ਼ਾ ਜਾਂ ਪੈਸੇ ਲਾਉਣ ਦੀ ਸਲਾਹ ਨਹੀਂ।", "code": "ਪੜ੍ਹਾਈ ਤੇ ਕੋਡ ਦੇਖੋ",
        "prices": "ਭਾਅ: Bundesnetzagentur",
        "range": "{a} ਤੋਂ {b} ਤੱਕ ਦਾ ਨੰਬਰ ਭਰੋ।", "bad": "ਕੋਈ ਨੰਬਰ ਖਾਲੀ ਆ ਜਾਂ ਹੱਦ ਤੋਂ ਬਾਹਰ ਆ। ਨਤੀਜਾ ਪਿਛਲੀ ਸਹੀ ਮਸ਼ੀਨ ਦਾ ਆ।",
        "filled": "ਮਿਸਾਲ ਭਰ ਦਿੱਤੀ।", "set": "ਘੰਟੇ ਲਾ ਦਿੱਤੇ।", "saved": "ਮਸ਼ੀਨ ਸਾਂਭ ਲਈ।", "nosave": "ਇਹ ਬ੍ਰਾਊਜ਼ਰ ਸਾਂਭਣ ਨਹੀਂ ਦਿੰਦਾ।", "full": "ਚਾਰ ਮਸ਼ੀਨਾਂ ਸਾਂਭੀਆਂ ਹੋਈਆਂ। ਪਹਿਲਾਂ ਇੱਕ ਹਟਾਓ।", "opened": "{n} ਖੋਲ੍ਹ ਦਿੱਤੀ।", "gone": "{n} ਹਟਾ ਦਿੱਤੀ।",
        "linked": "ਲਿੰਕ ਕਾਪੀ ਹੋ ਗਿਆ। ਉਹਦੇ ’ਚ ਤੁਹਾਡੇ ਨੰਬਰ ਨੇ।", "linkown": "ਲਿੰਕ ਕਾਪੀ ਹੋ ਗਿਆ। ਤੁਹਾਡੀ ਫ਼ਾਈਲ ਉਹਦੇ ’ਚ ਨਹੀਂ, ਲਿੰਕ ਮੰਡੀ ਵਾਲਾ ਭਾਅ ਵਰਤਦਾ।", "copied": "ਸਾਰ ਕਾਪੀ ਹੋ ਗਿਆ।", "nocopy": "ਇਸ ਬ੍ਰਾਊਜ਼ਰ ’ਚ ਕਾਪੀ ਨਹੀਂ ਹੋਇਆ।", "filed": "{n} ਸਾਂਭ ਲਈ।",
        "big": "ਫ਼ਾਈਲ ਬਹੁਤ ਵੱਡੀ ਆ। 5 MB ਤੱਕ ਦੀ ਚੱਲਦੀ ਆ।", "count": "ਫ਼ਾਈਲ ’ਚ {n} ਭਾਅ ਨੇ। ਪੂਰੇ ਸਾਲ ਲਈ 8,760 ਚਾਹੀਦੇ, ਲੀਪ ਸਾਲ ਲਈ 8,784।", "fileok": "{f}: {n} ਭਾਅ ਵਰਤੇ ਜਾ ਰਹੇ।",
        "sum": "ਮੇਰੀ ਹਾਈਡ੍ਰੋਜਨ ਮਸ਼ੀਨ", "price": "ਬਿਜਲੀ ਦਾ ਭਾਅ", "mail": "ਵਿਦਿਆਰਥੀ ਦੇ ਮਾਡਲ ਨਾਲ ਲਾਇਆ ਹਿਸਾਬ:",
        "band": "ਆਪਣੀ ਮਸ਼ੀਨ ਦਾ ਹਿਸਾਬ ਲਾਉਣਾ?", "bandp": "ਸਾਈਜ਼, ਬਿਜਲੀ ਦਾ ਭਾਅ ਤੇ ਖ਼ਰਚਾ ਭਰੋ। ਹਾਈਡ੍ਰੋਜਨ ਕਿੰਨੇ ਦੀ ਪਊ ਤੇ ਕਿੰਨੇ ਘੰਟੇ ਚਲਾਉਣੀ ਚੰਗੀ ਆ, ਉਸੇ ਵੇਲੇ ਦਿਸ ਜਾਂਦਾ।", "go": "ਮਸ਼ੀਨ ਦਾ ਹਿਸਾਬ ਲਾਓ", "nav": "ਮਸ਼ੀਨ ਦਾ ਹਿਸਾਬ",
    },
}
# texts that the script needs
SCRIPT = ("range", "better", "isbest", "at", "flat", "src", "cols", "plant", "now", "open", "del", "opened", "again", "gone", "filled", "set", "saved", "nosave", "full",
          "linked", "linkown", "copied", "nocopy", "filed", "big", "count", "fileok", "sum", "price", "mail")

CSS = """<style>
.pl{padding-top:8px}.pl section{padding-top:0}.pl section.out{padding-top:clamp(20px,2.6vw,32px)}.pl section.askb{padding-top:clamp(22px,3vw,36px)}.peek{display:none}.pl h1{font-size:clamp(36px,5.6vw,68px);margin:clamp(20px,3.4vw,40px) 0 14px}.pl h2{font-size:clamp(23px,2.4vw,30px);line-height:1.2;letter-spacing:-.025em;font-weight:680;margin:0}.pl .lock{color:var(--soft);margin-top:10px}
.pl button,.pl .btnl{font:600 16px/1.25 Inter,system-ui,sans-serif;min-height:46px;padding:8px 18px;border-radius:12px;border:1.5px solid #64748B;background:#fff;color:var(--ink);cursor:pointer;text-decoration:none;display:inline-flex;align-items:center}.pl button:hover,.pl .btnl:hover{border-color:var(--accent);color:var(--accent)}.pl .main{background:var(--accent);border-color:var(--accent);color:#fff}.pl .main:hover{background:#115E59;color:#fff}
.pl :is(button,input,summary,svg,.btnl):focus-visible{outline:3px solid var(--accent);outline-offset:2px}
.ex{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:26px 0 22px}.ex b{font-weight:600;margin-right:4px}
.desk{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:28px clamp(28px,5vw,72px);align-items:start}
.pl fieldset{border:0;margin:0;padding:0 0 22px;min-width:0}.pl legend{padding:0;font-size:21px;font-weight:680;letter-spacing:-.02em;margin-bottom:6px}
.fd{display:grid;grid-template-columns:minmax(0,1fr) 172px;gap:2px 14px;align-items:center;padding:7px 0;border-top:1px solid var(--line)}.fd label{line-height:1.35}.fd .in{display:flex;align-items:center;border:1.5px solid #64748B;border-radius:10px;background:#fff;overflow:hidden}.fd .in:focus-within{border-color:var(--accent);box-shadow:0 0 0 2px var(--accent)}
.fd input[type=number]{flex:1;min-width:0;width:100%;height:46px;border:0;background:none;padding:0 4px 0 12px;font:600 18px Inter,system-ui,sans-serif;color:var(--ink);font-variant-numeric:tabular-nums;appearance:textfield;-moz-appearance:textfield}.fd input::-webkit-inner-spin-button{display:none}.pl .fd input:focus-visible{outline:0}.fd .in span{padding-right:12px;color:var(--soft);font-size:14px;white-space:nowrap}
.fd .er{grid-column:1/-1;color:#B42318;font-weight:600;font-size:15px}.fd:has([aria-invalid=true]) .in{border-color:#B42318}.fd input[type=range]{grid-column:1/-1;width:100%;height:44px;margin:0;accent-color:var(--accent)}
.rad{display:grid;border-top:1px solid var(--line)}.rad label{display:flex;gap:10px;align-items:center;min-height:46px;cursor:pointer;line-height:1.3}.rad input{width:21px;height:21px;accent-color:var(--accent);margin:0;flex:none}.ownb{padding:4px 0 12px}.ownb input{display:block;max-width:100%;min-height:44px;font:inherit;padding-top:6px}.ownb p{font-size:15px;color:var(--soft)}.ownb .fm{color:var(--ink);font-weight:600}
.out{position:sticky;top:84px;background:#0B1F2A;color:#F1F5F9;border-radius:26px;padding:clamp(20px,2.6vw,32px);transition:opacity .2s}.out.stale .num,.out.stale .kv{opacity:.45}.out .num{display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 14px}.out .num b{font-size:clamp(62px,8vw,104px);line-height:1;letter-spacing:-.055em;font-weight:700;font-variant-numeric:tabular-nums}.out .num span{font-size:18px;color:#CBD5E1}
.stack{display:flex;gap:2px;height:26px;margin:20px 0 10px;border-radius:4px;overflow:hidden}.stack i{flex:0 1 0;min-width:0}.out .s-power{background:#2DD4BF}.out .s-fee{background:#A78BFA}.out .s-plant{background:#FBBF24}
.leg{margin:0;padding:0;list-style:none}.leg li{display:flex;align-items:center;gap:10px;padding:3px 0}.leg i{width:13px;height:13px;border-radius:3px;flex:none}.leg b{margin-left:auto;font-variant-numeric:tabular-nums}
.kv{margin:16px 0 0;border-top:1px solid #33505E}.kv div{display:flex;justify-content:space-between;gap:16px;padding:7px 0;border-bottom:1px solid #1E3A47}.kv dt{color:#CBD5E1}.kv dd{margin:0;font-weight:600;text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
.tip{margin:16px 0 0;font-weight:600}.out button{margin-top:12px;background:#F1F5F9;border-color:#F1F5F9;color:#0B1F2A}.out button:hover{background:#fff;color:#0F766E}.pb{margin:0 0 14px;padding:10px 14px;border-radius:10px;background:#FEF3F2;color:#912018;font-weight:600}
.acts{margin-top:clamp(34px,5vw,56px)}.acts div{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px}.done{min-height:28px;margin-top:10px;font-weight:600;color:var(--accent)}
.two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:40px clamp(28px,5vw,72px);margin-top:clamp(34px,5vw,56px)}.two p{color:var(--soft);margin-top:6px;font-size:16px}
#curve{display:block;width:100%;height:auto;margin-top:12px;cursor:crosshair;touch-action:pan-y}#curve text{font:500 13px Inter,system-ui,sans-serif;fill:#475569}#curve .g{stroke:#E2E8F0;fill:none}#curve .l{stroke:#0F766E;stroke-width:2.5;fill:none;stroke-linejoin:round}#curve .c{stroke:#0F172A;stroke-width:1.5;stroke-dasharray:3 3;fill:none}#curve circle{stroke:#F8FAFC;stroke-width:2.5}#curve .you,.ck .you{fill:#0F172A;background:#0F172A}#curve .best,.ck .best{fill:#F59E0B;background:#F59E0B}
.two .ck{display:flex;flex-wrap:wrap;gap:4px 20px;color:var(--ink);font-size:15px}.ck i{display:inline-block;width:12px;height:12px;border-radius:50%;margin-right:7px}.two .ct{min-height:27px;color:var(--ink);font-weight:600;font-variant-numeric:tabular-nums}
.mo{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:clamp(3px,.6vw,8px);margin:18px 0 0;padding:0;list-style:none}.mo li{display:grid;grid-template-rows:22px 180px 24px;text-align:center;min-width:0}.mo b{font-size:13px;font-weight:600;font-variant-numeric:tabular-nums;letter-spacing:-.03em}.mo span{display:flex;align-items:flex-end}.mo i{width:100%;background:#0F766E;border-radius:4px 4px 0 0}.mo em{font-style:normal;font-size:13px;color:#475569;overflow:hidden}
.cmp{margin-top:clamp(34px,5vw,56px)}.cmp .sc{overflow-x:auto;margin-top:10px}.cmp table{border-collapse:collapse;width:100%;min-width:560px}.cmp th,.cmp td{text-align:right;padding:9px 12px 9px 0;border-bottom:1px solid var(--line);font-variant-numeric:tabular-nums}.cmp th:first-child{text-align:left}.cmp th{font-weight:600}.cmp td:last-child{white-space:nowrap}.pl .mini{min-height:44px;padding:4px 12px;font-size:15px;margin-left:6px}.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
.askb{margin-top:clamp(40px,6vw,72px);padding:clamp(22px,3vw,36px);border-radius:26px;background:#DFF3EF}.askb p{max-width:44em;margin:8px 0 18px}.howb{margin-top:28px;border-block:1px solid var(--line)}.howb summary{min-height:60px;display:flex;align-items:center;font-weight:650;font-size:19px;cursor:pointer}.howb ul{list-style:disc;padding:0 0 20px 22px;max-width:48em}.howb li{margin:8px 0}.pl .nt{margin-top:20px;color:var(--soft);max-width:50em}
@media(max-width:860px){.peek{position:sticky;top:64px;z-index:5;display:flex;align-items:baseline;gap:8px;margin:0 calc(-1*max(20px,env(safe-area-inset-left))) 18px!important;padding:8px 20px!important;background:#0B1F2A;color:#F1F5F9}.peek b{font-size:24px;font-variant-numeric:tabular-nums}.desk,.two{grid-template-columns:minmax(0,1fr)}.out{position:static;border-radius:22px}}@media(max-width:430px){.fd{grid-template-columns:minmax(0,1fr) 148px}.mo{gap:2px}.mo b{font-size:11px}.mo em{font-size:11px}.mo li{grid-template-rows:20px 150px 22px}#curve text{font-size:17px}}
@media print{header,footer,.ex,.acts,.askb,.out button,#find-sp,.tabs,.fd input[type=range],.cmp button,.skip{display:none!important}.out{position:static;background:#fff;color:#0F172A;border:1px solid #64748B}.out .num span,.kv dt{color:#334155}.stack i,.leg i,.mo i{-webkit-print-color-adjust:exact;print-color-adjust:exact}.desk,.two{grid-template-columns:1fr 1fr}.pl{font-size:13px}}
</style>"""

BAND = """<style>.plb{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:18px 40px;align-items:center;padding:clamp(22px,3vw,38px);border-radius:26px;background:#0B1F2A;color:#F1F5F9}.plb h2{margin:0;color:#fff;font-size:clamp(25px,3vw,38px);line-height:1.12;letter-spacing:-.03em}.plb p{margin:8px 0 0!important;color:#CBD5E1!important;max-width:40em}.plb a{display:inline-flex;align-items:center;justify-content:center;min-height:54px;padding:8px 24px;border-radius:14px;background:#2DD4BF;color:#06231F;font-weight:700;font-size:18px;text-decoration:none}.plb a:hover{background:#5EEAD4}.plb a:focus-visible{outline:3px solid #2DD4BF;outline-offset:3px}@media(max-width:760px){.plb{grid-template-columns:minmax(0,1fr)}}</style>"""


def url(code, base):
    return f"{base}{SLUG}/" + ("" if code == "en" else f"{code}/")


def band(code, base):
    """The invitation on the home pages."""
    t = T[code]
    return f'<section{" class=wrap" if code == "en" else ""} id="your-plant">{BAND}<div class="plb"><div><h2>{e(t["band"])}</h2><p>{e(t["bandp"])}</p></div><a href="{url(code, base)}">{e(t["go"])}</a></div></section>'


def field(t, name, low, high, step, start):
    unit = UNITS[name] or t["years"]
    slider = f'<input id="hr" type="range" min="{low}" max="{high}" step="10" value="{start}" aria-label="{e(t["slide"])}">' if name == "h" else ""
    box = (f'<div class="fd"><label for="{name}" id="l-{name}">{e(t["f"][name])}</label><div class="in"><input id="{name}" type="number" inputmode="decimal" min="{low}" max="{high}" step="{step}" value="{start}" aria-describedby="u-{name} e-{name}">'
           f'<span id="u-{name}">{e(unit)}</span></div>{slider}<p class="er" id="e-{name}" hidden></p></div>')
    return f'<div id="fixbox" hidden>{box}</div>' if name == "fix" else box


def script(code, prices):
    words = json.dumps({k: T[code][k] for k in SCRIPT}, ensure_ascii=False).replace("<", "\\u003c")
    return (HERE / "plant.js").read_text(encoding="utf-8").replace("@WORDS@", words).replace("@PRICES@", prices)


def market():
    with open(HERE / "prices_2025.csv", newline="") as f:
        return json.dumps([float(r["price_eur_mwh"]) for r in csv.DictReader(f)], separators=(",", ":"))


def main(code, base):
    t = T[code]
    groups = []
    for g, name in enumerate(t["groups"]):
        inside = ""
        if g == 1:
            inside = (f'<div class="rad" role="radiogroup" aria-label="{e(t["srcs"])}">' + "".join(f'<label><input type="radio" name="src" value="{k}"{" checked" if k == "m" else ""}>{e(v)}</label>' for k, v in t["src"].items())
                      + f'</div><div class="ownb" id="ownbox" hidden><label for="file">{e(t["file"])}</label><input id="file" type="file" accept=".csv,.txt,text/csv,text/plain" aria-describedby="fileh"><p id="fileh">{e(t["fileh"])}</p><p class="fm" id="fmsg" role="status"></p></div>')
        groups.append(f'<fieldset><legend>{e(name)}</legend>{inside}{"".join(field(t, *f[:5]) for f in FIELDS if f[5] == g)}</fieldset>')
    legend = "".join(f'<li{" id=feerow hidden" if k == "fee" else ""}><i class="s-{k}"></i>{e(v)}<b id="v-{k}"></b></li>' for k, v in t["parts"].items())
    values = "".join(f'<div><dt>{e(v)}</dt><dd id="o-{k}"></dd></div>' for k, v in t["out"].items())
    examples = "".join(f"<button type=\"button\" data-ex='{json.dumps(x)}'>{e(n)}</button>" for n, x in zip(t["ex"], EXAMPLES, strict=True))
    return (f'{CSS}<div class="w pl"><h1>{e(t["h1"])}</h1><p class="lead">{e(t["lead"])}</p><p class="lock">{e(t["private"])}</p><div class="ex"><b>{e(t["start"])}</b>{examples}</div>'
            f'<div class="desk"><form id="form" novalidate><p class="peek" aria-hidden="true"><b id="pk"></b>{e(t["unit"])}</p>{"".join(groups)}</form>'
            f'<section class="out" id="pout" aria-label="{e(t["res"])}"><p class="pb" id="pbad" role="alert" tabindex="-1" hidden>{e(t["bad"])}</p><p class="num" aria-live="polite" aria-atomic="true"><b id="cost"></b><span>{e(t["unit"])}</span></p>'
            f'<div class="stack" aria-hidden="true"><i class="s-power" id="b-power"></i><i class="s-fee" id="b-fee"></i><i class="s-plant" id="b-plant"></i></div><ul class="leg">{legend}</ul><dl class="kv">{values}</dl>'
            f'<p class="tip" id="tip"></p><button type="button" id="usebest">{e(t["use"])}</button></section></div>'
            f'<section class="two"><div><h2>{e(t["curve"])}</h2><p>{e(t["curvep"])}</p><svg id="curve" viewBox="0 0 600 300" role="slider" tabindex="0" aria-label="{e(t["curvea"])}" aria-valuemin="1000" aria-valuemax="8784" aria-valuenow="4000"></svg>'
            f'<p class="ck"><span><i class="you"></i>{e(t["k"][0])}</span><span><i class="best"></i>{e(t["k"][1])}</span><span>{e(t["axis"])}</span></p><p class="ct" id="ctip"></p></div>'
            f'<div><h2>{e(t["month"])}</h2><p>{e(t["monthp"])}</p><ul class="mo" id="months"></ul><p id="mnote"></p></div></section>'
            f'<section class="acts"><h2>{e(t["acts"])}</h2><div><button type="button" class="main" id="save">{e(t["save"])}</button><button type="button" id="link">{e(t["link"])}</button><button type="button" id="copy">{e(t["copy"])}</button>'
            f'<button type="button" id="csv">{e(t["csv"])}</button><button type="button" id="print">{e(t["print"])}</button></div><p class="done" id="done" role="status"></p></section>'
            f'<section class="cmp" id="cmpbox" hidden><h2>{e(t["cmp"])}</h2><p>{e(t["cmpp"])}</p><div class="sc" tabindex="0" role="group" aria-label="{e(t["cmp"])}"><table><tbody id="cmp"></tbody></table></div></section>'
            f'<section class="askb"><h2>{e(t["ask"])}</h2><p>{e(t["askp"])}</p><a class="btnl main" id="send" href="{LINKEDIN}" target="_blank" rel="noopener">{e(t["send"])}</a></section>'
            f'<details class="howb"><summary>{e(t["how"])}</summary><ul>{"".join(f"<li>{e(x)}</li>" for x in t["howl"])}</ul></details>'
            f'<p class="nt">{e(t["note"])} <a href="{REPO}">{e(t["code"])}</a>. {e(t["prices"])}, <a href="https://www.smard.de/en">SMARD.de</a>, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</p></div>')


def pages():
    return [(SLUG, c, T[c]["title"], T[c]["desc"], main) for c in CODES]
