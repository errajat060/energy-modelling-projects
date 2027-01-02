"""C01 to C05: five independent studies with questions from public hydrogen projects, in English, German, Italian and Punjabi.

Every calculated number on the page is read from studies/c01-c05/data/results.json and checks.json.
No affiliation with the named companies and no endorsement. No logos, no copied press text.
"""
import json
from pathlib import Path

from germany import germany
from studyset import Studies

DATA = Path(__file__).parent.parent / "studies" / "c01-c05" / "data"
R = json.loads((DATA / "results.json").read_text(encoding="utf-8"))
CHECKS = json.loads((DATA / "checks.json").read_text(encoding="utf-8"))
IDS = ["C01", "C02", "C03", "C04", "C05"]
EVIDENCE = {"C01": "fanw", "C02": "fmanw", "C03": "fanw", "C04": "fanw", "C05": "fanw"}
SOURCES = ("https://www.smard.de/en", "https://digitale-bibliothek.bsh.bund.de/viewer/fulltext/189920/9/", "https://www.rwe.com/en/press/rwe-generation/2026-08-04-get-h2-nukleus-gains-momentum/",
           "https://www.gasworld.com/story/siemens-energy-to-supply-280mw-electrolyser-to-german-hydrogen-project/2112847.article/", "https://www.energy.gov/eere/fuelcells/technical-targets-proton-exchange-membrane-electrolysis",
           "https://eurometal.net/thyssenkrupp-postpones-commissioning-of-duisburg-dri-plant-to-2029/", "https://www.midrex.com/direct-from-midrex/commentary/when-the-denominator-changes/",
           "https://www.ipcc-nggip.iges.or.jp/public/2006gl/vol2.html", "https://www.hydrogenfuelnews.com/snam-advances-1900-km-hydrogen-infrastructure/8575223", "https://www.argusmedia.com/en/news/2204950-european-gas-operators-expand-hydrogen-plan",
           "https://www.ess-news.com/2026/11/19/terna-sees-batteries-meeting-italys-flexibility-needs-despite-10-twh-curtailment/", "https://www.iea.org/commentaries/what-explains-the-cost-advantage-of-chinese-electrolysers",
           "https://www.eni.com/en-IT/media/press-release/2022/10/green-hydrogen-projects-gela-taranto.html", "https://observatory.clean-hydrogen.europa.eu/de-nora-italy-hydrogen-technologies-gigafactory-it17-0")
GIT = "https://github.com/errajat060/"
RELATED = {"C01": (germany, "P35"), "C02": (germany, "P34"), "C03": GIT + "hydrogen-dri-steel-balance", "C04": (germany, "P33"), "C05": GIT + "italy-h2-valley-rail-refueling-opt"}
farm, c2, c3, c4, c5 = R["C01"]["farms"], R["C02"], R["C03"], R["C04"], R["C05"]
six = c2["value"]["6"]["flex"]
N = {
    "d": (R["C01"]["demand_t_h"], 0), "s3": (farm["300"]["median_t"], 0), "s6": (farm["600"]["median_t"], 0), "lo": (farm["600"]["low_t"], 0), "hi": (farm["600"]["high_t"], 0), "days": (farm["600"]["median_days"], 0), "dir": (R["C01"]["direct"]["600"] * 100, 0),
    "m1": (R["C01"]["memory"]["0.95"], 0), "m2": (R["C01"]["memory"]["0.98"], 0),
    "save": ((1 - c2["curve"]["0.5"] / c2["curve"]["1.0"]) * 100, 0), "half": (c2["steady"]["0.5"]["total"], 2), "full": (c2["steady"]["1.0"]["total"], 2), "part": (six["part_hours"], 0), "run": (six["hours"], 0), "cheap": (c2["steady_best"]["60.0|100.0"] * 100, 0),
    "e120": (c3["breakeven_h2"]["35|120"], 1), "c4": (c3["breakeven_co2"]["4"], 0), "c5": (c3["breakeven_co2"]["5"], 0), "gaslo": (c3["breakeven_h2"]["25|120"], 1), "gashi": (c3["breakeven_h2"]["50|120"], 1), "y": (c3["contracts"]["350"]["first"], None), "y31": (c3["year_2031"]["5.0"], 0),
    "t2": (c4["flows"]["2"]["total"], 2), "t4": (c4["flows"]["4"]["total"], 2), "mw": (c4["flows"]["4"]["mw"], 0), "km": (c4["flows"]["4"]["km"], 0), "loss": (c4["flows"]["4"]["loss"] * 100, 0), "h5": (c4["hours_5000"], 2), "own": (c4["mw_per_1000_km_13gw"], 0),
    "only": (c5["size"]["1"]["eur_kg"], 1), "hrs": (c5["size"]["1"]["hours"], 0), "mixed": (c5["grid"]["80|3000"], 1), "lim": (c5["grid_limit"], 0), "p10": (c5["monte_carlo"]["p10"], 1), "p90": (c5["monte_carlo"]["p90"], 1),
}

T = {
    "en": {
        "h": "Questions about wind storage, stack wear and a long pipeline", "title": "C01 to C05: five questions behind public hydrogen projects",
        "intro": "Companies in Germany and Italy are planning electrolyzers, steel plants and pipelines. I took one question from each project and answered it with a small model of my own. I have no affiliation with these companies, and they have not endorsed this work.",
        "desc": "Five independent small models: a hydrogen store for wind power, part load and stack wear, hydrogen for steel, a long pipeline through Italy and hydrogen from surplus power.",
        "ev": {"f": "Public facts with sources", "m": "Measured prices, SMARD.de", "a": "Assumptions stated", "n": "No affiliation or endorsement", "w": "Working paper, not peer reviewed"},
        "C01": ("Wind power for a steady customer", "RWE is building 300 MW of electrolyzers in Lingen. If a plant of this size ran on wind power alone, how much hydrogen would have to be stored for a customer who takes {d} t every hour?",
                "With a 600 MW wind farm, {dir} % of the demand is met directly. For the rest the model needs a store of about {s6} t, enough for {days} days. With a 300 MW wind farm it is {s3} t.", "Store in t of hydrogen, by size of the wind farm",
                "The spread of the wind speed was measured at FINO1 in the North Sea. The order of the hours is made up: 20 random years gave {lo} to {hi} t. How long calm spells last is assumed, and it matters: the store changes from {m1} to {m2} t. The demand of {d} t per hour is also assumed. The real plant can buy power from the grid."),
        "C02": ("Full load or part load", "Siemens Energy is supplying 280 MW of PEM electrolyzers for a project in Emden. A plant like this needs less power per kg at half load. Is it worth running it slowly?",
                "Usually not. Half load saves {save} % of the electricity, but the stack wears out while making less hydrogen. Power and stack together cost {half} EUR/kg at half load and {full} EUR/kg at full load.", "EUR per kg for power and stack wear, power at 60 EUR/MWh",
                "Cell voltage and wear are values of the US Department of Energy for PEM, not of a manufacturer. Wear is counted per running hour. The stack is assumed to cost 500 EUR/kW. At 100 EUR/kW the best load would be {cheap} %. With the German prices of 2025 and hydrogen at 6 EUR/kg, part load was the best choice in {part} of {run} running hours."),
        "C03": ("From natural gas to hydrogen in a steel plant", "thyssenkrupp Steel is building a plant in Duisburg for 2.5 million t of iron per year. It is planned to start with natural gas. When does hydrogen cost the same?",
                "With gas at 35 EUR/MWh and CO₂ at 120 EUR/t, hydrogen may cost {e120} EUR/kg. If it costs 4 EUR/kg, CO₂ has to cost {c4} EUR/t, and at 5 EUR/kg {c5} EUR/t.", "CO₂ price in EUR/t at which hydrogen costs the same as gas",
                "Assumed: 60 kg of hydrogen per t of iron. With gas at 25 or 50 EUR/MWh, hydrogen may cost {gaslo} or {gashi} EUR/kg. In a second model I chose the years for ten-year contracts while hydrogen falls from 6 to 3.5 EUR/kg by 2043 and CO₂ rises to 350 EUR/t: the first contract is signed in {y}. These price paths are examples and not forecasts. Funding and free CO₂ allowances are left out."),
        "C04": ("A long hydrogen pipeline through Italy", "Snam is planning about 1,900 km of hydrogen pipelines in Italy, about 70 % of them former gas pipes. What does it cost to move the hydrogen, and where should the compressors stand?",
                "For 4 million t per year the model gives {t4} EUR/kg and {mw} MW of compressors, one station every {km} km. They use about {loss} % of the energy in the hydrogen. At 2 million t it is {t2} EUR/kg.", "EUR per kg over 1,900 km, by million t per year",
                "One straight pipe of 48 inch, 80 bar, full all year. If it is full for only 5,000 hours, the cost is {h5} EUR/kg. Assumed: 6 % interest, 40 years, power at 100 EUR/MWh and 15 million EUR per station on top of the machines. At 13 GW the model needs {own} MW of compressors per 1,000 km. The European Hydrogen Backbone published 190 to 330 MW, so my value is probably a little low."),
        "C05": ("Hydrogen from surplus power in Italy", "Terna expects that Italy will not be able to use 7.6 TWh of solar and wind power in 2030. What would hydrogen cost if it were made only from this free power?",
                "About {only} EUR/kg, although the power is free. The plant runs for only {hrs} full hours per year. With 3,000 extra hours of grid power at 80 EUR/MWh it drops to {mixed} EUR/kg.", "EUR per kg of hydrogen, 1 GW of electrolyzers",
                "Assumed: 2,000 EUR per kW, 7 % interest, 20 years and surplus in 1,500 hours per year. When I vary these, most results are between {p10} and {p90} EUR/kg. Grid power only helps if it costs less than {lim} EUR/MWh with all fees. In 2022 Enel and Eni announced electrolyzers in Gela and Taranto, and De Nora is building a factory for electrolyzers near Milan. They are two separate examples of the Italian market, and the model describes neither."),
        "b5": ["Surplus only", "+1,000 h grid", "+3,000 h grid", "+5,000 h grid"], "load": "{} % load", "rel": "Related work",
        "lim": "What is assumed", "chk": "How it was checked", "chkT": "{n} comparisons, {ok} passed, {bad} failed. The models were calculated a second time with GAMS and GNU Octave, and hydrogen was compared with CoolProp.",
        "chkM": ["MATLAB has not been run yet, so it is not counted as passed.", "I also ran the models in MATLAB."],
        "cols": ["Program", "Comparisons", "Passed"], "lic": "Licence and independence", "licT": "My code and text: MIT licence. Power prices: Bundesnetzagentur, SMARD.de, CC BY 4.0. Company names only show where a question comes from. No affiliation or endorsement, no logos and no company data beyond public facts.",
        "src": "Code and data on GitHub", "open": "Open the five studies", "fig": "All five results in one picture", "sources": "Sources",
        "s": ["Power prices: Bundesnetzagentur, SMARD.de", "Wind at FINO1: BSH", "Lingen: RWE", "280 MW for Emden: gasworld", "PEM values: US Department of Energy", "Duisburg plant: Eurometal", "Gas per t of iron: Midrex", "CO₂ of natural gas: IPCC", "1,900 km in Italy: Hydrogen Fuel News", "Pipeline costs: European Hydrogen Backbone, in Argus", "Surplus power in Italy: Terna, in ESS News", "Plant costs: IEA", "Gela and Taranto: Eni", "De Nora factory: European Hydrogen Observatory"],
    },
    "de": {
        "h": "Fragen zu Windspeichern, Stack-Alterung und einer langen Pipeline", "title": "C01 bis C05: fünf Fragen hinter öffentlichen Wasserstoffprojekten",
        "intro": "Unternehmen in Deutschland und Italien planen Elektrolyseure, Stahlwerke und Leitungen. Aus jedem Projekt habe ich eine Frage genommen und mit einem eigenen kleinen Modell beantwortet. Ich stehe mit diesen Unternehmen in keiner Verbindung, und sie haben diese Arbeit nicht empfohlen oder geprüft.",
        "desc": "Fünf unabhängige kleine Modelle: Speicher für Windstrom, Teillast und Stack-Alterung, Wasserstoff für Stahl, eine lange Leitung durch Italien und Wasserstoff aus Überschussstrom.",
        "ev": {"f": "Öffentliche Fakten mit Quellen", "m": "Gemessene Preise, SMARD.de", "a": "Annahmen genannt", "n": "Keine Verbindung, keine Empfehlung", "w": "Arbeitspapier, nicht begutachtet"},
        "C01": ("Windstrom für einen gleichmäßigen Abnehmer", "RWE baut in Lingen Elektrolyseure mit 300 MW. Angenommen, eine Anlage dieser Größe liefe nur mit Windstrom: Wie viel Wasserstoff müsste man speichern, damit ein Kunde jede Stunde {d} t bekommt?",
                "Mit einem Windpark von 600 MW werden {dir} % des Bedarfs direkt gedeckt. Für den Rest braucht das Modell einen Speicher von etwa {s6} t, das reicht für {days} Tage. Mit 300 MW Wind sind es {s3} t.", "Speicher in t Wasserstoff, nach Größe des Windparks",
                "Die Verteilung der Windgeschwindigkeit wurde an FINO1 in der Nordsee gemessen. Die Reihenfolge der Stunden ist erfunden: 20 zufällige Jahre ergaben {lo} bis {hi} t. Wie lange Flauten dauern, ist angenommen und wirkt stark: Der Speicher ändert sich von {m1} auf {m2} t. Auch der Bedarf von {d} t pro Stunde ist angenommen. Die echte Anlage kann Strom aus dem Netz kaufen."),
        "C02": ("Volllast oder Teillast", "Siemens Energy liefert PEM-Elektrolyseure mit 280 MW für ein Projekt in Emden. Bei halber Last braucht so eine Anlage weniger Strom pro kg. Lohnt es sich, sie langsam zu fahren?",
                "Meistens nicht. Halbe Last spart {save} % Strom, aber der Stack altert und liefert dabei weniger Wasserstoff. Strom und Stack kosten zusammen {half} EUR/kg bei halber und {full} EUR/kg bei voller Last.", "EUR pro kg für Strom und Stack-Alterung, Strom zu 60 EUR/MWh",
                "Zellspannung und Alterung sind Werte des US-Energieministeriums für PEM, nicht eines Herstellers. Die Alterung zählt pro Betriebsstunde. Für den Stack sind 500 EUR/kW angenommen. Bei 100 EUR/kW läge die beste Last bei {cheap} %. Mit den deutschen Preisen von 2025 und Wasserstoff zu 6 EUR/kg war Teillast in {part} von {run} Betriebsstunden die beste Wahl."),
        "C03": ("Von Erdgas zu Wasserstoff im Stahlwerk", "thyssenkrupp Steel baut in Duisburg eine Anlage für 2,5 Millionen t Eisen pro Jahr. Sie soll mit Erdgas starten. Wann kostet Wasserstoff gleich viel?",
                "Bei Gas zu 35 EUR/MWh und CO₂ zu 120 EUR/t darf Wasserstoff {e120} EUR/kg kosten. Kostet er 4 EUR/kg, muss CO₂ {c4} EUR/t kosten, bei 5 EUR/kg {c5} EUR/t.", "CO₂-Preis in EUR/t, bei dem Wasserstoff so viel kostet wie Gas",
                "Angenommen: 60 kg Wasserstoff pro t Eisen. Bei Gas zu 25 oder 50 EUR/MWh darf Wasserstoff {gaslo} oder {gashi} EUR/kg kosten. In einem zweiten Modell habe ich die Jahre für Zehnjahresverträge gewählt, während Wasserstoff bis 2043 von 6 auf 3,5 EUR/kg fällt und CO₂ auf 350 EUR/t steigt: Der erste Vertrag wird {y} geschlossen. Diese Preise sind Beispiele und keine Prognosen. Förderung und kostenlose CO₂-Zertifikate fehlen."),
        "C04": ("Eine lange Wasserstoffleitung durch Italien", "Snam plant in Italien etwa 1.900 km Wasserstoffleitungen, rund 70 % davon frühere Gasleitungen. Was kostet der Transport, und wo sollten die Verdichter stehen?",
                "Für 4 Millionen t pro Jahr ergibt das Modell {t4} EUR/kg und Verdichter mit {mw} MW, alle {km} km eine Station. Sie brauchen etwa {loss} % der Energie im Wasserstoff. Bei 2 Millionen t sind es {t2} EUR/kg.", "EUR pro kg über 1.900 km, nach Millionen t pro Jahr",
                "Eine gerade Leitung mit 48 Zoll, 80 bar, das ganze Jahr voll. Ist sie nur 5.000 Stunden voll, kostet es {h5} EUR/kg. Angenommen: 6 % Zins, 40 Jahre, Strom zu 100 EUR/MWh und 15 Millionen EUR pro Station zusätzlich zu den Maschinen. Bei 13 GW braucht das Modell {own} MW Verdichter pro 1.000 km. Das European Hydrogen Backbone nennt 190 bis 330 MW, mein Wert ist also wahrscheinlich etwas zu niedrig."),
        "C05": ("Wasserstoff aus Überschussstrom in Italien", "Terna erwartet, dass Italien 2030 etwa 7,6 TWh Solar- und Windstrom nicht nutzen kann. Was würde Wasserstoff kosten, der nur aus diesem kostenlosen Strom entsteht?",
                "Etwa {only} EUR/kg, obwohl der Strom nichts kostet. Die Anlage läuft nur {hrs} Volllaststunden pro Jahr. Mit 3.000 zusätzlichen Stunden Netzstrom zu 80 EUR/MWh sinken die Kosten auf {mixed} EUR/kg.", "EUR pro kg Wasserstoff, Elektrolyseure mit 1 GW",
                "Angenommen: 2.000 EUR pro kW, 7 % Zins, 20 Jahre und Überschuss in 1.500 Stunden pro Jahr. Ändere ich diese Werte, liegen die meisten Ergebnisse zwischen {p10} und {p90} EUR/kg. Netzstrom hilft nur, wenn er mit allen Abgaben weniger als {lim} EUR/MWh kostet. Enel und Eni haben 2022 Elektrolyseure in Gela und Taranto angekündigt, und De Nora baut bei Mailand eine Fabrik für Elektrolyseure. Das sind zwei getrennte Beispiele aus dem italienischen Markt, und das Modell beschreibt keines davon."),
        "b5": ["Nur Überschuss", "+1.000 h Netz", "+3.000 h Netz", "+5.000 h Netz"], "load": "{} % Last", "rel": "Verwandte Arbeit",
        "lim": "Was angenommen ist", "chk": "Wie geprüft wurde", "chkT": "{n} Vergleiche, {ok} bestanden, {bad} nicht bestanden. Die Modelle wurden mit GAMS und GNU Octave ein zweites Mal gerechnet, und Wasserstoff wurde mit CoolProp verglichen.",
        "chkM": ["MATLAB ist noch nicht gelaufen und zählt deshalb nicht als bestanden.", "Ich habe die Modelle auch in MATLAB gerechnet."],
        "cols": ["Programm", "Vergleiche", "Bestanden"], "lic": "Lizenz und Unabhängigkeit", "licT": "Mein Code und Text: MIT-Lizenz. Strompreise: Bundesnetzagentur, SMARD.de, CC BY 4.0. Die Namen der Unternehmen zeigen nur, woher eine Frage kommt. Keine Verbindung, keine Empfehlung, keine Logos und keine Unternehmensdaten außer öffentlichen Fakten.",
        "src": "Code und Daten auf GitHub", "open": "Die fünf Studien öffnen", "fig": "Alle fünf Ergebnisse in einem Bild (Englisch)", "sources": "Quellen",
        "s": ["Strompreise: Bundesnetzagentur, SMARD.de", "Wind an FINO1: BSH", "Lingen: RWE", "280 MW für Emden: gasworld", "PEM-Werte: US-Energieministerium", "Anlage in Duisburg: Eurometal", "Gas pro t Eisen: Midrex", "CO₂ von Erdgas: IPCC", "1.900 km in Italien: Hydrogen Fuel News", "Leitungskosten: European Hydrogen Backbone, bei Argus", "Überschussstrom in Italien: Terna, bei ESS News", "Anlagenkosten: IEA", "Gela und Taranto: Eni", "Fabrik von De Nora: European Hydrogen Observatory"],
    },
    "it": {
        "h": "Domande su accumulo eolico, usura e un lungo gasdotto", "title": "C01–C05: cinque domande dietro progetti pubblici sull’idrogeno",
        "intro": "Alcune aziende in Germania e in Italia progettano elettrolizzatori, acciaierie e condotte. Da ogni progetto ho preso una domanda e ho risposto con un mio piccolo modello. Non ho legami con queste aziende, che non hanno né approvato né verificato questo lavoro.",
        "desc": "Cinque piccoli modelli indipendenti: accumulo per l’eolico, carico parziale e usura, idrogeno per l’acciaio, una lunga condotta in Italia e idrogeno dall’elettricità in eccesso.",
        "ev": {"f": "Fatti pubblici con fonti", "m": "Prezzi misurati, SMARD.de", "a": "Ipotesi dichiarate", "n": "Nessun legame né approvazione", "w": "Articolo di lavoro, non sottoposto a revisione"},
        "C01": ("Energia eolica per un cliente costante", "RWE costruisce a Lingen elettrolizzatori per 300 MW. Se un impianto di questa taglia funzionasse solo con il vento, quanto idrogeno servirebbe in deposito per un cliente che ne prende {d} t ogni ora?",
                "Con un parco eolico da 600 MW il {dir} % della domanda è coperto direttamente. Per il resto il modello richiede un deposito di circa {s6} t, sufficiente per {days} giorni. Con 300 MW di eolico sono {s3} t.", "Deposito in t di idrogeno, secondo la taglia del parco eolico",
                "La distribuzione della velocità del vento è stata misurata a FINO1, nel Mare del Nord. L’ordine delle ore è inventato: 20 anni casuali hanno dato da {lo} a {hi} t. La durata dei periodi senza vento è un’ipotesi e pesa molto: il deposito passa da {m1} a {m2} t. Anche la domanda di {d} t all’ora è ipotizzata. L’impianto reale può comprare elettricità dalla rete."),
        "C02": ("Pieno carico o carico parziale", "Siemens Energy fornisce elettrolizzatori PEM per 280 MW a un progetto di Emden. A metà carico un impianto così consuma meno elettricità al kg. Conviene farlo andare piano?",
                "Di solito no. A metà carico si risparmia il {save} % di elettricità, ma lo stack si usura producendo meno idrogeno. Elettricità e stack insieme costano {half} EUR/kg a metà carico e {full} EUR/kg a pieno carico.", "EUR al kg per elettricità e usura dello stack, elettricità a 60 EUR/MWh",
                "Tensione di cella e usura sono valori del Dipartimento dell’Energia degli Stati Uniti per il PEM, non di un produttore. L’usura è contata per ora di funzionamento. Per lo stack si ipotizzano 500 EUR/kW. Con 100 EUR/kW il carico migliore sarebbe il {cheap} %. Con i prezzi tedeschi del 2025 e l’idrogeno a 6 EUR/kg, il carico parziale era la scelta migliore in {part} ore di funzionamento su {run}."),
        "C03": ("Dal gas naturale all’idrogeno in acciaieria", "thyssenkrupp Steel costruisce a Duisburg un impianto per 2,5 milioni di t di ferro all’anno. Dovrebbe partire con il gas naturale. Quando l’idrogeno costa lo stesso?",
                "Con il gas a 35 EUR/MWh e la CO₂ a 120 EUR/t, l’idrogeno può costare {e120} EUR/kg. Se costa 4 EUR/kg, la CO₂ deve costare {c4} EUR/t, e a 5 EUR/kg {c5} EUR/t.", "Prezzo della CO₂ in EUR/t a cui l’idrogeno costa come il gas",
                "Ipotesi: 60 kg di idrogeno per t di ferro. Con il gas a 25 o 50 EUR/MWh l’idrogeno può costare {gaslo} o {gashi} EUR/kg. In un secondo modello ho scelto gli anni per contratti di dieci anni, mentre l’idrogeno scende da 6 a 3,5 EUR/kg entro il 2043 e la CO₂ sale a 350 EUR/t: il primo contratto è firmato nel {y}. Questi prezzi sono esempi e non previsioni. Mancano gli incentivi e le quote gratuite di CO₂."),
        "C04": ("Una lunga condotta di idrogeno attraverso l’Italia", "Snam progetta in Italia circa 1.900 km di condotte per l’idrogeno, per circa il 70 % ex gasdotti. Quanto costa il trasporto e dove conviene mettere i compressori?",
                "Per 4 milioni di t all’anno il modello dà {t4} EUR/kg e {mw} MW di compressori, con una stazione ogni {km} km. Usano circa il {loss} % dell’energia dell’idrogeno. Con 2 milioni di t sono {t2} EUR/kg.", "EUR al kg su 1.900 km, per milioni di t all’anno",
                "Una condotta diritta da 48 pollici, 80 bar, piena tutto l’anno. Se è piena solo per 5.000 ore, il costo è {h5} EUR/kg. Ipotesi: interesse del 6 %, 40 anni, elettricità a 100 EUR/MWh e 15 milioni di EUR per stazione oltre alle macchine. A 13 GW il modello richiede {own} MW di compressori per 1.000 km. Lo European Hydrogen Backbone indica da 190 a 330 MW, quindi il mio valore è probabilmente un po’ basso."),
        "C05": ("Idrogeno dall’elettricità in eccesso in Italia", "Terna prevede che nel 2030 l’Italia non potrà usare 7,6 TWh di energia solare ed eolica. Quanto costerebbe l’idrogeno prodotto solo con questa elettricità gratuita?",
                "Circa {only} EUR/kg, anche se l’elettricità è gratuita. L’impianto lavora solo {hrs} ore equivalenti all’anno. Con 3.000 ore in più di elettricità di rete a 80 EUR/MWh si scende a {mixed} EUR/kg.", "EUR al kg di idrogeno, 1 GW di elettrolizzatori",
                "Ipotesi: 2.000 EUR per kW, interesse del 7 %, 20 anni ed eccesso in 1.500 ore all’anno. Cambiando questi valori, la maggior parte dei risultati è tra {p10} e {p90} EUR/kg. L’elettricità di rete aiuta solo se costa meno di {lim} EUR/MWh con tutti gli oneri. Nel 2022 Enel ed Eni hanno annunciato elettrolizzatori a Gela e Taranto, e De Nora costruisce una fabbrica di elettrolizzatori vicino a Milano. Sono due esempi separati del mercato italiano e il modello non descrive nessuno dei due."),
        "b5": ["Solo eccesso", "+1.000 h di rete", "+3.000 h di rete", "+5.000 h di rete"], "load": "Carico {} %", "rel": "Lavoro collegato",
        "lim": "Che cosa è ipotizzato", "chk": "Come è stato verificato", "chkT": "{n} confronti, {ok} superati, {bad} non superati. I modelli sono stati calcolati una seconda volta con GAMS e GNU Octave, e l’idrogeno è stato confrontato con CoolProp.",
        "chkM": ["MATLAB non è ancora stato eseguito e quindi non è contato come superato.", "Ho calcolato i modelli anche in MATLAB."],
        "cols": ["Programma", "Confronti", "Superati"], "lic": "Licenza e indipendenza", "licT": "Il mio codice e il mio testo: licenza MIT. Prezzi dell’elettricità: Bundesnetzagentur, SMARD.de, CC BY 4.0. I nomi delle aziende indicano solo da dove viene la domanda. Nessun legame né approvazione, nessun logo e nessun dato aziendale oltre ai fatti pubblici.",
        "src": "Codice e dati su GitHub", "open": "Apri i cinque studi", "fig": "Tutti e cinque i risultati in un’immagine (in inglese)", "sources": "Fonti",
        "s": ["Prezzi dell’elettricità: Bundesnetzagentur, SMARD.de", "Vento a FINO1: BSH", "Lingen: RWE", "280 MW per Emden: gasworld", "Valori PEM: Dipartimento dell’Energia USA", "Impianto di Duisburg: Eurometal", "Gas per t di ferro: Midrex", "CO₂ del gas naturale: IPCC", "1.900 km in Italia: Hydrogen Fuel News", "Costi delle condotte: European Hydrogen Backbone, in Argus", "Eccesso di elettricità in Italia: Terna, in ESS News", "Costi degli impianti: IEA", "Gela e Taranto: Eni", "Fabbrica De Nora: European Hydrogen Observatory"],
    },
    "pa": {
        "h": "ਹਵਾ ਦੀ ਬਿਜਲੀ ਸਾਂਭਣੀ, ਮਸ਼ੀਨ ਦੀ ਘਸਾਈ ਤੇ ਲੰਮੀ ਪਾਈਪ ਬਾਰੇ ਸਵਾਲ", "title": "C01 ਤੋਂ C05: ਵੱਡੀਆਂ ਕੰਪਨੀਆਂ ਦੇ ਕੰਮਾਂ ’ਚੋਂ ਪੰਜ ਸਵਾਲ",
        "intro": "ਜਰਮਨੀ ਤੇ ਇਟਲੀ ਦੀਆਂ ਕੰਪਨੀਆਂ ਹਾਈਡ੍ਰੋਜਨ ਬਣਾਉਣ ਵਾਲੀਆਂ ਮਸ਼ੀਨਾਂ, ਸਟੀਲ ਦੇ ਕਾਰਖ਼ਾਨੇ ਤੇ ਪਾਈਪਾਂ ਬਣਾ ਰਹੀਆਂ। ਮੈਂ ਹਰ ਕੰਮ ’ਚੋਂ ਇੱਕ ਸਵਾਲ ਲਿਆ ਤੇ ਆਪਣੇ ਛੋਟੇ ਮਾਡਲ ਨਾਲ ਜਵਾਬ ਕੱਢਿਆ। ਮੇਰਾ ਇਨ੍ਹਾਂ ਕੰਪਨੀਆਂ ਨਾਲ ਕੋਈ ਸੰਬੰਧ ਨਹੀਂ ਤੇ ਨਾ ਹੀ ਉਨ੍ਹਾਂ ਨੇ ਇਹ ਕੰਮ ਪਰਖਿਆ।",
        "desc": "ਪੰਜ ਛੋਟੇ ਮਾਡਲ: ਹਵਾ ਦੀ ਬਿਜਲੀ ਲਈ ਭੰਡਾਰ, ਮਸ਼ੀਨ ਹੌਲੀ ਜਾਂ ਤੇਜ਼, ਸਟੀਲ ਲਈ ਹਾਈਡ੍ਰੋਜਨ, ਇਟਲੀ ਦੀ ਲੰਮੀ ਪਾਈਪ ਤੇ ਵਾਧੂ ਬਿਜਲੀ ਤੋਂ ਹਾਈਡ੍ਰੋਜਨ।",
        "ev": {"f": "ਛਪੀ ਹੋਈ ਜਾਣਕਾਰੀ, ਸਰੋਤਾਂ ਨਾਲ", "m": "ਅਸਲੀ ਭਾਅ, SMARD.de", "a": "ਅੰਦਾਜ਼ੇ ਦੱਸੇ ਹੋਏ", "n": "ਕੰਪਨੀਆਂ ਨਾਲ ਕੋਈ ਸੰਬੰਧ ਨਹੀਂ", "w": "ਕੰਮ-ਪੇਪਰ, ਹੋਰ ਮਾਹਰਾਂ ਨੇ ਨਹੀਂ ਪਰਖਿਆ"},
        "C01": ("ਹਵਾ ਦੀ ਬਿਜਲੀ ਤੇ ਪੱਕਾ ਗਾਹਕ", "RWE ਕੰਪਨੀ Lingen ਸ਼ਹਿਰ ’ਚ 300 MW ਦੀਆਂ ਮਸ਼ੀਨਾਂ ਲਾ ਰਹੀ ਆ। ਜੇ ਏਡੀ ਮਸ਼ੀਨ ਸਿਰਫ਼ ਹਵਾ ਦੀ ਬਿਜਲੀ ਨਾਲ ਚੱਲੇ ਤੇ ਗਾਹਕ ਨੂੰ ਹਰ ਘੰਟੇ {d} ਟਨ ਹਾਈਡ੍ਰੋਜਨ ਚਾਹੀਦੀ ਹੋਵੇ, ਤਾਂ ਕਿੰਨੀ ਸਾਂਭ ਕੇ ਰੱਖਣੀ ਪਊ?",
                "600 MW ਦੀਆਂ ਪੌਣ-ਚੱਕੀਆਂ ਹੋਣ ਤਾਂ {dir} % ਲੋੜ ਸਿੱਧੀ ਪੂਰੀ ਹੋ ਜਾਂਦੀ। ਬਾਕੀ ਲਈ ਲਗਭਗ {s6} ਟਨ ਦਾ ਭੰਡਾਰ ਚਾਹੀਦਾ, ਜਿਹੜਾ {days} ਦਿਨ ਚੱਲਦਾ। 300 MW ਨਾਲ {s3} ਟਨ ਚਾਹੀਦਾ।", "ਭੰਡਾਰ ਟਨਾਂ ’ਚ, ਪੌਣ-ਚੱਕੀਆਂ ਦੇ ਆਕਾਰ ਮੁਤਾਬਕ",
                "ਹਵਾ ਦੀ ਰਫ਼ਤਾਰ ਸਮੁੰਦਰ ’ਚ FINO1 ਉੱਤੇ ਮਾਪੀ ਗਈ ਸੀ। ਘੰਟਿਆਂ ਦੀ ਤਰਤੀਬ ਮੈਂ ਕੰਪਿਊਟਰ ਨਾਲ ਬਣਾਈ: 20 ਵੱਖ-ਵੱਖ ਸਾਲਾਂ ’ਚ {lo} ਤੋਂ {hi} ਟਨ ਨਿਕਲਿਆ। ਹਵਾ ਕਿੰਨਾ ਚਿਰ ਬੰਦ ਰਹਿੰਦੀ, ਇਹ ਅੰਦਾਜ਼ਾ ਆ ਤੇ ਇਹਦੇ ਨਾਲ ਭੰਡਾਰ {m1} ਤੋਂ {m2} ਟਨ ਤੱਕ ਬਦਲਦਾ। ਹਰ ਘੰਟੇ {d} ਟਨ ਵੀ ਅੰਦਾਜ਼ਾ ਆ। ਅਸਲੀ ਕਾਰਖ਼ਾਨਾ ਹੋਰ ਬਿਜਲੀ ਵੀ ਖ਼ਰੀਦ ਸਕਦਾ।"),
        "C02": ("ਮਸ਼ੀਨ ਪੂਰੀ ਚਲਾਈਏ ਜਾਂ ਹੌਲੀ", "Siemens Energy ਕੰਪਨੀ Emden ਸ਼ਹਿਰ ਲਈ 280 MW ਦੀਆਂ ਮਸ਼ੀਨਾਂ ਦੇ ਰਹੀ ਆ। ਅੱਧੀ ਰਫ਼ਤਾਰ ਉੱਤੇ ਇੱਕ ਕਿਲੋ ਪਿੱਛੇ ਬਿਜਲੀ ਘੱਟ ਲੱਗਦੀ। ਕੀ ਹੌਲੀ ਚਲਾਉਣ ਦਾ ਫ਼ਾਇਦਾ?",
                "ਬਹੁਤੀ ਵਾਰ ਨਹੀਂ। ਅੱਧੀ ਰਫ਼ਤਾਰ ਨਾਲ {save} % ਬਿਜਲੀ ਬਚਦੀ, ਪਰ ਮਸ਼ੀਨ ਓਨੀ ਹੀ ਘਸਦੀ ਤੇ ਹਾਈਡ੍ਰੋਜਨ ਘੱਟ ਬਣਦੀ। ਬਿਜਲੀ ਤੇ ਘਸਾਈ ਮਿਲਾ ਕੇ ਅੱਧੀ ਰਫ਼ਤਾਰ ਉੱਤੇ {half} ਯੂਰੋ ਤੇ ਪੂਰੀ ਉੱਤੇ {full} ਯੂਰੋ ਕਿਲੋ ਦਾ ਖ਼ਰਚਾ।", "ਬਿਜਲੀ ਤੇ ਘਸਾਈ ਦਾ ਖ਼ਰਚਾ, ਯੂਰੋ ਪ੍ਰਤੀ ਕਿਲੋ",
                "ਮਸ਼ੀਨ ਦੇ ਅੰਕੜੇ ਅਮਰੀਕਾ ਦੇ ਊਰਜਾ ਵਿਭਾਗ ਦੇ ਆ, ਕਿਸੇ ਕੰਪਨੀ ਦੇ ਨਹੀਂ। ਘਸਾਈ ਚੱਲਣ ਦੇ ਘੰਟਿਆਂ ਨਾਲ ਗਿਣੀ ਆ। ਮੰਨਿਆ ਹੋਇਆ: ਬਿਜਲੀ 60 EUR/MWh ਤੇ ਮਸ਼ੀਨ ਦਾ ਮੁੱਖ ਹਿੱਸਾ 500 EUR/kW। ਜੇ ਇਹ 100 EUR/kW ਦਾ ਹੋਵੇ ਤਾਂ {cheap} % ਰਫ਼ਤਾਰ ਸਭ ਤੋਂ ਚੰਗੀ। ਜਰਮਨੀ ਦੇ 2025 ਦੇ ਭਾਅ ਤੇ 6 ਯੂਰੋ ਕਿਲੋ ਹਾਈਡ੍ਰੋਜਨ ਨਾਲ, {run} ’ਚੋਂ {part} ਘੰਟੇ ਹੌਲੀ ਚਲਾਉਣਾ ਚੰਗਾ ਸੀ।"),
        "C03": ("ਸਟੀਲ ਦੇ ਕਾਰਖ਼ਾਨੇ ’ਚ ਗੈਸ ਦੀ ਥਾਂ ਹਾਈਡ੍ਰੋਜਨ", "thyssenkrupp Steel ਕੰਪਨੀ Duisburg ਸ਼ਹਿਰ ’ਚ ਸਾਲ ਦਾ 25 ਲੱਖ ਟਨ ਲੋਹਾ ਬਣਾਉਣ ਵਾਲਾ ਕਾਰਖ਼ਾਨਾ ਲਾ ਰਹੀ ਆ। ਪਹਿਲਾਂ ਇਹ ਗੈਸ ਨਾਲ ਚੱਲਣਾ। ਹਾਈਡ੍ਰੋਜਨ ਕਦੋਂ ਓਨੇ ਦੀ ਪਊ?",
                "ਗੈਸ 35 EUR/MWh ਤੇ CO₂ 120 ਯੂਰੋ ਟਨ ਹੋਵੇ ਤਾਂ ਹਾਈਡ੍ਰੋਜਨ {e120} ਯੂਰੋ ਕਿਲੋ ਤੱਕ ਚੱਲ ਸਕਦੀ। ਜੇ ਇਹ 4 ਯੂਰੋ ਕਿਲੋ ਹੋਵੇ ਤਾਂ CO₂ {c4} ਯੂਰੋ ਟਨ ਹੋਣੀ ਚਾਹੀਦੀ, ਤੇ 5 ਯੂਰੋ ਉੱਤੇ {c5} ਯੂਰੋ।", "CO₂ ਦਾ ਭਾਅ (ਯੂਰੋ ਟਨ) ਜਿੱਥੇ ਹਾਈਡ੍ਰੋਜਨ ਤੇ ਗੈਸ ਬਰਾਬਰ",
                "ਮੰਨਿਆ ਹੋਇਆ: ਇੱਕ ਟਨ ਲੋਹੇ ਲਈ 60 ਕਿਲੋ ਹਾਈਡ੍ਰੋਜਨ। ਗੈਸ 25 ਜਾਂ 50 EUR/MWh ਹੋਵੇ ਤਾਂ ਹਾਈਡ੍ਰੋਜਨ {gaslo} ਜਾਂ {gashi} ਯੂਰੋ ਕਿਲੋ ਤੱਕ ਚੱਲ ਸਕਦੀ। ਦੂਜੇ ਮਾਡਲ ’ਚ ਦਸ ਸਾਲ ਦੇ ਸੌਦੇ ਆ: 2043 ਤੱਕ ਹਾਈਡ੍ਰੋਜਨ 6 ਤੋਂ 3.5 ਯੂਰੋ ਤੱਕ ਸਸਤੀ ਹੁੰਦੀ ਤੇ CO₂ 350 ਯੂਰੋ ਤੱਕ ਮਹਿੰਗੀ। ਪਹਿਲਾ ਸੌਦਾ {y} ’ਚ ਹੁੰਦਾ। ਇਹ ਭਾਅ ਮਿਸਾਲਾਂ ਆ, ਭਵਿੱਖਬਾਣੀ ਨਹੀਂ। ਸਰਕਾਰੀ ਮਦਦ ਵਿੱਚ ਨਹੀਂ।"),
        "C04": ("ਇਟਲੀ ’ਚ ਹਾਈਡ੍ਰੋਜਨ ਦੀ ਲੰਮੀ ਪਾਈਪ", "Snam ਕੰਪਨੀ ਇਟਲੀ ’ਚ ਲਗਭਗ 1,900 ਕਿਲੋਮੀਟਰ ਪਾਈਪਾਂ ਵਿਛਾਉਣ ਦੀ ਸੋਚ ਰਹੀ ਆ। 70 % ਪੁਰਾਣੀਆਂ ਗੈਸ ਪਾਈਪਾਂ ਹੋਣਗੀਆਂ। ਹਾਈਡ੍ਰੋਜਨ ਲੈ ਕੇ ਜਾਣ ਦਾ ਕਿੰਨਾ ਖ਼ਰਚਾ ਤੇ ਧੱਕਣ ਵਾਲੇ ਪੰਪ ਕਿੱਥੇ ਲੱਗਣ?",
                "ਸਾਲ ਦੀ 40 ਲੱਖ ਟਨ ਲਈ {t4} ਯੂਰੋ ਕਿਲੋ ਪਿੱਛੇ, ਤੇ ਹਰ {km} ਕਿਲੋਮੀਟਰ ਬਾਅਦ ਇੱਕ ਪੰਪ-ਘਰ, ਕੁੱਲ {mw} MW। ਪੰਪ ਹਾਈਡ੍ਰੋਜਨ ਦੀ ਲਗਭਗ {loss} % ਊਰਜਾ ਖਾਂਦੇ। 20 ਲੱਖ ਟਨ ਹੋਵੇ ਤਾਂ {t2} ਯੂਰੋ।", "1,900 ਕਿਲੋਮੀਟਰ ਦਾ ਖ਼ਰਚਾ ਯੂਰੋ ਪ੍ਰਤੀ ਕਿਲੋ, ਸਾਲ ਦੇ ਟਨਾਂ ਮੁਤਾਬਕ",
                "ਇੱਕ ਸਿੱਧੀ 48 ਇੰਚ ਦੀ ਪਾਈਪ, 80 bar, ਸਾਰਾ ਸਾਲ ਭਰੀ ਹੋਈ। ਜੇ ਸਿਰਫ਼ 5,000 ਘੰਟੇ ਭਰੀ ਰਹੇ ਤਾਂ {h5} ਯੂਰੋ ਕਿਲੋ। ਮੰਨਿਆ ਹੋਇਆ: 6 % ਵਿਆਜ, 40 ਸਾਲ, ਬਿਜਲੀ 100 EUR/MWh ਤੇ ਹਰ ਪੰਪ-ਘਰ ਲਈ 1.5 ਕਰੋੜ ਯੂਰੋ ਹੋਰ। 13 GW ਉੱਤੇ ਮਾਡਲ ਨੂੰ 1,000 ਕਿਲੋਮੀਟਰ ਪਿੱਛੇ {own} MW ਚਾਹੀਦੇ। ਛਪੇ ਹੋਏ ਅੰਕੜੇ 190 ਤੋਂ 330 MW ਦੱਸਦੇ, ਸੋ ਮੇਰਾ ਅੰਕੜਾ ਸ਼ਾਇਦ ਥੋੜ੍ਹਾ ਘੱਟ ਆ।"),
        "C05": ("ਇਟਲੀ ਦੀ ਵਾਧੂ ਬਿਜਲੀ ਤੋਂ ਹਾਈਡ੍ਰੋਜਨ", "ਇਟਲੀ ਦੀ ਬਿਜਲੀ ਕੰਪਨੀ Terna ਕਹਿੰਦੀ ਕਿ 2030 ’ਚ ਸੂਰਜ ਤੇ ਹਵਾ ਦੀ 7.6 TWh ਬਿਜਲੀ ਵਰਤੀ ਨਹੀਂ ਜਾਣੀ। ਸਿਰਫ਼ ਇਸ ਮੁਫ਼ਤ ਬਿਜਲੀ ਤੋਂ ਹਾਈਡ੍ਰੋਜਨ ਕਿੰਨੇ ਦੀ ਪਊ?",
                "ਲਗਭਗ {only} ਯੂਰੋ ਕਿਲੋ, ਭਾਵੇਂ ਬਿਜਲੀ ਮੁਫ਼ਤ ਆ। ਮਸ਼ੀਨ ਸਾਲ ’ਚ ਸਿਰਫ਼ {hrs} ਘੰਟੇ ਪੂਰੀ ਚੱਲਦੀ। 3,000 ਘੰਟੇ ਹੋਰ ਬਿਜਲੀ 80 EUR/MWh ਉੱਤੇ ਖ਼ਰੀਦੀਏ ਤਾਂ {mixed} ਯੂਰੋ ਕਿਲੋ।", "ਯੂਰੋ ਪ੍ਰਤੀ ਕਿਲੋ ਹਾਈਡ੍ਰੋਜਨ, 1 GW ਦੀਆਂ ਮਸ਼ੀਨਾਂ",
                "ਮੰਨਿਆ ਹੋਇਆ: 2,000 ਯੂਰੋ ਪ੍ਰਤੀ kW, 7 % ਵਿਆਜ, 20 ਸਾਲ ਤੇ ਸਾਲ ’ਚ 1,500 ਘੰਟੇ ਵਾਧੂ ਬਿਜਲੀ। ਇਹ ਬਦਲੀਏ ਤਾਂ ਬਹੁਤੇ ਜਵਾਬ {p10} ਤੋਂ {p90} ਯੂਰੋ ਦੇ ਵਿੱਚ ਆਉਂਦੇ। ਖ਼ਰੀਦੀ ਬਿਜਲੀ ਦਾ ਫ਼ਾਇਦਾ ਤਾਂ ਹੀ ਜੇ ਸਾਰੀਆਂ ਫ਼ੀਸਾਂ ਨਾਲ {lim} EUR/MWh ਤੋਂ ਸਸਤੀ ਹੋਵੇ। Enel ਤੇ Eni ਨੇ 2022 ’ਚ Gela ਤੇ Taranto ’ਚ ਮਸ਼ੀਨਾਂ ਲਾਉਣ ਦਾ ਐਲਾਨ ਕੀਤਾ ਸੀ, ਤੇ De Nora ਮਿਲਾਨ ਕੋਲ ਮਸ਼ੀਨਾਂ ਦੀ ਫ਼ੈਕਟਰੀ ਬਣਾ ਰਹੀ। ਇਹ ਦੋ ਵੱਖਰੀਆਂ ਮਿਸਾਲਾਂ ਆ, ਮਾਡਲ ਇਨ੍ਹਾਂ ਬਾਰੇ ਨਹੀਂ।"),
        "b5": ["ਸਿਰਫ਼ ਵਾਧੂ", "+1,000 ਘੰਟੇ", "+3,000 ਘੰਟੇ", "+5,000 ਘੰਟੇ"], "load": "{} % ਰਫ਼ਤਾਰ", "rel": "ਇਹਦੇ ਨਾਲ ਦਾ ਕੰਮ",
        "lim": "ਕੀ ਮੰਨਿਆ ਗਿਆ", "chk": "ਜਾਂਚ ਕਿਵੇਂ ਹੋਈ", "chkT": "{n} ਮੁਕਾਬਲੇ, {ok} ਠੀਕ, {bad} ਗ਼ਲਤ। ਮਾਡਲ GAMS ਤੇ GNU Octave ’ਚ ਦੂਜੀ ਵਾਰ ਗਿਣੇ ਤੇ ਹਾਈਡ੍ਰੋਜਨ ਦੇ ਅੰਕੜੇ CoolProp ਨਾਲ ਮਿਲਾਏ।",
        "chkM": ["MATLAB ਹਾਲੇ ਨਹੀਂ ਚਲਾਇਆ, ਇਸ ਕਰਕੇ ਉਹਨੂੰ ਠੀਕ ਨਹੀਂ ਗਿਣਿਆ।", "ਮੈਂ ਮਾਡਲ MATLAB ’ਚ ਵੀ ਗਿਣੇ।"],
        "cols": ["ਪ੍ਰੋਗਰਾਮ", "ਮੁਕਾਬਲੇ", "ਠੀਕ"], "lic": "ਲਾਇਸੰਸ", "licT": "ਮੇਰਾ ਕੋਡ ਤੇ ਲਿਖਤ: MIT ਲਾਇਸੰਸ। ਬਿਜਲੀ ਦੇ ਭਾਅ: Bundesnetzagentur, SMARD.de, CC BY 4.0। ਕੰਪਨੀਆਂ ਦੇ ਨਾਂ ਸਿਰਫ਼ ਇਹ ਦੱਸਦੇ ਕਿ ਸਵਾਲ ਕਿੱਥੋਂ ਆਇਆ। ਮੇਰਾ ਉਨ੍ਹਾਂ ਨਾਲ ਕੋਈ ਸੰਬੰਧ ਨਹੀਂ, ਕੋਈ ਲੋਗੋ ਨਹੀਂ ਤੇ ਛਪੀ ਜਾਣਕਾਰੀ ਤੋਂ ਬਿਨਾਂ ਕੋਈ ਅੰਕੜਾ ਨਹੀਂ।",
        "src": "GitHub ਉੱਤੇ ਕੋਡ ਤੇ ਡੇਟਾ", "open": "ਪੰਜੇ ਅਧਿਐਨ ਖੋਲ੍ਹੋ", "fig": "ਪੰਜੇ ਨਤੀਜੇ ਇੱਕ ਤਸਵੀਰ ’ਚ (ਅੰਗਰੇਜ਼ੀ)", "sources": "ਸਰੋਤ",
        "s": ["ਬਿਜਲੀ ਦੇ ਭਾਅ: Bundesnetzagentur, SMARD.de", "FINO1 ਦੀ ਹਵਾ: BSH", "Lingen: RWE", "Emden ਲਈ 280 MW: gasworld", "ਮਸ਼ੀਨ ਦੇ ਅੰਕੜੇ: ਅਮਰੀਕਾ ਦਾ ਊਰਜਾ ਵਿਭਾਗ", "Duisburg ਦਾ ਕਾਰਖ਼ਾਨਾ: Eurometal", "ਲੋਹੇ ਲਈ ਗੈਸ: Midrex", "ਗੈਸ ਦੀ CO₂: IPCC", "ਇਟਲੀ ਦੇ 1,900 ਕਿਲੋਮੀਟਰ: Hydrogen Fuel News", "ਪਾਈਪਾਂ ਦਾ ਖ਼ਰਚਾ: European Hydrogen Backbone, Argus ’ਚ", "ਇਟਲੀ ਦੀ ਵਾਧੂ ਬਿਜਲੀ: Terna, ESS News ’ਚ", "ਮਸ਼ੀਨਾਂ ਦਾ ਖ਼ਰਚਾ: IEA", "Gela ਤੇ Taranto: Eni", "De Nora ਦੀ ਫ਼ੈਕਟਰੀ: European Hydrogen Observatory"],
    },
}


def bars(i, code):
    """Label, value, decimals, unit of every bar. A fifth entry makes the bar grey."""
    t = T[code]
    if i == "C01":
        return [(f"{f} MW", v["median_t"], 0, " t") for f, v in farm.items()]
    if i == "C02":
        return [(t["load"].format(round(float(k) * 100)), v["total"], 2, "") for k, v in c2["steady"].items()]
    if i == "C03":
        return [(f"H₂ {k} EUR/kg", v, 0, "") for k, v in c3["breakeven_co2"].items()]
    if i == "C04":
        return [(f"{q} Mt", v["total"], 2, "") for q, v in c4["flows"].items()]
    return [(n, c5["grid"][f"80|{h}"], 1, "") for n, h in zip(t["b5"], (0, 1000, 3000, 5000))]


companies = Studies(IDS, T, N, CHECKS, bars, EVIDENCE, "c01-c05", "company-questions", "companies", "company_batch1_gate.png", (1650, 1800), SOURCES, RELATED)
