"""C26 to C30: a sixth set of independent studies with questions about the energy change in Lusatia, in English, German, Italian and Punjabi.

Every calculated number on the page is read from studies/c26-c30/data/results.json and checks.json.
No affiliation with the named companies and no endorsement. No logos, no copied press text.
"""

import json
from pathlib import Path

from batch import num
from companies import T as ONE
from companies2 import companies2
from companies3 import companies3
from studyset import Studies

DATA = Path(__file__).parent.parent / "studies" / "c26-c30" / "data"
R = json.loads((DATA / "results.json").read_text(encoding="utf-8"))
CHECKS = json.loads((DATA / "checks.json").read_text(encoding="utf-8"))
IDS = ["C26", "C27", "C28", "C29", "C30"]
EVIDENCE = {
    **dict.fromkeys(IDS, "fanw"),
    "C27": "fmanw",
    "C28": "fmanw",
}  # only these two use SMARD prices
SOURCES = (
    "https://www.smard.de/en",
    "https://open-meteo.com/en/docs/historical-weather-api",
    "https://www.volksstimme.de/panorama/leag-gewinnt-zuschlag-fur-sieben-gaskraftwerks-projekte-4349786",
    "https://ted.europa.eu/en/notice/36238-2026/pdf",
    "https://www.ihk.de/cottbus/presse/pressemitteilungen/lausitz-droht-bei-wasserstoff-abgehaengt-zu-werden-7096058",
    "https://www.leag.de/en/gigawattfactory/batteriespeicher/gigabatteries/",
    "https://www.bundeswirtschaftsministerium.de/Redaktion/DE/Pressemitteilungen/2025/11/20251118-europaeische-kommission-genehmigt-zahlungen-fuer-kohleausstieg-der-leag.html",
)
RELATED = {
    "C26": (companies3, "C13"),
    "C27": (companies3, "C11"),
    "C28": (companies2, "C10"),
    "C29": (companies3, "C14"),
}
c26, c27, c28, c29, c30 = (R[i] for i in IDS)
one, two = c26["times"]["1.0"], c26["times"]["2.0"]
heat, small, big = c27["stores"], c29["sizes"]["1.0"], c29["sizes"]["2.0"]
low, gone = c30["hoped_2_got_0"], c30["taken_100"]
N = {
    "mw1": (one["mw"], 0),
    "mw2": (two["mw"], 0),
    "part": (one["share"] * 100, 0),
    "h1": (one["full_hours"], 0),
    "h2": (two["full_hours"], 0),
    "burn": (one["h2_t"], 0),
    "q0": (heat["0"]["share_power"] * 100, 0),
    "q6": (heat["600"]["share_power"] * 100, 0),
    "e0": (heat["0"]["eur_mwh"], 0),
    "e6": (heat["600"]["eur_mwh"], 0),
    "gas": (c27["gas_only_eur_mwh"], 0),
    "less": (heat["600"]["eur_mwh"] - heat["1200"]["eur_mwh"], 1),
    "gwh": (c27["heat_mwh"] / 1000, 0),
    "fee": (c27["fee_30"]["600"]["share_power"] * 100, 0),
    "w9": (c28["break_even"]["9.0"], 1),
    "w7": (c28["break_even"]["7.0"], 1),
    "own": (c28["own_million"], 0),
    "road": (c28["trailers_million"], 0),
    "emw": (c28["mw"], 1),
    "n1": (small["no_battery"] * 100, 1),
    "n2": (big["no_battery"] * 100, 0),
    "b2": (big["battery"] * 100, 0),
    "eh": (big["ely_hours"], 0),
    "et": (big["h2_t"], 0),
    "pay": (c30["pay"]["0.01"], 0),
    "soon": (c30["early"], 0),
    "year": (low["year"], None),
    "open": (gone["open"], 0),
}

T = {
    "en": {
        "h": "Questions about the energy change in Lusatia",
        "title": "C26 to C30: questions about the energy change in Lusatia",
        "intro": "This is the sixth set of questions. They come from Lusatia, the coal region around Cottbus where I study: a backup plant for calm weeks, heat from cheap power, waiting for a hydrogen pipeline, a battery behind one cable and saving for the land after the mines. I answered them with small models of my own. I have no affiliation with the companies, and they have not endorsed this work.",
        "desc": "Five independent small models about Lusatia: a backup plant for calm weeks, heat for a town from cheap power, waiting for a hydrogen pipeline, a battery behind one cable and saving for the land after the mines.",
        "C26": (
            "A backup plant for calm, dark weeks",
            "LEAG has won public tenders for gas power plants, which must be climate neutral by 2045. Suppose wind and solar plants near Cottbus make as much energy per year as a steady user of 100 MW needs. How large must the backup plant be?",
            "{mw1} MW, even with a battery for 4 hours. It supplies only {part} % of the energy and runs {h1} full hours. With twice as much wind and sun it still needs {mw2} MW, but runs only {h2} full hours. Backup is about power, not about energy.",
            "MW of backup, by energy from wind and sun. Grey: the steady need",
            "Half of the energy comes from wind and half from the sun, with the weather of 2025. Burning only hydrogen would take {burn} t per year, if the plant turns 58 % of it into power (assumed). The size is the smallest possible one, because the model knows the weather in advance and has no outages. Costs, imports and the power grid are left out. Not all plants of LEAG are in Lusatia, and this is not a plan of LEAG.",
        ),
        "C27": (
            "Heat for a town from cheap power",
            "Cottbus is looking for a company to build a heat pump of about 35 MW that uses lake water. What could a simple electric boiler do for a town of this size, if it only runs when power is cheaper than gas?",
            "An electric boiler with 120 MW supplies {q0} % of the heat of 2025. With a hot water store for 600 MWh it is {q6} %, and the cost of energy falls from {e0} to {e6} EUR per MWh of heat. Gas alone costs {gas} EUR. A store twice as large brings only {less} EUR more.",
            "Share of the heat that comes from power, by size of the store",
            "The town is made up: 190 MW on the coldest day of 2025 and {gwh} GWh per year. The size of the boiler is my assumption too. Gas costs 35 EUR/MWh, CO₂ 80 EUR/t and power the market price without fees. With 30 EUR/MWh of fees the share with the store falls to {fee} %. All prices are known in advance. The heat pump itself and the cost of the plants are left out. This is not the plan of the town.",
        ),
        "C28": (
            "Waiting for the hydrogen pipeline",
            "The chamber of industry and commerce in Cottbus names 2034 as the earliest year for a hydrogen pipeline to Spreetal. Should a factory that needs 1,000 t per year bring hydrogen by road until then, or build its own electrolyzer?",
            "It depends on the price by road. At 9 EUR/kg the own plant is cheaper if the pipeline takes longer than {w9} years. At 7 EUR/kg it takes {w7} years, longer than the 8 years until 2034. With 9 EUR/kg and a pipeline in 2034, 20 years of hydrogen cost {own} instead of {road} million EUR in the money of today.",
            "Years without a pipeline after which the own plant is cheaper, by price of hydrogen by road",
            "Assumed: an electrolyzer with {emw} MW that runs all year at the mean power price of 2025 without fees, 2,000 EUR per kW, 7 % interest and 5 EUR/kg by pipeline. Once the pipeline is there, the factory uses it. Power from the market is not automatically green power. The hydrogen prices by road and by pipeline are my assumptions, not offers.",
        ),
        "C29": (
            "Wind, sun and a battery behind one cable",
            "LEAG describes a battery with 400 MW and 1,600 MWh in Boxberg. If wind and solar plants share a grid connection of 1,000 MW, how much power can they not deliver, and how much of it does such a battery save?",
            "With 1,000 MW of wind and 1,500 MW of solar plants almost nothing is lost, only {n1} %. With twice as many plants it is {n2} %, and the battery lowers this to {b2} %. Electrolyzers with 100 MW that only use the rest run {eh} full hours per year and make {et} t of hydrogen.",
            "Share of the power that finds no way out, with twice as many plants",
            "The size of the connection and of the wind and solar plants is assumed, the weather is that of Cottbus in 2025. The battery takes every surplus and gives it back as early as possible. It does not trade on the market, although a real battery would mostly do that. Costs are left out. This is not a model of the real site.",
        ),
        "C30": (
            "Saving for the land after the mines",
            "After the last coal is dug, the land of the mines must be restored for decades. In Brandenburg and Saxony, separate funds save for this. How much must be paid in per year, and how sensitive is such a fund?",
            "For every 1,000 million EUR of work from 2039 to 2068, {pay} million EUR per year from 2026 to 2038 are enough, if the fund earns 1 % above inflation. If mining ends in 2034, it is {soon} million per year. A fund that was planned with 2 % and earns nothing above inflation is empty in {year}. If 100 million are taken out in 2032 for other investments, {open} million of work stay unpaid.",
            "Million EUR per year for 1,000 million EUR of work, by return above inflation",
            "1,000 million EUR is a unit for the calculation and not an estimate of the real cost. All amounts are in the money of today. Assumed: equal payments, the same amount of work in every year and the same return in every year. I did not use the contracts of the real funds, and the result says nothing about whether they hold enough money.",
        ),
        "b26": ["Steady need", "As much as needed", "{} times as much"],
        "b27": ["No store", "{} MWh"],
        "b28": "{} EUR/kg",
        "b29": ["No battery", "With battery", "And electrolyzers"],
        "b30": "{} %",
        "open": "Open studies C26 to C30",
        "chkT": "{n} comparisons, {ok} passed, {bad} failed. The models were calculated a second time with GAMS, with two different solvers.",
        "licT": "My code and text: MIT licence. Power prices: Bundesnetzagentur, SMARD.de, CC BY 4.0. Weather: ERA5 from Copernicus through Open-Meteo.com, CC BY 4.0. Company names only show where a question comes from. No affiliation or endorsement, no logos and no company data beyond public facts.",
        "s": [
            "Power prices: Bundesnetzagentur, SMARD.de",
            "Weather data: ERA5, Open-Meteo.com",
            "Tenders of LEAG and 2045: Volksstimme (German)",
            "Heat pump in Cottbus: EU tender",
            "Pipeline not before 2034: IHK Cottbus (German)",
            "400 MW and 1,600 MWh in Boxberg: LEAG",
            "Funds for the land after the mines: Federal Ministry for Economic Affairs (German)",
        ],
    },
    "de": {
        "h": "Fragen zur Energiewende in der Lausitz",
        "title": "C26 bis C30: Fragen zur Energiewende in der Lausitz",
        "intro": "Das ist die sechste Reihe mit Fragen. Sie kommen aus der Lausitz, dem Kohlerevier rund um Cottbus, wo ich studiere: ein Reservekraftwerk für windstille Wochen, Wärme aus billigem Strom, das Warten auf eine Wasserstoffleitung, eine Batterie hinter einem Kabel und das Sparen für das Land nach dem Tagebau. Ich habe sie mit eigenen kleinen Modellen beantwortet. Ich stehe mit den Unternehmen in keiner Verbindung, und sie haben diese Arbeit nicht empfohlen oder geprüft.",
        "desc": "Fünf unabhängige kleine Modelle zur Lausitz: ein Reservekraftwerk für windstille Wochen, Wärme für eine Stadt aus billigem Strom, das Warten auf eine Wasserstoffleitung, eine Batterie hinter einem Kabel und das Sparen für das Land nach dem Tagebau.",
        "C26": (
            "Ein Reservekraftwerk für dunkle, windstille Wochen",
            "LEAG hat bei Ausschreibungen Zuschläge für Gaskraftwerke bekommen, die bis 2045 klimaneutral werden müssen. Angenommen, Wind- und Solaranlagen bei Cottbus machen im Jahr so viel Energie, wie ein Abnehmer mit gleichmäßig 100 MW braucht. Wie groß muss das Reservekraftwerk sein?",
            "{mw1} MW, selbst mit einer Batterie für 4 Stunden. Es liefert nur {part} % der Energie und läuft {h1} Volllaststunden. Mit doppelt so viel Wind und Sonne braucht es immer noch {mw2} MW, läuft aber nur {h2} Volllaststunden. Bei der Reserve geht es um Leistung, nicht um Energie.",
            "MW Reserve, nach Energie aus Wind und Sonne. Grau: der gleichmäßige Bedarf",
            "Die Hälfte der Energie kommt vom Wind und die Hälfte von der Sonne, mit dem Wetter von 2025. Nur mit Wasserstoff wären es {burn} t pro Jahr, wenn das Kraftwerk 58 % davon in Strom umwandelt (angenommen). Das ist die kleinste mögliche Größe, denn das Modell kennt das Wetter im Voraus und hat keine Ausfälle. Kosten, Importe und das Stromnetz fehlen. Nicht alle Kraftwerke von LEAG stehen in der Lausitz, und das ist kein Plan von LEAG.",
        ),
        "C27": (
            "Wärme für eine Stadt aus billigem Strom",
            "Cottbus sucht ein Unternehmen, das eine Wärmepumpe mit rund 35 MW baut, die Seewasser nutzt. Was könnte ein einfacher Elektrokessel für eine Stadt dieser Größe leisten, wenn er nur läuft, solange Strom günstiger als Gas ist?",
            "Ein Elektrokessel mit 120 MW liefert {q0} % der Wärme von 2025. Mit einem Heißwasserspeicher für 600 MWh sind es {q6} %, und die Energiekosten sinken von {e0} auf {e6} EUR pro MWh Wärme. Gas allein kostet {gas} EUR. Ein doppelt so großer Speicher spart nur {less} EUR mehr.",
            "Anteil der Wärme aus Strom, nach Größe des Speichers",
            "Die Stadt ist erfunden: 190 MW am kältesten Tag von 2025 und {gwh} GWh pro Jahr. Auch die Größe des Kessels ist meine Annahme. Gas kostet 35 EUR/MWh, CO₂ 80 EUR/t und Strom den Marktpreis ohne Entgelte. Mit 30 EUR/MWh Entgelten sinkt der Anteil mit Speicher auf {fee} %. Alle Preise sind im Voraus bekannt. Die Wärmepumpe selbst und die Kosten der Anlagen fehlen. Das ist nicht der Plan der Stadt.",
        ),
        "C28": (
            "Warten auf die Wasserstoffleitung",
            "Die IHK Cottbus nennt 2034 als frühestes Jahr für eine Wasserstoffleitung nach Spreetal. Soll eine Fabrik, die 1 000 t pro Jahr braucht, den Wasserstoff bis dahin auf der Straße holen oder einen eigenen Elektrolyseur bauen?",
            "Das hängt vom Preis auf der Straße ab. Bei 9 EUR/kg ist die eigene Anlage günstiger, wenn die Leitung länger als {w9} Jahre auf sich warten lässt. Bei 7 EUR/kg dauert es {w7} Jahre, länger als die 8 Jahre bis 2034. Mit 9 EUR/kg und einer Leitung ab 2034 kostet der Wasserstoff für 20 Jahre {own} statt {road} Millionen EUR, in heutigem Geld.",
            "Jahre ohne Leitung, nach denen die eigene Anlage günstiger ist, nach Preis auf der Straße",
            "Angenommen: ein Elektrolyseur mit {emw} MW, der das ganze Jahr zum mittleren Strompreis von 2025 ohne Entgelte läuft, 2 000 EUR pro kW, 7 % Zinsen und 5 EUR/kg über die Leitung. Sobald die Leitung da ist, nutzt die Fabrik sie. Strom vom Markt ist nicht automatisch grüner Strom. Die Wasserstoffpreise auf der Straße und über die Leitung sind meine Annahmen, keine Angebote.",
        ),
        "C29": (
            "Wind, Sonne und eine Batterie hinter einem Kabel",
            "LEAG beschreibt eine Batterie mit 400 MW und 1 600 MWh in Boxberg. Wenn sich Wind- und Solaranlagen einen Netzanschluss mit 1 000 MW teilen, wie viel Strom können sie nicht liefern, und wie viel davon rettet eine solche Batterie?",
            "Mit 1 000 MW Wind- und 1 500 MW Solaranlagen geht fast nichts verloren, nur {n1} %. Mit doppelt so vielen Anlagen sind es {n2} %, und die Batterie senkt das auf {b2} %. Elektrolyseure mit 100 MW, die nur den Rest nutzen, laufen {eh} Volllaststunden pro Jahr und machen {et} t Wasserstoff.",
            "Anteil des Stroms, der nicht hinauskommt, mit doppelt so vielen Anlagen",
            "Die Größe des Anschlusses und der Wind- und Solaranlagen ist angenommen, das Wetter ist das von Cottbus 2025. Die Batterie nimmt jeden Überschuss auf und gibt ihn so früh wie möglich zurück. Sie handelt nicht am Markt, obwohl eine echte Batterie meistens genau das täte. Kosten fehlen. Das ist kein Modell des echten Standorts.",
        ),
        "C30": (
            "Sparen für das Land nach dem Tagebau",
            "Wenn die letzte Kohle gefördert ist, muss das Land der Tagebaue jahrzehntelang wiederhergestellt werden. In Brandenburg und Sachsen sparen dafür eigene Gesellschaften. Wie viel muss pro Jahr eingezahlt werden, und wie empfindlich ist ein solcher Topf?",
            "Für je 1 000 Millionen EUR an Arbeiten von 2039 bis 2068 reichen {pay} Millionen EUR pro Jahr von 2026 bis 2038, wenn das Geld 1 % über der Inflation bringt. Endet der Abbau schon 2034, sind es {soon} Millionen pro Jahr. Wer mit 2 % plant und nichts über der Inflation bekommt, steht {year} ohne Geld da. Werden 2032 für andere Investitionen 100 Millionen entnommen, bleiben Arbeiten für {open} Millionen unbezahlt.",
            "Millionen EUR pro Jahr für Arbeiten von 1 000 Millionen EUR, nach Rendite über der Inflation",
            "1 000 Millionen EUR sind eine Einheit für die Rechnung und keine Schätzung der echten Kosten. Alle Beträge sind in heutigem Geld. Angenommen: gleiche Einzahlungen, gleich viel Arbeit in jedem Jahr und jedes Jahr die gleiche Rendite. Die Verträge der echten Gesellschaften habe ich nicht verwendet, und das Ergebnis sagt nichts darüber, ob dort genug Geld liegt.",
        ),
        "b26": ["Gleichmäßiger Bedarf", "So viel wie nötig", "{}-mal so viel"],
        "b27": ["Ohne Speicher", "{} MWh"],
        "b28": "{} EUR/kg",
        "b29": ["Ohne Batterie", "Mit Batterie", "Und Elektrolyseure"],
        "b30": "{} %",
        "open": "Studien C26 bis C30 öffnen",
        "chkT": "{n} Vergleiche, {ok} bestanden, {bad} nicht bestanden. Die Modelle wurden mit GAMS ein zweites Mal gerechnet, mit zwei verschiedenen Solvern.",
        "licT": "Mein Code und Text: MIT-Lizenz. Strompreise: Bundesnetzagentur, SMARD.de, CC BY 4.0. Wetter: ERA5 von Copernicus über Open-Meteo.com, CC BY 4.0. Die Namen der Unternehmen zeigen nur, woher eine Frage kommt. Keine Verbindung, keine Empfehlung, keine Logos und keine Unternehmensdaten außer öffentlichen Fakten.",
        "s": [
            "Strompreise: Bundesnetzagentur, SMARD.de",
            "Wetterdaten: ERA5, Open-Meteo.com",
            "Zuschläge für LEAG und 2045: Volksstimme",
            "Wärmepumpe in Cottbus: EU-Ausschreibung (Englisch)",
            "Leitung nicht vor 2034: IHK Cottbus",
            "400 MW und 1 600 MWh in Boxberg: LEAG (Englisch)",
            "Geld für das Land nach dem Tagebau: Bundeswirtschaftsministerium",
        ],
    },
    "it": {
        "h": "Domande sulla transizione energetica in Lusazia",
        "title": "C26–C30: domande sulla transizione energetica in Lusazia",
        "intro": "È la sesta serie di domande. Vengono dalla Lusazia, la regione del carbone intorno a Cottbus, dove studio: una centrale di riserva per le settimane senza vento, calore da elettricità economica, l’attesa di una condotta di idrogeno, una batteria dietro un solo cavo e i risparmi per il territorio dopo le miniere. Ho risposto con miei piccoli modelli. Non ho legami con le aziende, che non hanno né approvato né verificato questo lavoro.",
        "desc": "Cinque piccoli modelli indipendenti sulla Lusazia: una centrale di riserva per le settimane senza vento, calore per una città da elettricità economica, l’attesa di una condotta di idrogeno, una batteria dietro un solo cavo e i risparmi per il territorio dopo le miniere.",
        "C26": (
            "Una centrale di riserva per le settimane buie e senza vento",
            "LEAG ha vinto gare pubbliche per centrali a gas che dovranno essere climaticamente neutre entro il 2045. Supponiamo che impianti eolici e solari vicino a Cottbus producano in un anno tanta energia quanta ne serve a un cliente costante da 100 MW. Quanto deve essere grande la centrale di riserva?",
            "{mw1} MW, anche con una batteria per 4 ore. Fornisce solo il {part} % dell’energia e funziona {h1} ore equivalenti. Con il doppio di vento e sole servono ancora {mw2} MW, ma per sole {h2} ore equivalenti. Nella riserva conta la potenza, non l’energia.",
            "MW di riserva, secondo l’energia da vento e sole. In grigio: il fabbisogno costante",
            "Metà dell’energia viene dal vento e metà dal sole, con il meteo del 2025. Usando solo idrogeno servirebbero {burn} t all’anno, se la centrale ne trasforma il 58 % in elettricità (ipotesi). È la dimensione più piccola possibile, perché il modello conosce il meteo in anticipo e non ha guasti. Mancano costi, importazioni e rete elettrica. Non tutte le centrali di LEAG sono in Lusazia, e questo non è un piano di LEAG.",
        ),
        "C27": (
            "Calore per una città da elettricità economica",
            "Cottbus cerca un’azienda che costruisca una pompa di calore da circa 35 MW che usa l’acqua di un lago. Che cosa potrebbe fare una semplice caldaia elettrica per una città di questa dimensione, se funziona solo quando l’elettricità costa meno del gas?",
            "Una caldaia elettrica da 120 MW fornisce il {q0} % del calore del 2025. Con un serbatoio di acqua calda da 600 MWh si arriva al {q6} %, e il costo dell’energia scende da {e0} a {e6} EUR per MWh di calore. Il solo gas costa {gas} EUR. Un serbatoio grande il doppio fa risparmiare solo {less} EUR in più.",
            "Quota del calore che viene dall’elettricità, secondo la dimensione del serbatoio",
            "La città è inventata: 190 MW nel giorno più freddo del 2025 e {gwh} GWh all’anno. Anche la dimensione della caldaia è una mia ipotesi. Il gas costa 35 EUR/MWh, la CO₂ 80 EUR/t e l’elettricità il prezzo di mercato senza oneri. Con 30 EUR/MWh di oneri la quota con il serbatoio scende al {fee} %. Tutti i prezzi sono noti in anticipo. Mancano la pompa di calore e i costi degli impianti. Non è il piano della città.",
        ),
        "C28": (
            "In attesa della condotta di idrogeno",
            "La camera di commercio di Cottbus indica il 2034 come primo anno possibile per una condotta di idrogeno fino a Spreetal. Una fabbrica che consuma 1 000 t all’anno deve far arrivare l’idrogeno su strada fino ad allora o costruire un proprio elettrolizzatore?",
            "Dipende dal prezzo su strada. A 9 EUR/kg l’impianto proprio costa meno se la condotta si fa attendere più di {w9} anni. A 7 EUR/kg servono {w7} anni, più degli 8 anni fino al 2034. Con 9 EUR/kg e una condotta dal 2034, l’idrogeno per 20 anni costa {own} invece di {road} milioni di EUR, in moneta di oggi.",
            "Anni senza condotta dopo i quali l’impianto proprio costa meno, secondo il prezzo su strada",
            "Ipotesi: un elettrolizzatore da {emw} MW che funziona tutto l’anno al prezzo medio dell’elettricità del 2025 senza oneri, 2 000 EUR per kW, 7 % di interessi e 5 EUR/kg con la condotta. Quando la condotta è pronta, la fabbrica la usa. L’elettricità del mercato non è automaticamente verde. I prezzi dell’idrogeno su strada e con la condotta sono mie ipotesi, non offerte.",
        ),
        "C29": (
            "Vento, sole e una batteria dietro un solo cavo",
            "LEAG descrive una batteria da 400 MW e 1 600 MWh a Boxberg. Se impianti eolici e solari condividono un allacciamento alla rete da 1 000 MW, quanta elettricità non possono consegnare, e quanta ne salva una batteria così?",
            "Con 1 000 MW di eolico e 1 500 MW di solare non si perde quasi nulla, solo lo {n1} %. Con il doppio degli impianti è il {n2} %, e la batteria riduce la perdita al {b2} %. Elettrolizzatori da 100 MW che usano solo il resto funzionano {eh} ore equivalenti all’anno e producono {et} t di idrogeno.",
            "Quota dell’elettricità che non trova uscita, con il doppio degli impianti",
            "La dimensione dell’allacciamento e degli impianti è ipotizzata, il meteo è quello di Cottbus nel 2025. La batteria prende ogni eccesso e lo restituisce appena possibile. Non lavora sul mercato, anche se una batteria reale farebbe soprattutto questo. Mancano i costi. Non è un modello del sito reale.",
        ),
        "C30": (
            "Risparmiare per il territorio dopo le miniere",
            "Dopo l’ultimo carbone, il territorio delle miniere va ripristinato per decenni. In Brandeburgo e in Sassonia ci sono fondi separati che risparmiano per questo. Quanto bisogna versare ogni anno, e quanto è sensibile un fondo così?",
            "Per ogni 1 000 milioni di EUR di lavori dal 2039 al 2068 bastano {pay} milioni di EUR all’anno dal 2026 al 2038, se il fondo rende l’1 % oltre l’inflazione. Se l’estrazione finisce nel 2034, sono {soon} milioni all’anno. Un fondo pianificato con il 2 % che non rende nulla oltre l’inflazione è vuoto nel {year}. Se nel 2032 si prelevano 100 milioni per altri investimenti, restano non pagati lavori per {open} milioni.",
            "Milioni di EUR all’anno per 1 000 milioni di EUR di lavori, secondo il rendimento oltre l’inflazione",
            "1 000 milioni di EUR sono un’unità di calcolo e non una stima del costo reale. Tutti gli importi sono in moneta di oggi. Ipotesi: versamenti uguali, la stessa quantità di lavori e lo stesso rendimento ogni anno. Non ho usato i contratti dei fondi reali, e il risultato non dice se contengono abbastanza denaro.",
        ),
        "b26": ["Fabbisogno costante", "Quanto ne serve", "{} volte tanto"],
        "b27": ["Senza serbatoio", "{} MWh"],
        "b28": "{} EUR/kg",
        "b29": ["Senza batteria", "Con batteria", "Ed elettrolizzatori"],
        "b30": "{} %",
        "open": "Apri gli studi C26–C30",
        "chkT": "{n} confronti, {ok} superati, {bad} non superati. I modelli sono stati calcolati una seconda volta con GAMS, con due solutori diversi.",
        "licT": "Il mio codice e il mio testo: licenza MIT. Prezzi dell’elettricità: Bundesnetzagentur, SMARD.de, CC BY 4.0. Meteo: ERA5 di Copernicus tramite Open-Meteo.com, CC BY 4.0. I nomi delle aziende indicano solo da dove viene la domanda. Nessun legame né approvazione, nessun logo e nessun dato aziendale oltre ai fatti pubblici.",
        "s": [
            "Prezzi dell’elettricità: Bundesnetzagentur, SMARD.de (inglese)",
            "Dati meteo: ERA5, Open-Meteo.com (inglese)",
            "Gare vinte da LEAG e 2045: Volksstimme (tedesco)",
            "Pompa di calore a Cottbus: gara UE (inglese)",
            "Condotta non prima del 2034: IHK Cottbus (tedesco)",
            "400 MW e 1 600 MWh a Boxberg: LEAG (inglese)",
            "Fondi per il territorio dopo le miniere: ministero federale dell’Economia (tedesco)",
        ],
    },
    "pa": {
        "h": "ਕੋਲੇ ਵਾਲੇ ਇਲਾਕੇ Lausitz ਬਾਰੇ ਪੰਜ ਸਵਾਲ",
        "title": "C26 ਤੋਂ C30: ਕੋਲੇ ਵਾਲੇ ਇਲਾਕੇ Lausitz ਬਾਰੇ ਪੰਜ ਸਵਾਲ",
        "intro": "ਪੰਜ ਹੋਰ ਸਵਾਲ, Cottbus ਦੇ ਆਲੇ-ਦੁਆਲੇ ਦੇ ਕੋਲੇ ਵਾਲੇ ਇਲਾਕੇ ’ਚੋਂ, ਜਿੱਥੇ ਮੈਂ ਪੜ੍ਹਦਾ: ਬਿਨਾਂ ਹਵਾ ਵਾਲੇ ਹਫ਼ਤਿਆਂ ਲਈ ਬਿਜਲੀ ਘਰ, ਸਸਤੀ ਬਿਜਲੀ ਤੋਂ ਗਰਮੀ, ਹਾਈਡ੍ਰੋਜਨ ਦੀ ਪਾਈਪ ਦੀ ਉਡੀਕ, ਇੱਕੋ ਤਾਰ ਪਿੱਛੇ ਬੈਟਰੀ ਤੇ ਖਾਣਾਂ ਤੋਂ ਬਾਅਦ ਜ਼ਮੀਨ ਲਈ ਪੈਸੇ ਜੋੜਨੇ। ਜਵਾਬ ਮੈਂ ਆਪਣੇ ਛੋਟੇ ਮਾਡਲਾਂ ਨਾਲ ਕੱਢੇ। ਮੇਰਾ ਇਨ੍ਹਾਂ ਕੰਪਨੀਆਂ ਨਾਲ ਕੋਈ ਸੰਬੰਧ ਨਹੀਂ ਤੇ ਨਾ ਹੀ ਉਨ੍ਹਾਂ ਨੇ ਇਹ ਕੰਮ ਪਰਖਿਆ।",
        "desc": "ਪੰਜ ਛੋਟੇ ਮਾਡਲ: ਬਿਨਾਂ ਹਵਾ ਵਾਲੇ ਹਫ਼ਤਿਆਂ ਲਈ ਬਿਜਲੀ ਘਰ, ਸਸਤੀ ਬਿਜਲੀ ਤੋਂ ਸ਼ਹਿਰ ਦੀ ਗਰਮੀ, ਹਾਈਡ੍ਰੋਜਨ ਦੀ ਪਾਈਪ ਦੀ ਉਡੀਕ, ਇੱਕੋ ਤਾਰ ਪਿੱਛੇ ਬੈਟਰੀ ਤੇ ਖਾਣਾਂ ਤੋਂ ਬਾਅਦ ਜ਼ਮੀਨ ਲਈ ਪੈਸੇ।",
        "C26": (
            "ਬਿਨਾਂ ਹਵਾ ਤੇ ਧੁੱਪ ਵਾਲੇ ਹਫ਼ਤਿਆਂ ਲਈ ਬਿਜਲੀ ਘਰ",
            "LEAG ਕੰਪਨੀ ਨੂੰ ਗੈਸ ਵਾਲੇ ਬਿਜਲੀ ਘਰ ਬਣਾਉਣ ਦੇ ਸਰਕਾਰੀ ਠੇਕੇ ਮਿਲੇ, ਜਿਹੜੇ 2045 ਤੱਕ ਧੂੰਏਂ ਵਾਲੀ ਗੈਸ ਤੋਂ ਮੁਕਤ ਹੋਣੇ ਚਾਹੀਦੇ। ਮੰਨ ਲਓ Cottbus ਕੋਲ ਪੌਣ ਚੱਕੀਆਂ ਤੇ ਸੋਲਰ ਪੈਨਲ ਸਾਲ ’ਚ ਓਨੀ ਬਿਜਲੀ ਬਣਾਉਂਦੇ ਜਿੰਨੀ ਹਰ ਘੰਟੇ 100 MW ਵਰਤਣ ਵਾਲੇ ਗਾਹਕ ਨੂੰ ਚਾਹੀਦੀ। ਫਿਰ ਪਿੱਛੇ ਖੜ੍ਹਾ ਬਿਜਲੀ ਘਰ ਕਿੰਨਾ ਵੱਡਾ ਚਾਹੀਦਾ?",
            "{mw1} MW ਦਾ, ਭਾਵੇਂ 4 ਘੰਟਿਆਂ ਦੀ ਬੈਟਰੀ ਵੀ ਲੱਗੀ ਹੋਵੇ। ਉਹ ਬਿਜਲੀ ਦਾ ਸਿਰਫ਼ {part} % ਦਿੰਦਾ ਤੇ ਪੂਰੀ ਤਾਕਤ ਉੱਤੇ {h1} ਘੰਟੇ ਚੱਲਦਾ। ਹਵਾ ਤੇ ਧੁੱਪ ਦੁੱਗਣੀ ਕਰ ਦੇਈਏ ਤਾਂ ਵੀ {mw2} MW ਚਾਹੀਦੇ, ਪਰ ਚੱਲਦਾ ਸਿਰਫ਼ {h2} ਘੰਟੇ। ਗੱਲ ਤਾਕਤ ਦੀ ਆ, ਬਿਜਲੀ ਦੀ ਮਾਤਰਾ ਦੀ ਨਹੀਂ।",
            "ਪਿੱਛੇ ਖੜ੍ਹੇ ਬਿਜਲੀ ਘਰ ਦੇ MW, ਹਵਾ ਤੇ ਧੁੱਪ ਦੀ ਬਿਜਲੀ ਮੁਤਾਬਕ। ਸਲੇਟੀ: ਗਾਹਕ ਦੀ ਲੋੜ",
            "ਅੱਧੀ ਬਿਜਲੀ ਹਵਾ ਤੋਂ ਤੇ ਅੱਧੀ ਧੁੱਪ ਤੋਂ, ਮੌਸਮ 2025 ਦਾ। ਸਿਰਫ਼ ਹਾਈਡ੍ਰੋਜਨ ਬਾਲੀਏ ਤਾਂ ਸਾਲ ਦੀ {burn} ਟਨ ਲੱਗਦੀ, ਜੇ ਬਿਜਲੀ ਘਰ ਉਹਦਾ 58 % ਬਿਜਲੀ ’ਚ ਬਦਲੇ (ਮੰਨਿਆ ਹੋਇਆ)। ਇਹ ਸਭ ਤੋਂ ਛੋਟਾ ਆਕਾਰ ਆ, ਕਿਉਂਕਿ ਮਾਡਲ ਨੂੰ ਮੌਸਮ ਪਹਿਲਾਂ ਪਤਾ ਤੇ ਕੁਝ ਖ਼ਰਾਬ ਨਹੀਂ ਹੁੰਦਾ। ਖ਼ਰਚਾ, ਬਾਹਰੋਂ ਆਉਂਦੀ ਬਿਜਲੀ ਤੇ ਤਾਰਾਂ ਨਹੀਂ ਗਿਣੀਆਂ। LEAG ਦੇ ਸਾਰੇ ਬਿਜਲੀ ਘਰ ਇਸ ਇਲਾਕੇ ’ਚ ਨਹੀਂ, ਤੇ ਇਹ LEAG ਦੀ ਯੋਜਨਾ ਨਹੀਂ।",
        ),
        "C27": (
            "ਸਸਤੀ ਬਿਜਲੀ ਤੋਂ ਸ਼ਹਿਰ ਦੀ ਗਰਮੀ",
            "Cottbus ਸ਼ਹਿਰ ਝੀਲ ਦੇ ਪਾਣੀ ਤੋਂ ਗਰਮੀ ਕੱਢਣ ਵਾਲਾ ਲਗਭਗ 35 MW ਦਾ ਹੀਟ ਪੰਪ ਲਵਾਉਣ ਲਈ ਕੰਪਨੀ ਲੱਭ ਰਿਹਾ। ਜੇ ਏਨੇ ਵੱਡੇ ਸ਼ਹਿਰ ’ਚ ਬਿਜਲੀ ਵਾਲਾ ਸਾਦਾ ਬਾਇਲਰ ਲੱਗੇ ਤੇ ਉਦੋਂ ਹੀ ਚੱਲੇ ਜਦੋਂ ਬਿਜਲੀ ਗੈਸ ਨਾਲੋਂ ਸਸਤੀ ਹੋਵੇ, ਤਾਂ ਕਿੰਨਾ ਕੰਮ ਸਾਰਦਾ?",
            "120 MW ਦਾ ਬਿਜਲੀ ਵਾਲਾ ਬਾਇਲਰ 2025 ਦੀ ਗਰਮੀ ਦਾ {q0} % ਦਿੰਦਾ। 600 MWh ਦੀ ਗਰਮ ਪਾਣੀ ਦੀ ਟੈਂਕੀ ਨਾਲ {q6} %, ਤੇ ਖ਼ਰਚਾ {e0} ਤੋਂ ਘਟ ਕੇ {e6} ਯੂਰੋ MWh ਰਹਿ ਜਾਂਦਾ। ਇਕੱਲੀ ਗੈਸ {gas} ਯੂਰੋ ਦੀ ਪੈਂਦੀ। ਦੁੱਗਣੀ ਵੱਡੀ ਟੈਂਕੀ ਨਾਲ ਸਿਰਫ਼ {less} ਯੂਰੋ ਹੋਰ ਬਚਦੇ।",
            "ਬਿਜਲੀ ਤੋਂ ਬਣੀ ਗਰਮੀ ਦਾ ਹਿੱਸਾ, ਟੈਂਕੀ ਦੇ ਆਕਾਰ ਮੁਤਾਬਕ",
            "ਸ਼ਹਿਰ ਮਨੋਂ ਬਣਾਇਆ: 2025 ਦੇ ਸਭ ਤੋਂ ਠੰਢੇ ਦਿਨ 190 MW ਤੇ ਸਾਲ ਦੀ {gwh} GWh। ਬਾਇਲਰ ਦਾ ਆਕਾਰ ਵੀ ਮੈਂ ਆਪ ਮੰਨਿਆ। ਗੈਸ 35 EUR/MWh, CO₂ 80 ਯੂਰੋ ਟਨ ਤੇ ਬਿਜਲੀ ਮੰਡੀ ਦੇ ਭਾਅ ਉੱਤੇ, ਕਿਰਾਏ ਤੋਂ ਬਿਨਾਂ। 30 EUR/MWh ਕਿਰਾਇਆ ਪਾਈਏ ਤਾਂ ਟੈਂਕੀ ਨਾਲ ਹਿੱਸਾ ਘਟ ਕੇ {fee} % ਰਹਿ ਜਾਂਦਾ। ਸਾਰੇ ਭਾਅ ਪਹਿਲਾਂ ਪਤਾ। ਹੀਟ ਪੰਪ ਤੇ ਮਸ਼ੀਨਾਂ ਦਾ ਖ਼ਰਚਾ ਨਹੀਂ ਗਿਣਿਆ। ਇਹ ਸ਼ਹਿਰ ਦੀ ਯੋਜਨਾ ਨਹੀਂ।",
        ),
        "C28": (
            "ਹਾਈਡ੍ਰੋਜਨ ਦੀ ਪਾਈਪ ਦੀ ਉਡੀਕ",
            "Cottbus ਦਾ ਵਪਾਰ ਮੰਡਲ ਕਹਿੰਦਾ ਕਿ Spreetal ਤੱਕ ਹਾਈਡ੍ਰੋਜਨ ਦੀ ਪਾਈਪ 2034 ਤੋਂ ਪਹਿਲਾਂ ਨਹੀਂ ਆਉਣੀ। ਜਿਹੜੀ ਫ਼ੈਕਟਰੀ ਨੂੰ ਸਾਲ ਦੀ 1,000 ਟਨ ਚਾਹੀਦੀ, ਉਹ ਓਦੋਂ ਤੱਕ ਟਰੱਕਾਂ ’ਚ ਮੰਗਵਾਏ ਜਾਂ ਆਪਣੀ ਮਸ਼ੀਨ ਲਾਵੇ?",
            "ਇਹ ਟਰੱਕਾਂ ਵਾਲੇ ਭਾਅ ਉੱਤੇ ਆ। 9 ਯੂਰੋ ਕਿਲੋ ਹੋਵੇ ਤਾਂ ਆਪਣੀ ਮਸ਼ੀਨ ਸਸਤੀ ਪੈਂਦੀ, ਜੇ ਪਾਈਪ ਨੂੰ {w9} ਸਾਲ ਤੋਂ ਵੱਧ ਲੱਗਣ। 7 ਯੂਰੋ ਕਿਲੋ ਹੋਵੇ ਤਾਂ {w7} ਸਾਲ ਲੱਗਦੇ, 2034 ਤੱਕ ਦੇ 8 ਸਾਲਾਂ ਤੋਂ ਵੀ ਵੱਧ। 9 ਯੂਰੋ ਕਿਲੋ ਤੇ 2034 ’ਚ ਪਾਈਪ ਹੋਵੇ ਤਾਂ 20 ਸਾਲਾਂ ਦੀ ਹਾਈਡ੍ਰੋਜਨ ਅੱਜ ਦੇ ਪੈਸਿਆਂ ’ਚ {road} ਦੀ ਥਾਂ {own} ਮਿਲੀਅਨ ਯੂਰੋ ਦੀ ਪੈਂਦੀ।",
            "ਪਾਈਪ ਤੋਂ ਬਿਨਾਂ ਕਿੰਨੇ ਸਾਲਾਂ ਬਾਅਦ ਆਪਣੀ ਮਸ਼ੀਨ ਸਸਤੀ, ਟਰੱਕਾਂ ਵਾਲੇ ਭਾਅ ਮੁਤਾਬਕ",
            "ਮੰਨਿਆ ਹੋਇਆ: {emw} MW ਦੀ ਮਸ਼ੀਨ ਸਾਰਾ ਸਾਲ 2025 ਦੇ ਔਸਤ ਬਿਜਲੀ ਭਾਅ ਉੱਤੇ ਚੱਲਦੀ, ਕਿਰਾਏ ਤੋਂ ਬਿਨਾਂ, ਮਸ਼ੀਨ 2,000 ਯੂਰੋ kW ਦੀ, ਵਿਆਜ 7 % ਤੇ ਪਾਈਪ ਵਾਲੀ ਹਾਈਡ੍ਰੋਜਨ 5 ਯੂਰੋ ਕਿਲੋ। ਪਾਈਪ ਆ ਜਾਵੇ ਤਾਂ ਫ਼ੈਕਟਰੀ ਉਹੀ ਵਰਤਦੀ। ਮੰਡੀ ਦੀ ਬਿਜਲੀ ਆਪਣੇ ਆਪ ਹਰੀ ਨਹੀਂ ਹੁੰਦੀ। ਟਰੱਕਾਂ ਤੇ ਪਾਈਪ ਵਾਲੇ ਭਾਅ ਮੈਂ ਆਪ ਮੰਨੇ, ਕਿਸੇ ਨੇ ਦਿੱਤੇ ਨਹੀਂ।",
        ),
        "C29": (
            "ਇੱਕੋ ਤਾਰ ਪਿੱਛੇ ਹਵਾ, ਧੁੱਪ ਤੇ ਬੈਟਰੀ",
            "LEAG ਕੰਪਨੀ Boxberg ’ਚ 400 MW ਤੇ 1,600 MWh ਦੀ ਬੈਟਰੀ ਬਾਰੇ ਦੱਸਦੀ। ਜੇ ਪੌਣ ਚੱਕੀਆਂ ਤੇ ਸੋਲਰ ਪੈਨਲ 1,000 MW ਦੀ ਇੱਕੋ ਤਾਰ ਨਾਲ ਜੁੜੇ ਹੋਣ, ਤਾਂ ਕਿੰਨੀ ਬਿਜਲੀ ਬਾਹਰ ਨਹੀਂ ਜਾ ਸਕਦੀ, ਤੇ ਇਹੋ ਜਿਹੀ ਬੈਟਰੀ ਉਹਦੇ ’ਚੋਂ ਕਿੰਨੀ ਬਚਾਉਂਦੀ?",
            "1,000 MW ਹਵਾ ਤੇ 1,500 MW ਸੋਲਰ ਨਾਲ ਲਗਭਗ ਕੁਝ ਨਹੀਂ ਗੁਆਚਦਾ, ਸਿਰਫ਼ {n1} %। ਦੁੱਗਣੇ ਲਾਈਏ ਤਾਂ {n2} %, ਤੇ ਬੈਟਰੀ ਇਹਨੂੰ ਘਟਾ ਕੇ {b2} % ਕਰ ਦਿੰਦੀ। ਬਾਕੀ ਬਚੀ ਬਿਜਲੀ ਉੱਤੇ 100 MW ਦੀਆਂ ਹਾਈਡ੍ਰੋਜਨ ਬਣਾਉਣ ਵਾਲੀਆਂ ਮਸ਼ੀਨਾਂ ਸਾਲ ’ਚ {eh} ਘੰਟੇ ਚੱਲਦੀਆਂ ਤੇ {et} ਟਨ ਹਾਈਡ੍ਰੋਜਨ ਬਣਾਉਂਦੀਆਂ।",
            "ਬਿਜਲੀ ਦਾ ਹਿੱਸਾ ਜਿਹੜਾ ਬਾਹਰ ਨਹੀਂ ਜਾਂਦਾ, ਦੁੱਗਣੀਆਂ ਚੱਕੀਆਂ ਤੇ ਪੈਨਲਾਂ ਨਾਲ",
            "ਤਾਰ, ਚੱਕੀਆਂ ਤੇ ਪੈਨਲਾਂ ਦਾ ਆਕਾਰ ਮੈਂ ਆਪ ਮੰਨਿਆ, ਮੌਸਮ Cottbus ਦਾ, 2025 ਦਾ। ਬੈਟਰੀ ਹਰ ਵਾਧੂ ਬਿਜਲੀ ਲੈ ਲੈਂਦੀ ਤੇ ਜਿੰਨੀ ਛੇਤੀ ਹੋ ਸਕੇ ਮੋੜ ਦਿੰਦੀ। ਉਹ ਮੰਡੀ ’ਚ ਵਪਾਰ ਨਹੀਂ ਕਰਦੀ, ਭਾਵੇਂ ਅਸਲੀ ਬੈਟਰੀ ਬਹੁਤਾ ਉਹੀ ਕਰਦੀ। ਖ਼ਰਚਾ ਨਹੀਂ ਗਿਣਿਆ। ਇਹ ਅਸਲੀ ਥਾਂ ਦਾ ਮਾਡਲ ਨਹੀਂ।",
        ),
        "C30": (
            "ਖਾਣਾਂ ਤੋਂ ਬਾਅਦ ਜ਼ਮੀਨ ਲਈ ਪੈਸੇ ਜੋੜਨੇ",
            "ਕੋਲਾ ਮੁੱਕਣ ਤੋਂ ਬਾਅਦ ਖਾਣਾਂ ਦੀ ਜ਼ਮੀਨ ਕਈ ਦਹਾਕੇ ਠੀਕ ਕਰਨੀ ਪੈਂਦੀ। ਜਰਮਨੀ ਦੇ Brandenburg ਤੇ Sachsen ਸੂਬਿਆਂ ’ਚ ਇਹਦੇ ਲਈ ਵੱਖਰੇ ਖਾਤੇ ’ਚ ਪੈਸੇ ਜੋੜੇ ਜਾਂਦੇ। ਸਾਲ ਦੇ ਕਿੰਨੇ ਪਾਉਣੇ ਚਾਹੀਦੇ, ਤੇ ਕਿਹੜੀ ਗੱਲ ਨਾਲ ਪੈਸੇ ਮੁੱਕ ਜਾਂਦੇ?",
            "2039 ਤੋਂ 2068 ਤੱਕ ਦੇ ਹਰ 1,000 ਮਿਲੀਅਨ ਯੂਰੋ ਦੇ ਕੰਮ ਲਈ 2026 ਤੋਂ 2038 ਤੱਕ ਸਾਲ ਦੇ {pay} ਮਿਲੀਅਨ ਯੂਰੋ ਕਾਫ਼ੀ, ਜੇ ਪੈਸਾ ਮਹਿੰਗਾਈ ਤੋਂ 1 % ਵੱਧ ਵਧੇ। ਕੋਲਾ 2034 ’ਚ ਹੀ ਬੰਦ ਹੋ ਜਾਵੇ ਤਾਂ ਸਾਲ ਦੇ {soon} ਮਿਲੀਅਨ। ਜੇ 2 % ਸੋਚ ਕੇ ਪੈਸੇ ਪਾਏ ਤੇ ਮਹਿੰਗਾਈ ਤੋਂ ਵੱਧ ਕੁਝ ਨਾ ਮਿਲਿਆ, ਤਾਂ ਖਾਤਾ {year} ’ਚ ਖ਼ਾਲੀ। ਜੇ 2032 ’ਚ ਹੋਰ ਕੰਮਾਂ ਲਈ 100 ਮਿਲੀਅਨ ਕੱਢ ਲਏ, ਤਾਂ {open} ਮਿਲੀਅਨ ਦੇ ਕੰਮ ਦੇ ਪੈਸੇ ਨਹੀਂ ਬਚਦੇ।",
            "1,000 ਮਿਲੀਅਨ ਯੂਰੋ ਦੇ ਕੰਮ ਲਈ ਸਾਲ ਦੇ ਮਿਲੀਅਨ ਯੂਰੋ, ਮਹਿੰਗਾਈ ਤੋਂ ਵੱਧ ਵਾਧੇ ਮੁਤਾਬਕ",
            "1,000 ਮਿਲੀਅਨ ਯੂਰੋ ਸਿਰਫ਼ ਹਿਸਾਬ ਲਈ, ਅਸਲੀ ਖ਼ਰਚੇ ਦਾ ਅੰਦਾਜ਼ਾ ਨਹੀਂ। ਸਾਰੀਆਂ ਰਕਮਾਂ ਅੱਜ ਦੇ ਪੈਸਿਆਂ ’ਚ। ਮੰਨਿਆ ਹੋਇਆ: ਹਰ ਸਾਲ ਬਰਾਬਰ ਪੈਸੇ, ਬਰਾਬਰ ਕੰਮ ਤੇ ਬਰਾਬਰ ਵਾਧਾ। ਅਸਲੀ ਖਾਤਿਆਂ ਦੇ ਕਾਗ਼ਜ਼ ਮੈਂ ਨਹੀਂ ਵਰਤੇ, ਤੇ ਇਹ ਨਤੀਜਾ ਇਹ ਨਹੀਂ ਦੱਸਦਾ ਕਿ ਉਨ੍ਹਾਂ ’ਚ ਪੈਸੇ ਕਾਫ਼ੀ ਨੇ ਜਾਂ ਨਹੀਂ।",
        ),
        "b26": ["ਗਾਹਕ ਦੀ ਲੋੜ", "ਲੋੜ ਜਿੰਨੀ", "{} ਗੁਣਾ"],
        "b27": ["ਟੈਂਕੀ ਬਿਨਾਂ", "{} MWh"],
        "b28": "{} ਯੂਰੋ ਕਿਲੋ",
        "b29": ["ਬੈਟਰੀ ਬਿਨਾਂ", "ਬੈਟਰੀ ਨਾਲ", "ਮਸ਼ੀਨਾਂ ਵੀ"],
        "b30": "{} %",
        "open": "C26 ਤੋਂ C30 ਖੋਲ੍ਹੋ",
        "chkT": "{n} ਮੁਕਾਬਲੇ, {ok} ਠੀਕ, {bad} ਗ਼ਲਤ। ਮਾਡਲ GAMS ’ਚ ਦੋ ਵੱਖਰੇ ਤਰੀਕਿਆਂ ਨਾਲ ਦੂਜੀ ਵਾਰ ਗਿਣੇ।",
        "licT": "ਮੇਰਾ ਕੋਡ ਤੇ ਲਿਖਤ: MIT ਲਾਇਸੰਸ। ਬਿਜਲੀ ਦੇ ਭਾਅ: Bundesnetzagentur, SMARD.de, CC BY 4.0। ਮੌਸਮ: Copernicus ਦਾ ERA5, Open-Meteo.com ਤੋਂ, CC BY 4.0। ਕੰਪਨੀਆਂ ਦੇ ਨਾਂ ਸਿਰਫ਼ ਇਹ ਦੱਸਦੇ ਕਿ ਸਵਾਲ ਕਿੱਥੋਂ ਆਇਆ। ਮੇਰਾ ਉਨ੍ਹਾਂ ਨਾਲ ਕੋਈ ਸੰਬੰਧ ਨਹੀਂ, ਕੋਈ ਲੋਗੋ ਨਹੀਂ ਤੇ ਛਪੀ ਜਾਣਕਾਰੀ ਤੋਂ ਬਿਨਾਂ ਕੋਈ ਅੰਕੜਾ ਨਹੀਂ।",
        "s": [
            "ਬਿਜਲੀ ਦੇ ਭਾਅ: Bundesnetzagentur, SMARD.de (ਅੰਗਰੇਜ਼ੀ)",
            "ਮੌਸਮ ਦੇ ਅੰਕੜੇ: ERA5, Open-Meteo.com (ਅੰਗਰੇਜ਼ੀ)",
            "LEAG ਦੇ ਠੇਕੇ ਤੇ 2045: Volksstimme (ਜਰਮਨ)",
            "Cottbus ਦਾ ਹੀਟ ਪੰਪ: EU ਦਾ ਟੈਂਡਰ (ਅੰਗਰੇਜ਼ੀ)",
            "ਪਾਈਪ 2034 ਤੋਂ ਪਹਿਲਾਂ ਨਹੀਂ: IHK Cottbus (ਜਰਮਨ)",
            "Boxberg ਦੇ 400 MW ਤੇ 1,600 MWh: LEAG (ਅੰਗਰੇਜ਼ੀ)",
            "ਖਾਣਾਂ ਤੋਂ ਬਾਅਦ ਜ਼ਮੀਨ ਦੇ ਪੈਸੇ: ਜਰਮਨੀ ਦਾ ਆਰਥਿਕ ਮੰਤਰਾਲਾ (ਜਰਮਨ)",
        ],
    },
}
# badges and short labels are the same as for C01 to C05
SHARED = ("ev", "rel", "lim", "chk", "chkM", "cols", "lic", "src", "fig", "sources")
T = {
    code: {**{k: v for k, v in ONE[code].items() if k in SHARED}, **t}
    for code, t in T.items()
}


def bars(i, code):
    """Label, value, decimals, unit of every bar. A fifth entry makes the bar grey."""
    t = T[code]
    if i == "C26":
        name = t["b26"]
        return [
            (name[0], 100, 0, "", "grey"),
            (name[1], one["mw"], 0, ""),
            *(
                (name[2].format(num(float(k), code, d)), c26["times"][k]["mw"], 0, "")
                for k, d in (("1.5", 1), ("2.0", 0))
            ),
        ]
    if i == "C27":
        return [
            (
                t["b27"][1].format(num(int(k), code, 0)) if k != "0" else t["b27"][0],
                v["share_power"] * 100,
                0,
                " %",
                *(["grey"] if k == "0" else []),
            )
            for k, v in heat.items()
        ]
    if i == "C28":
        return [
            (t["b28"].format(num(float(k), code, 0)), v, 1, "")
            for k, v in c28["break_even"].items()
        ]
    if i == "C29":
        values = (big[k] * 100 for k in ("no_battery", "battery", "both"))
        return [
            (name, v, 0, " %", *(["grey"] if k == 0 else []))
            for k, (name, v) in enumerate(zip(t["b29"], values, strict=True))
        ]
    return [
        (t["b30"].format(num(float(k) * 100, code, 0)), v, 0, "")
        for k, v in c30["pay"].items()
    ]


companies6 = Studies(
    IDS,
    T,
    N,
    CHECKS,
    bars,
    EVIDENCE,
    "c26-c30",
    "company-questions-6",
    "companies-6",
    "company_batch6_lusatia.png",
    (1650, 1800),
    SOURCES,
    RELATED,
)
