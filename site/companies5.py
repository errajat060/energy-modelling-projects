"""C21 to C25: a fifth set of independent studies with questions from public projects, in English, German, Italian and Punjabi.

Every calculated number on the page is read from studies/c21-c25/data/results.json and checks.json.
No affiliation with the named companies and no endorsement. No logos, no copied press text.
"""

import json
from pathlib import Path

from batch import num
from companies import T as ONE
from companies import companies
from companies2 import companies2
from companies4 import companies4
from studyset import Studies

DATA = Path(__file__).parent.parent / "studies" / "c21-c25" / "data"
R = json.loads((DATA / "results.json").read_text(encoding="utf-8"))
CHECKS = json.loads((DATA / "checks.json").read_text(encoding="utf-8"))
IDS = ["C21", "C22", "C23", "C24", "C25"]
EVIDENCE = {
    **dict.fromkeys(IDS, "fanw"),
    "C21": "fmanw",
    "C22": "fmanw",
}  # only these two use SMARD prices
SOURCES = (
    "https://www.smard.de/en",
    "https://open-meteo.com/en/docs/historical-weather-api",
    "https://www.basf.com/global/en/media/news-releases/2025/03/p-25-046",
    "https://www.gasworld.com/story/e-on-and-mm-neuss-commission-hydrogen-ready-chp-plant-in-germany/2161208.article/",
    "https://www.uniper.energy/about-uniper/projects/energy-transformation-hub-rhein-ruhr",
    "https://webbook.nist.gov/cgi/cbook.cgi?ID=C7664417&Type=JANAFG&Table=on",
    "https://www.eni.com/en-IT/media/press-release/2024/01/eni-moves-ahead-with-conversion-of-the-livorno-refinery-into-a-bio-refinery.html",
    "https://www.gasworld.com/story/rina-approves-saipems-subsea-hydrogen-pipeline-proposal/2113455.article/",
)
RELATED = {
    "C21": (companies2, "C07"),
    "C22": (companies2, "C06"),
    "C23": (companies4, "C16"),
    "C24": (companies2, "C09"),
    "C25": (companies, "C04"),
}
c21, c22, c23, c24, c25 = (R[i] for i in IDS)
near, far = c25["km"]["100"], c25["km"]["200"]
N = {
    "lim": (c21["limit"], 0),
    "ch": (c21["cheap_hours"], 0),
    "s0": (c21["ramps"]["1.0"]["saved"] / 1e6, 1),
    "s5": (c21["ramps"]["0.05"]["saved"] / 1e6, 1),
    "s1": (c21["ramps"]["0.01"]["saved"] / 1e6, 1),
    "a1": (c22["allowed"]["1000"], 1),
    "a4": (c22["allowed"]["4000"], 1),
    "a7": (c22["allowed"]["7000"], 1),
    "h3": (c22["hours"]["3.0"], 0),
    "p3": (c22["power_needed"]["3.0"], 0),
    "ins": (c23["inside"], 1),
    "best": (c23["left"]["ideal"], 1),
    "us": (c23["left"]["usual"], 1),
    "burn": (c23["burned"]["ideal"] * 100, 0),
    "heat": (c23["heat_kwh_kg"], 0),
    "days": (c23["store_days"], 0),
    "m0": (c24["mix"]["0"] * 100, 0),
    "m12": (c24["mix"]["12"] * 100, 0),
    "m24": (c24["mix"]["24"] * 100, 0),
    "mw": (c24["mix"]["168"] * 100, 0),
    "sun": (c24["sun_only"]["0"] * 100, 0),
    "air": (c24["wind_only"]["0"] * 100, 0),
    "el": (2 * c24["mean_mw"], 0),
    "td": (c24["store_t_day"], 0),
    "n": (near["mw_1000km"], 0),
    "f": (far["mw_1000km"], 0),
    "more": ((far["mw_1000km"] / near["mw_1000km"] - 1) * 100, 0),
    "rn": (near["room_hours_1000km"], 1),
    "rf": (far["room_hours_1000km"], 1),
    "half": (c25["half_flow"]["100"]["mw_1000km"], 0),
}

T = {
    "en": {
        "h": "Questions about slow plants, ammonia and long pipes",
        "title": "C21 to C25: questions about slow plants, ammonia and long pipes",
        "intro": "This is the fifth set of questions from projects in Germany and Italy: electrolyzers next to a slow gas reformer, a factory plant on hydrogen, hydrogen from ammonia, a refinery on wind and sun, and compressors for a long pipe. I answered them with small models of my own. I have no affiliation with the companies, and they have not endorsed this work.",
        "desc": "Five independent small models: an electrolyzer next to a slow reformer, a factory plant that burns only hydrogen, hydrogen from ammonia, a steady refinery on wind and sun, and compressors for a long pipe.",
        "C21": (
            "An electrolyzer next to a slow reformer",
            "BASF runs a 54 MW electrolyzer in Ludwigshafen. If such a plant works next to a reformer that uses natural gas and changes its output slowly, how much of the cheap power can it still use?",
            "Electrolysis is cheaper than the gas route below {lim} EUR/MWh, in {ch} hours of 2025. If the reformer can change at once, this saves {s0} million EUR per year. At 5 % per hour it is {s5} million, at 1 % only {s1} million.",
            "Million EUR saved per year, by how much the reformer can change per hour",
            "Assumed: a site that needs 3 t per hour, a reformer of the same size, gas at 35 EUR/MWh, CO₂ at 80 EUR/t and power at the market price of 2025 without fees. All prices are known in advance. The cost of the plants is left out. The steam system, the real need of the site and the real reformers are not in the model.",
        ),
        "C22": (
            "A factory plant that burns only hydrogen",
            "The plant of E.ON and a cardboard factory in Neuss makes 22 MW of power and 59 MW of heat from natural gas. What could hydrogen cost if a plant of this size burned nothing else?",
            "About {a4} EUR/kg, if it should run 4,000 hours at the power prices of 2025. At 3 EUR/kg the plant would run only {h3} hours, because power would have to cost {p3} EUR/MWh.",
            "Hours in 2025 in which the plant pays, by price of hydrogen",
            "A gas boiler makes the same heat in all other hours. Assumed: gas at 35 EUR/MWh, CO₂ at 80 EUR/t, a plant that uses 91 % of its fuel and a boiler with 92 %. For 1,000 hours hydrogen may cost {a1} EUR/kg, for 7,000 hours {a7} EUR/kg. Starts, grid fees, taxes and a change of the burners are left out. The real plant takes 10 % hydrogen and has no such plan that I know of.",
        ),
        "C23": (
            "Where the hydrogen in ammonia goes",
            "A test plant of Uniper and thyssenkrupp Uhde in Gelsenkirchen is planned to split up to 28 t of ammonia per day and to release up to 4 t of hydrogen. This ammonia holds about 5 t. Where is the rest?",
            "Splitting ammonia takes heat. If part of the hydrogen is burned for it, at least {burn} % is lost and {best} of {ins} t are left. With the losses that I assume it is {us} t.",
            "t of hydrogen per day from 28 t of ammonia. Grey: what the ammonia holds",
            "Heat values come from the NIST Chemistry WebBook. Assumed losses: gases leave at 150 °C and 10 % of the heat is lost. All ammonia is split in the model. I do not know how the real plant is heated. With electric heat, 1 kg of hydrogen needs about {heat} kWh before losses. If demand is 40 % higher in winter and 40 % lower in summer (assumed), a steady plant needs a store for {days} days of use.",
        ),
        "C24": (
            "A steady refinery on wind and sun",
            "A biorefinery like the one Eni is building in Livorno needs hydrogen in every hour. If wind and solar plants make as much power per year as this takes, how much of the need do they really cover?",
            "{m0} % without a store. A store for 12 hours raises this to {m12} %, one for a day to {m24} % and one for a week to {mw} %. Wind and sun together do better than one alone: without a store, sun covers {sun} % and wind {air} %.",
            "Share of the need that is covered, by size of the store",
            "The weather is that of Foggia in 2025 and not of Livorno, and weather data shows less wind there than turbines find. Assumed: 12,500 t of hydrogen per year, the lower value of study C09, half of the power from each source and electrolyzers with {el} MW, twice the mean need. A store for a day holds {td} t. Costs are left out. This is not a plan of Eni.",
        ),
        "C25": (
            "Compressors and the gas inside the pipe",
            "Companies like Saipem build long pipelines. The gas in a pipe is also a small store. What changes if the compressor stations stand 200 km apart instead of 100 km?",
            "The compressors need {more} % more power: {f} instead of {n} MW per 1,000 km. The pipe can also take in more extra gas, {rf} instead of {rn} hours of its flow per 1,000 km. That is still a small store.",
            "MW of compressors per 1,000 km, by distance between the stations",
            "The pipe is the one from study C04: 48 inch, 80 bar and 4 million t per year on land. Extra gas means gas that fits in until the whole pipe is at 80 bar. At half the flow and 100 km the compressors need only {half} MW per 1,000 km. The building costs are left out. C04 counts them, and its best distance is 52 km. This is not a project of Saipem.",
        ),
        "b21": ["At once", "{} % per hour"],
        "b22": "{} EUR/kg",
        "b23": ["In the ammonia", "Best case", "Assumed losses", "High losses"],
        "b24": ["No store", "12 hours", "1 day", "1 week"],
        "b25": "{} km",
        "open": "Open studies C21 to C25",
        "chkT": "{n} comparisons, {ok} passed, {bad} failed. The models were calculated a second time with GAMS and with another method in Python.",
        "licT": "My code and text: MIT licence. Power prices: Bundesnetzagentur, SMARD.de, CC BY 4.0. Weather: ERA5 from Copernicus through Open-Meteo.com, CC BY 4.0. Company names only show where a question comes from. No affiliation or endorsement, no logos and no company data beyond public facts.",
        "s": [
            "Power prices: Bundesnetzagentur, SMARD.de",
            "Weather data: ERA5, Open-Meteo.com",
            "54 MW in Ludwigshafen: BASF",
            "Plant in Neuss: gasworld",
            "28 t and 4 t per day: Uniper",
            "Heat values of ammonia: NIST",
            "Livorno: Eni",
            "Pipelines under the sea: gasworld",
        ],
    },
    "de": {
        "h": "Fragen zu trägen Anlagen, Ammoniak und langen Leitungen",
        "title": "C21 bis C25: Fragen zu trägen Anlagen, Ammoniak und langen Leitungen",
        "intro": "Das ist die fünfte Reihe mit Fragen aus Projekten in Deutschland und Italien: Elektrolyseure neben einem trägen Gasreformer, ein Kraftwerk einer Fabrik mit Wasserstoff, Wasserstoff aus Ammoniak, eine Raffinerie mit Wind und Sonne und Verdichter für eine lange Leitung. Ich habe sie mit eigenen kleinen Modellen beantwortet. Ich stehe mit den Unternehmen in keiner Verbindung, und sie haben diese Arbeit nicht empfohlen oder geprüft.",
        "desc": "Fünf unabhängige kleine Modelle: ein Elektrolyseur neben einem trägen Reformer, ein Fabrikkraftwerk nur mit Wasserstoff, Wasserstoff aus Ammoniak, eine Raffinerie mit Wind und Sonne und Verdichter für eine lange Leitung.",
        "C21": (
            "Ein Elektrolyseur neben einem trägen Reformer",
            "BASF betreibt in Ludwigshafen einen Elektrolyseur mit 54 MW. Wenn eine solche Anlage neben einem Reformer läuft, der Erdgas nutzt und seine Leistung nur langsam ändert, wie viel vom billigen Strom kann sie dann noch nutzen?",
            "Unter {lim} EUR/MWh ist die Elektrolyse günstiger als der Weg über Gas, in {ch} Stunden von 2025. Kann der Reformer seine Leistung sofort ändern, spart das {s0} Millionen EUR pro Jahr. Bei 5 % pro Stunde sind es {s5} Millionen, bei 1 % nur {s1} Millionen.",
            "Gesparte Millionen EUR pro Jahr, je nachdem, wie stark sich der Reformer pro Stunde ändern kann",
            "Angenommen: ein Standort, der 3 t pro Stunde braucht, ein Reformer der gleichen Größe, Gas zu 35 EUR/MWh, CO₂ zu 80 EUR/t und Strom zum Marktpreis von 2025 ohne Entgelte. Alle Preise sind im Voraus bekannt. Die Kosten der Anlagen fehlen. Das Dampfnetz, der echte Bedarf des Standorts und die echten Reformer sind nicht im Modell.",
        ),
        "C22": (
            "Ein Fabrikkraftwerk nur mit Wasserstoff",
            "Die Anlage von E.ON und einer Kartonfabrik in Neuss macht aus Erdgas 22 MW Strom und 59 MW Wärme. Was dürfte Wasserstoff kosten, wenn eine Anlage dieser Größe nichts anderes verbrennt?",
            "Rund {a4} EUR/kg, wenn sie bei den Strompreisen von 2025 auf 4.000 Stunden kommen soll. Bei 3 EUR/kg liefe sie nur {h3} Stunden, denn der Strom müsste dann {p3} EUR/MWh kosten.",
            "Stunden 2025, in denen sich die Anlage lohnt, nach Preis des Wasserstoffs",
            "In allen anderen Stunden macht ein Gaskessel die gleiche Wärme. Angenommen: Gas zu 35 EUR/MWh, CO₂ zu 80 EUR/t, eine Anlage, die 91 % ihres Brennstoffs nutzt, und ein Kessel mit 92 %. Für 1.000 Stunden darf Wasserstoff {a1} EUR/kg kosten, für 7.000 Stunden {a7} EUR/kg. Starts, Netzentgelte, Steuern und ein Umbau der Brenner fehlen. Die echte Anlage verträgt 10 % Wasserstoff, und ein solcher Plan ist mir nicht bekannt.",
        ),
        "C23": (
            "Wo der Wasserstoff aus dem Ammoniak bleibt",
            "Eine Testanlage von Uniper und thyssenkrupp Uhde in Gelsenkirchen soll bis zu 28 t Ammoniak pro Tag spalten und bis zu 4 t Wasserstoff liefern. In diesem Ammoniak stecken rund 5 t. Wo bleibt der Rest?",
            "Ammoniak zu spalten braucht Wärme. Wird dafür ein Teil des Wasserstoffs verbrannt, gehen mindestens {burn} % verloren, und {best} von {ins} t bleiben übrig. Mit den Verlusten, die ich annehme, sind es {us} t.",
            "t Wasserstoff pro Tag aus 28 t Ammoniak. Grau: was im Ammoniak steckt",
            "Die Wärmewerte stammen aus dem NIST Chemistry WebBook. Angenommene Verluste: Die Gase verlassen die Anlage mit 150 °C, und 10 % der Wärme gehen verloren. Im Modell wird das ganze Ammoniak gespalten. Wie die echte Anlage beheizt wird, weiß ich nicht. Mit elektrischer Wärme braucht 1 kg Wasserstoff rund {heat} kWh, ohne Verluste. Ist der Bedarf im Winter 40 % höher und im Sommer 40 % niedriger (angenommen), braucht eine gleichmäßig laufende Anlage einen Speicher für {days} Tage.",
        ),
        "C24": (
            "Eine Raffinerie mit Wind und Sonne",
            "Eine Bioraffinerie wie die, die Eni in Livorno baut, braucht in jeder Stunde Wasserstoff. Wenn Wind- und Solaranlagen im Jahr so viel Strom machen, wie dafür nötig ist, wie viel vom Bedarf decken sie wirklich?",
            "{m0} % ohne Speicher. Ein Speicher für 12 Stunden hebt das auf {m12} %, einer für einen Tag auf {m24} % und einer für eine Woche auf {mw} %. Wind und Sonne zusammen schaffen mehr als eines allein: Ohne Speicher deckt die Sonne {sun} % und der Wind {air} %.",
            "Gedeckter Anteil des Bedarfs, nach Größe des Speichers",
            "Das Wetter ist das von Foggia 2025 und nicht das von Livorno, und Wetterdaten zeigen dort weniger Wind, als Windräder finden. Angenommen: 12.500 t Wasserstoff pro Jahr, der untere Wert aus Studie C09, je die Hälfte des Stroms aus beiden Quellen und Elektrolyseure mit {el} MW, doppelt so viel wie der mittlere Bedarf. Ein Speicher für einen Tag fasst {td} t. Kosten fehlen. Das ist kein Plan von Eni.",
        ),
        "C25": (
            "Verdichter und das Gas in der Leitung",
            "Unternehmen wie Saipem bauen lange Leitungen. Das Gas in einer Leitung ist auch ein kleiner Speicher. Was ändert sich, wenn die Verdichterstationen 200 km statt 100 km auseinander stehen?",
            "Die Verdichter brauchen {more} % mehr Leistung: {f} statt {n} MW pro 1.000 km. Die Leitung kann auch mehr zusätzliches Gas aufnehmen, {rf} statt {rn} Stunden ihres Durchflusses pro 1.000 km. Das ist immer noch ein kleiner Speicher.",
            "MW Verdichter pro 1.000 km, nach Abstand der Stationen",
            "Die Leitung ist die aus Studie C04: 48 Zoll, 80 bar und 4 Millionen t pro Jahr an Land. Zusätzliches Gas heißt: Gas, das noch hineinpasst, bis die ganze Leitung 80 bar hat. Bei halbem Durchfluss und 100 km brauchen die Verdichter nur {half} MW pro 1.000 km. Die Baukosten fehlen. C04 rechnet sie mit, dort ist der beste Abstand 52 km. Das ist kein Projekt von Saipem.",
        ),
        "b21": ["Sofort", "{} % pro Stunde"],
        "b22": "{} EUR/kg",
        "b23": ["Im Ammoniak", "Bester Fall", "Angenommene Verluste", "Hohe Verluste"],
        "b24": ["Ohne Speicher", "12 Stunden", "1 Tag", "1 Woche"],
        "b25": "{} km",
        "open": "Studien C21 bis C25 öffnen",
        "chkT": "{n} Vergleiche, {ok} bestanden, {bad} nicht bestanden. Die Modelle wurden mit GAMS und mit einer anderen Methode in Python ein zweites Mal gerechnet.",
        "licT": "Mein Code und Text: MIT-Lizenz. Strompreise: Bundesnetzagentur, SMARD.de, CC BY 4.0. Wetter: ERA5 von Copernicus über Open-Meteo.com, CC BY 4.0. Die Namen der Unternehmen zeigen nur, woher eine Frage kommt. Keine Verbindung, keine Empfehlung, keine Logos und keine Unternehmensdaten außer öffentlichen Fakten.",
        "s": [
            "Strompreise: Bundesnetzagentur, SMARD.de",
            "Wetterdaten: ERA5, Open-Meteo.com",
            "54 MW in Ludwigshafen: BASF (Englisch)",
            "Anlage in Neuss: gasworld (Englisch)",
            "28 t und 4 t pro Tag: Uniper (Englisch)",
            "Wärmewerte von Ammoniak: NIST (Englisch)",
            "Livorno: Eni (Englisch)",
            "Leitungen im Meer: gasworld (Englisch)",
        ],
    },
    "it": {
        "h": "Domande su impianti lenti, ammoniaca e lunghe condotte",
        "title": "C21–C25: domande su impianti lenti, ammoniaca e lunghe condotte",
        "intro": "È la quinta serie di domande da progetti in Germania e in Italia: elettrolizzatori accanto a un reformer lento, la centrale di una fabbrica a idrogeno, idrogeno dall’ammoniaca, una raffineria con vento e sole e i compressori di una lunga condotta. Ho risposto con miei piccoli modelli. Non ho legami con le aziende, che non hanno né approvato né verificato questo lavoro.",
        "desc": "Cinque piccoli modelli indipendenti: un elettrolizzatore accanto a un reformer lento, la centrale di una fabbrica solo a idrogeno, idrogeno dall’ammoniaca, una raffineria con vento e sole e i compressori di una lunga condotta.",
        "C21": (
            "Un elettrolizzatore accanto a un reformer lento",
            "BASF gestisce a Ludwigshafen un elettrolizzatore da 54 MW. Se un impianto così lavora accanto a un reformer a gas naturale che cambia potenza lentamente, quanta elettricità economica può ancora usare?",
            "L’elettrolisi costa meno del gas sotto {lim} EUR/MWh, cioè in {ch} ore del 2025. Se il reformer può cambiare subito, il risparmio è di {s0} milioni di EUR all’anno. Con il 5 % all’ora sono {s5} milioni, con l’1 % solo {s1} milioni.",
            "Milioni di EUR risparmiati all’anno, secondo quanto può cambiare il reformer in un’ora",
            "Ipotesi: un sito che consuma 3 t all’ora, un reformer della stessa dimensione, gas a 35 EUR/MWh, CO₂ a 80 EUR/t ed elettricità al prezzo di mercato del 2025 senza oneri. Tutti i prezzi sono noti in anticipo. Mancano i costi degli impianti. La rete del vapore, il fabbisogno reale del sito e i reformer reali non sono nel modello.",
        ),
        "C22": (
            "La centrale di una fabbrica solo a idrogeno",
            "L’impianto di E.ON e di una fabbrica di cartone a Neuss produce dal gas naturale 22 MW di elettricità e 59 MW di calore. Quanto potrebbe costare l’idrogeno se un impianto di questa dimensione non bruciasse altro?",
            "Circa {a4} EUR/kg, se deve funzionare 4.000 ore ai prezzi dell’elettricità del 2025. A 3 EUR/kg funzionerebbe solo {h3} ore, perché l’elettricità dovrebbe costare {p3} EUR/MWh.",
            "Ore del 2025 in cui l’impianto conviene, secondo il prezzo dell’idrogeno",
            "In tutte le altre ore una caldaia a gas produce lo stesso calore. Ipotesi: gas a 35 EUR/MWh, CO₂ a 80 EUR/t, un impianto che sfrutta il 91 % del combustibile e una caldaia con il 92 %. Per 1.000 ore l’idrogeno può costare {a1} EUR/kg, per 7.000 ore {a7} EUR/kg. Mancano avvii, oneri di rete, tasse e la modifica dei bruciatori. L’impianto reale accetta il 10 % di idrogeno, e non conosco un piano di questo tipo.",
        ),
        "C23": (
            "Dove finisce l’idrogeno dell’ammoniaca",
            "Un impianto di prova di Uniper e thyssenkrupp Uhde a Gelsenkirchen dovrà scomporre fino a 28 t di ammoniaca al giorno e liberare fino a 4 t di idrogeno. Questa ammoniaca ne contiene circa 5 t. Dov’è il resto?",
            "Per scomporre l’ammoniaca serve calore. Se per questo si brucia una parte dell’idrogeno, se ne perde almeno il {burn} % e restano {best} t su {ins}. Con le perdite che ipotizzo sono {us} t.",
            "t di idrogeno al giorno da 28 t di ammoniaca. In grigio: quanto ne contiene l’ammoniaca",
            "I valori del calore vengono dal NIST Chemistry WebBook. Perdite ipotizzate: i gas escono a 150 °C e si perde il 10 % del calore. Nel modello tutta l’ammoniaca viene scomposta. Non so come viene riscaldato l’impianto reale. Con calore elettrico, 1 kg di idrogeno richiede circa {heat} kWh prima delle perdite. Se la domanda è più alta del 40 % d’inverno e più bassa del 40 % d’estate (ipotesi), un impianto costante ha bisogno di uno stoccaggio per {days} giorni di consumo.",
        ),
        "C24": (
            "Una raffineria costante con vento e sole",
            "Una bioraffineria come quella che Eni costruisce a Livorno ha bisogno di idrogeno a ogni ora. Se impianti eolici e solari producono in un anno tanta elettricità quanta ne serve, quanta parte del fabbisogno coprono davvero?",
            "Il {m0} % senza stoccaggio. Uno stoccaggio per 12 ore porta al {m12} %, uno per un giorno al {m24} % e uno per una settimana al {mw} %. Vento e sole insieme fanno meglio di uno solo: senza stoccaggio, il sole copre il {sun} % e il vento il {air} %.",
            "Quota del fabbisogno coperta, secondo la dimensione dello stoccaggio",
            "Il meteo è quello di Foggia nel 2025 e non di Livorno, e i dati meteo mostrano lì meno vento di quanto ne trovino le turbine. Ipotesi: 12.500 t di idrogeno all’anno, il valore più basso dello studio C09, metà dell’elettricità da ogni fonte ed elettrolizzatori da {el} MW, il doppio del fabbisogno medio. Uno stoccaggio per un giorno contiene {td} t. Mancano i costi. Non è un piano di Eni.",
        ),
        "C25": (
            "I compressori e il gas dentro la condotta",
            "Aziende come Saipem costruiscono lunghe condotte. Il gas dentro una condotta è anche un piccolo stoccaggio. Che cosa cambia se le stazioni di compressione distano 200 km invece di 100 km?",
            "I compressori richiedono il {more} % di potenza in più: {f} invece di {n} MW ogni 1.000 km. La condotta può anche accogliere più gas in più, {rf} invece di {rn} ore del suo flusso ogni 1.000 km. Resta un piccolo stoccaggio.",
            "MW di compressori ogni 1.000 km, secondo la distanza tra le stazioni",
            "La condotta è quella dello studio C04: 48 pollici, 80 bar e 4 milioni di t all’anno a terra. Il gas in più è quello che entra finché tutta la condotta è a 80 bar. Con metà flusso e 100 km i compressori richiedono solo {half} MW ogni 1.000 km. Mancano i costi di costruzione. C04 li considera, e lì la distanza migliore è 52 km. Non è un progetto di Saipem.",
        ),
        "b21": ["Subito", "{} % all’ora"],
        "b22": "{} EUR/kg",
        "b23": [
            "Nell’ammoniaca",
            "Caso migliore",
            "Perdite ipotizzate",
            "Perdite alte",
        ],
        "b24": ["Senza stoccaggio", "12 ore", "1 giorno", "1 settimana"],
        "b25": "{} km",
        "open": "Apri gli studi C21–C25",
        "chkT": "{n} confronti, {ok} superati, {bad} non superati. I modelli sono stati calcolati una seconda volta con GAMS e con un altro metodo in Python.",
        "licT": "Il mio codice e il mio testo: licenza MIT. Prezzi dell’elettricità: Bundesnetzagentur, SMARD.de, CC BY 4.0. Meteo: ERA5 di Copernicus tramite Open-Meteo.com, CC BY 4.0. I nomi delle aziende indicano solo da dove viene la domanda. Nessun legame né approvazione, nessun logo e nessun dato aziendale oltre ai fatti pubblici.",
        "s": [
            "Prezzi dell’elettricità: Bundesnetzagentur, SMARD.de (inglese)",
            "Dati meteo: ERA5, Open-Meteo.com (inglese)",
            "54 MW a Ludwigshafen: BASF (inglese)",
            "Impianto di Neuss: gasworld (inglese)",
            "28 t e 4 t al giorno: Uniper (inglese)",
            "Valori del calore dell’ammoniaca: NIST (inglese)",
            "Livorno: Eni (inglese)",
            "Condotte sottomarine: gasworld (inglese)",
        ],
    },
    "pa": {
        "h": "ਹੌਲੀ ਚੱਲਦੀਆਂ ਮਸ਼ੀਨਾਂ, ਅਮੋਨੀਆ ਤੇ ਲੰਮੀਆਂ ਪਾਈਪਾਂ ਬਾਰੇ ਪੰਜ ਸਵਾਲ",
        "title": "C21 ਤੋਂ C25: ਹੌਲੀ ਚੱਲਦੀਆਂ ਮਸ਼ੀਨਾਂ, ਅਮੋਨੀਆ ਤੇ ਲੰਮੀਆਂ ਪਾਈਪਾਂ ਬਾਰੇ ਪੰਜ ਸਵਾਲ",
        "intro": "ਜਰਮਨੀ ਤੇ ਇਟਲੀ ਦੇ ਕੰਮਾਂ ’ਚੋਂ ਪੰਜ ਹੋਰ ਸਵਾਲ: ਗੈਸ ਵਾਲੇ ਹੌਲੀ ਪਲਾਂਟ ਨਾਲ ਬਿਜਲੀ ਵਾਲੀ ਮਸ਼ੀਨ, ਹਾਈਡ੍ਰੋਜਨ ਉੱਤੇ ਚੱਲਦਾ ਫ਼ੈਕਟਰੀ ਦਾ ਬਿਜਲੀ ਘਰ, ਅਮੋਨੀਆ ’ਚੋਂ ਹਾਈਡ੍ਰੋਜਨ, ਹਵਾ ਤੇ ਧੁੱਪ ਉੱਤੇ ਰਿਫ਼ਾਈਨਰੀ ਤੇ ਲੰਮੀ ਪਾਈਪ ਦੇ ਪੰਪ। ਜਵਾਬ ਮੈਂ ਆਪਣੇ ਛੋਟੇ ਮਾਡਲਾਂ ਨਾਲ ਕੱਢੇ। ਮੇਰਾ ਇਨ੍ਹਾਂ ਕੰਪਨੀਆਂ ਨਾਲ ਕੋਈ ਸੰਬੰਧ ਨਹੀਂ ਤੇ ਨਾ ਹੀ ਉਨ੍ਹਾਂ ਨੇ ਇਹ ਕੰਮ ਪਰਖਿਆ।",
        "desc": "ਪੰਜ ਛੋਟੇ ਮਾਡਲ: ਹੌਲੀ ਪਲਾਂਟ ਨਾਲ ਬਿਜਲੀ ਵਾਲੀ ਮਸ਼ੀਨ, ਸਿਰਫ਼ ਹਾਈਡ੍ਰੋਜਨ ਵਾਲਾ ਬਿਜਲੀ ਘਰ, ਅਮੋਨੀਆ ’ਚੋਂ ਹਾਈਡ੍ਰੋਜਨ, ਹਵਾ ਤੇ ਧੁੱਪ ਉੱਤੇ ਰਿਫ਼ਾਈਨਰੀ ਤੇ ਲੰਮੀ ਪਾਈਪ ਦੇ ਪੰਪ।",
        "C21": (
            "ਹੌਲੀ ਪਲਾਂਟ ਨਾਲ ਬਿਜਲੀ ਵਾਲੀ ਮਸ਼ੀਨ",
            "BASF ਕੰਪਨੀ ਜਰਮਨੀ ਦੇ Ludwigshafen ’ਚ 54 MW ਦੀ ਬਿਜਲੀ ਤੋਂ ਹਾਈਡ੍ਰੋਜਨ ਬਣਾਉਣ ਵਾਲੀ ਮਸ਼ੀਨ ਚਲਾਉਂਦੀ। ਜੇ ਇਹੋ ਜਿਹੀ ਮਸ਼ੀਨ ਨਾਲ ਗੈਸ ਵਾਲਾ ਪਲਾਂਟ ਵੀ ਚੱਲਦਾ ਹੋਵੇ ਜਿਹੜਾ ਹੌਲੀ-ਹੌਲੀ ਘਟਦਾ ਵਧਦਾ, ਤਾਂ ਸਸਤੀ ਬਿਜਲੀ ਦਾ ਕਿੰਨਾ ਫ਼ਾਇਦਾ ਰਹਿ ਜਾਂਦਾ?",
            "{lim} EUR/MWh ਤੋਂ ਸਸਤੀ ਬਿਜਲੀ ਹੋਵੇ ਤਾਂ ਹਾਈਡ੍ਰੋਜਨ ਗੈਸ ਨਾਲੋਂ ਸਸਤੀ ਬਣਦੀ, 2025 ’ਚ {ch} ਘੰਟੇ। ਜੇ ਗੈਸ ਵਾਲਾ ਪਲਾਂਟ ਝੱਟ ਬਦਲ ਸਕੇ ਤਾਂ ਸਾਲ ਦੇ {s0} ਮਿਲੀਅਨ ਯੂਰੋ ਬਚਦੇ। ਘੰਟੇ ’ਚ 5 % ਬਦਲੇ ਤਾਂ {s5} ਮਿਲੀਅਨ, 1 % ਬਦਲੇ ਤਾਂ ਸਿਰਫ਼ {s1} ਮਿਲੀਅਨ।",
            "ਸਾਲ ਦੀ ਬੱਚਤ ਮਿਲੀਅਨ ਯੂਰੋ ’ਚ, ਗੈਸ ਵਾਲਾ ਪਲਾਂਟ ਘੰਟੇ ’ਚ ਕਿੰਨਾ ਬਦਲ ਸਕਦਾ, ਉਸ ਮੁਤਾਬਕ",
            "ਮੰਨਿਆ ਹੋਇਆ: ਲੋੜ ਘੰਟੇ ਦੀ 3 ਟਨ, ਗੈਸ ਵਾਲਾ ਪਲਾਂਟ ਵੀ ਓਨਾ ਹੀ ਵੱਡਾ, ਗੈਸ 35 EUR/MWh, CO₂ 80 ਯੂਰੋ ਟਨ ਤੇ ਬਿਜਲੀ 2025 ਦੇ ਮੰਡੀ ਦੇ ਭਾਅ ਉੱਤੇ, ਕਿਰਾਏ ਤੋਂ ਬਿਨਾਂ। ਸਾਰੇ ਭਾਅ ਪਹਿਲਾਂ ਪਤਾ। ਪਲਾਂਟਾਂ ਦਾ ਖ਼ਰਚਾ ਨਹੀਂ ਗਿਣਿਆ। ਭਾਫ਼ ਦਾ ਕੰਮ, ਫ਼ੈਕਟਰੀ ਦੀ ਅਸਲੀ ਲੋੜ ਤੇ ਅਸਲੀ ਪਲਾਂਟ ਮਾਡਲ ’ਚ ਨਹੀਂ।",
        ),
        "C22": (
            "ਸਿਰਫ਼ ਹਾਈਡ੍ਰੋਜਨ ਵਾਲਾ ਫ਼ੈਕਟਰੀ ਦਾ ਬਿਜਲੀ ਘਰ",
            "ਜਰਮਨੀ ਦੇ Neuss ’ਚ E.ON ਤੇ ਗੱਤੇ ਦੀ ਫ਼ੈਕਟਰੀ ਦਾ ਬਿਜਲੀ ਘਰ ਗੈਸ ਤੋਂ 22 MW ਬਿਜਲੀ ਤੇ 59 MW ਗਰਮੀ ਬਣਾਉਂਦਾ। ਜੇ ਏਨਾ ਵੱਡਾ ਬਿਜਲੀ ਘਰ ਸਿਰਫ਼ ਹਾਈਡ੍ਰੋਜਨ ਬਾਲੇ, ਤਾਂ ਹਾਈਡ੍ਰੋਜਨ ਕਿੰਨੇ ਦੀ ਪੁੱਗਦੀ?",
            "ਲਗਭਗ {a4} ਯੂਰੋ ਕਿਲੋ, ਜੇ 2025 ਦੇ ਬਿਜਲੀ ਦੇ ਭਾਅ ਉੱਤੇ 4,000 ਘੰਟੇ ਚਲਾਉਣਾ ਹੋਵੇ। 3 ਯੂਰੋ ਕਿਲੋ ਹੋਵੇ ਤਾਂ ਸਿਰਫ਼ {h3} ਘੰਟੇ ਚੱਲਦਾ, ਕਿਉਂਕਿ ਫਿਰ ਬਿਜਲੀ {p3} EUR/MWh ਦੀ ਵਿਕਣੀ ਚਾਹੀਦੀ।",
            "2025 ’ਚ ਕਿੰਨੇ ਘੰਟੇ ਪੁੱਗਦਾ, ਹਾਈਡ੍ਰੋਜਨ ਦੇ ਭਾਅ ਮੁਤਾਬਕ",
            "ਬਾਕੀ ਘੰਟੇ ਗੈਸ ਵਾਲਾ ਬਾਇਲਰ ਓਨੀ ਹੀ ਗਰਮੀ ਬਣਾਉਂਦਾ। ਮੰਨਿਆ ਹੋਇਆ: ਗੈਸ 35 EUR/MWh, CO₂ 80 ਯੂਰੋ ਟਨ, ਬਿਜਲੀ ਘਰ ਬਾਲਣ ਦਾ 91 % ਵਰਤਦਾ ਤੇ ਬਾਇਲਰ 92 %। 1,000 ਘੰਟਿਆਂ ਲਈ ਹਾਈਡ੍ਰੋਜਨ {a1} ਯੂਰੋ ਕਿਲੋ ਤੱਕ ਪੁੱਗਦੀ, 7,000 ਘੰਟਿਆਂ ਲਈ {a7} ਯੂਰੋ। ਚਾਲੂ ਕਰਨ ਦਾ ਖ਼ਰਚਾ, ਤਾਰਾਂ ਦਾ ਕਿਰਾਇਆ, ਟੈਕਸ ਤੇ ਬਰਨਰ ਬਦਲਣਾ ਨਹੀਂ ਗਿਣਿਆ। ਅਸਲੀ ਬਿਜਲੀ ਘਰ 10 % ਹਾਈਡ੍ਰੋਜਨ ਲੈ ਸਕਦਾ, ਤੇ ਇਹੋ ਜਿਹੀ ਕਿਸੇ ਯੋਜਨਾ ਦਾ ਮੈਨੂੰ ਪਤਾ ਨਹੀਂ।",
        ),
        "C23": (
            "ਅਮੋਨੀਆ ਦੀ ਹਾਈਡ੍ਰੋਜਨ ਕਿੱਥੇ ਜਾਂਦੀ",
            "ਜਰਮਨੀ ਦੇ Gelsenkirchen ’ਚ Uniper ਤੇ thyssenkrupp Uhde ਦਾ ਪਰਖ ਵਾਲਾ ਪਲਾਂਟ ਦਿਨ ਦੀ 28 ਟਨ ਤੱਕ ਅਮੋਨੀਆ ਤੋੜ ਕੇ 4 ਟਨ ਤੱਕ ਹਾਈਡ੍ਰੋਜਨ ਕੱਢੇਗਾ। ਏਨੀ ਅਮੋਨੀਆ ’ਚ ਲਗਭਗ 5 ਟਨ ਹੁੰਦੀ। ਬਾਕੀ ਕਿੱਥੇ ਗਈ?",
            "ਅਮੋਨੀਆ ਤੋੜਨ ਲਈ ਗਰਮੀ ਚਾਹੀਦੀ। ਜੇ ਉਹਦੇ ਲਈ ਥੋੜ੍ਹੀ ਹਾਈਡ੍ਰੋਜਨ ਬਾਲੀਏ ਤਾਂ ਘੱਟੋ-ਘੱਟ {burn} % ਚਲੀ ਜਾਂਦੀ ਤੇ {ins} ’ਚੋਂ {best} ਟਨ ਬਚਦੀ। ਜਿਹੜਾ ਘਾਟਾ ਮੈਂ ਮੰਨਿਆ, ਉਸ ਨਾਲ {us} ਟਨ।",
            "28 ਟਨ ਅਮੋਨੀਆ ’ਚੋਂ ਦਿਨ ਦੀ ਹਾਈਡ੍ਰੋਜਨ, ਟਨ ’ਚ। ਸਲੇਟੀ: ਅਮੋਨੀਆ ’ਚ ਕਿੰਨੀ ਹੁੰਦੀ",
            "ਗਰਮੀ ਦੇ ਅੰਕੜੇ NIST Chemistry WebBook ਤੋਂ। ਮੰਨਿਆ ਹੋਇਆ ਘਾਟਾ: ਗੈਸਾਂ 150 °C ਉੱਤੇ ਬਾਹਰ ਨਿਕਲਦੀਆਂ ਤੇ 10 % ਗਰਮੀ ਗੁਆਚਦੀ। ਮਾਡਲ ’ਚ ਸਾਰੀ ਅਮੋਨੀਆ ਟੁੱਟਦੀ। ਅਸਲੀ ਪਲਾਂਟ ਕਿਵੇਂ ਗਰਮ ਹੁੰਦਾ, ਮੈਨੂੰ ਪਤਾ ਨਹੀਂ। ਬਿਜਲੀ ਨਾਲ ਗਰਮ ਕਰੀਏ ਤਾਂ 1 ਕਿਲੋ ਹਾਈਡ੍ਰੋਜਨ ਲਈ ਲਗਭਗ {heat} kWh, ਘਾਟੇ ਤੋਂ ਬਿਨਾਂ। ਜੇ ਲੋੜ ਸਿਆਲ ’ਚ 40 % ਵੱਧ ਤੇ ਗਰਮੀਆਂ ’ਚ 40 % ਘੱਟ ਹੋਵੇ (ਮੰਨਿਆ ਹੋਇਆ), ਤਾਂ ਇੱਕੋ ਚਾਲ ਚੱਲਦੇ ਪਲਾਂਟ ਨੂੰ {days} ਦਿਨਾਂ ਦਾ ਗੋਦਾਮ ਚਾਹੀਦਾ।",
        ),
        "C24": (
            "ਹਵਾ ਤੇ ਧੁੱਪ ਉੱਤੇ ਰਿਫ਼ਾਈਨਰੀ",
            "ਇਟਲੀ ਦੇ Livorno ’ਚ Eni ਕੰਪਨੀ ਬਾਇਓ ਰਿਫ਼ਾਈਨਰੀ ਬਣਾ ਰਹੀ। ਇਹੋ ਜਿਹੀ ਰਿਫ਼ਾਈਨਰੀ ਨੂੰ ਹਰ ਘੰਟੇ ਹਾਈਡ੍ਰੋਜਨ ਚਾਹੀਦੀ। ਜੇ ਪੌਣ ਚੱਕੀਆਂ ਤੇ ਸੋਲਰ ਪੈਨਲ ਸਾਲ ’ਚ ਓਨੀ ਬਿਜਲੀ ਬਣਾਉਣ ਜਿੰਨੀ ਚਾਹੀਦੀ, ਤਾਂ ਲੋੜ ਦਾ ਅਸਲ ’ਚ ਕਿੰਨਾ ਹਿੱਸਾ ਪੂਰਾ ਹੁੰਦਾ?",
            "ਗੋਦਾਮ ਤੋਂ ਬਿਨਾਂ {m0} %। 12 ਘੰਟਿਆਂ ਦਾ ਗੋਦਾਮ ਹੋਵੇ ਤਾਂ {m12} %, ਇੱਕ ਦਿਨ ਦਾ ਹੋਵੇ ਤਾਂ {m24} %, ਇੱਕ ਹਫ਼ਤੇ ਦਾ ਹੋਵੇ ਤਾਂ {mw} %। ਹਵਾ ਤੇ ਧੁੱਪ ਰਲ ਕੇ ਇਕੱਲੀ ਨਾਲੋਂ ਚੰਗੀਆਂ: ਗੋਦਾਮ ਤੋਂ ਬਿਨਾਂ ਇਕੱਲੀ ਧੁੱਪ {sun} % ਤੇ ਇਕੱਲੀ ਹਵਾ {air} %।",
            "ਲੋੜ ਦਾ ਪੂਰਾ ਹੁੰਦਾ ਹਿੱਸਾ, ਗੋਦਾਮ ਦੇ ਆਕਾਰ ਮੁਤਾਬਕ",
            "ਮੌਸਮ Foggia ਦਾ, 2025 ਦਾ, Livorno ਦਾ ਨਹੀਂ, ਤੇ ਅੰਕੜਿਆਂ ’ਚ ਹਵਾ ਅਸਲ ਨਾਲੋਂ ਘੱਟ। ਮੰਨਿਆ ਹੋਇਆ: ਸਾਲ ਦੀ 12,500 ਟਨ ਹਾਈਡ੍ਰੋਜਨ, C09 ਵਾਲਾ ਘੱਟ ਅੰਕੜਾ, ਅੱਧੀ ਬਿਜਲੀ ਹਵਾ ਤੋਂ ਤੇ ਅੱਧੀ ਧੁੱਪ ਤੋਂ, ਮਸ਼ੀਨਾਂ {el} MW ਦੀਆਂ, ਔਸਤ ਲੋੜ ਤੋਂ ਦੁੱਗਣੀਆਂ। ਇੱਕ ਦਿਨ ਦੇ ਗੋਦਾਮ ’ਚ {td} ਟਨ ਪੈਂਦੀ। ਖ਼ਰਚਾ ਨਹੀਂ ਗਿਣਿਆ। ਇਹ Eni ਦੀ ਯੋਜਨਾ ਨਹੀਂ।",
        ),
        "C25": (
            "ਲੰਮੀ ਪਾਈਪ ਦੇ ਪੰਪ ਤੇ ਅੰਦਰਲੀ ਗੈਸ",
            "Saipem ਵਰਗੀਆਂ ਕੰਪਨੀਆਂ ਲੰਮੀਆਂ ਪਾਈਪਾਂ ਪਾਉਂਦੀਆਂ। ਪਾਈਪ ਅੰਦਰਲੀ ਗੈਸ ਵੀ ਇੱਕ ਛੋਟਾ ਗੋਦਾਮ। ਜੇ ਗੈਸ ਧੱਕਣ ਵਾਲੇ ਪੰਪ 100 ਦੀ ਥਾਂ 200 ਕਿਲੋਮੀਟਰ ਉੱਤੇ ਲੱਗਣ ਤਾਂ ਕੀ ਬਦਲਦਾ?",
            "ਪੰਪਾਂ ਨੂੰ {more} % ਵੱਧ ਤਾਕਤ ਚਾਹੀਦੀ: 1,000 ਕਿਲੋਮੀਟਰ ਪਿੱਛੇ {n} ਦੀ ਥਾਂ {f} MW। ਪਾਈਪ ’ਚ ਵਾਧੂ ਗੈਸ ਲਈ ਥਾਂ ਵੀ ਵੱਧ, 1,000 ਕਿਲੋਮੀਟਰ ਪਿੱਛੇ {rn} ਦੀ ਥਾਂ {rf} ਘੰਟਿਆਂ ਦੀ। ਫਿਰ ਵੀ ਇਹ ਗੋਦਾਮ ਛੋਟਾ ਹੀ।",
            "1,000 ਕਿਲੋਮੀਟਰ ਪਿੱਛੇ ਪੰਪਾਂ ਦੇ MW, ਪੰਪਾਂ ਵਿਚਲੀ ਦੂਰੀ ਮੁਤਾਬਕ",
            "ਪਾਈਪ C04 ਵਾਲੀ: 48 ਇੰਚ, 80 bar ਤੇ ਸਾਲ ਦੀ 4 ਮਿਲੀਅਨ ਟਨ, ਜ਼ਮੀਨ ਉੱਤੇ। ਵਾਧੂ ਗੈਸ ਦਾ ਮਤਲਬ: ਸਾਰੀ ਪਾਈਪ 80 bar ਹੋਣ ਤੱਕ ਜਿੰਨੀ ਹੋਰ ਪੈ ਸਕੇ। ਅੱਧੀ ਗੈਸ ਚੱਲੇ ਤੇ ਦੂਰੀ 100 ਕਿਲੋਮੀਟਰ ਹੋਵੇ ਤਾਂ ਪੰਪਾਂ ਨੂੰ 1,000 ਕਿਲੋਮੀਟਰ ਪਿੱਛੇ ਸਿਰਫ਼ {half} MW ਚਾਹੀਦੇ। ਬਣਾਉਣ ਦਾ ਖ਼ਰਚਾ ਨਹੀਂ ਗਿਣਿਆ। C04 ’ਚ ਗਿਣਿਆ, ਉੱਥੇ ਸਭ ਤੋਂ ਚੰਗੀ ਦੂਰੀ 52 ਕਿਲੋਮੀਟਰ। ਇਹ Saipem ਦਾ ਪ੍ਰੋਜੈਕਟ ਨਹੀਂ।",
        ),
        "b21": ["ਝੱਟ", "ਘੰਟੇ ’ਚ {} %"],
        "b22": "{} ਯੂਰੋ ਕਿਲੋ",
        "b23": ["ਅਮੋਨੀਆ ’ਚ", "ਸਭ ਤੋਂ ਚੰਗਾ", "ਮੰਨਿਆ ਘਾਟਾ", "ਵੱਧ ਘਾਟਾ"],
        "b24": ["ਗੋਦਾਮ ਬਿਨਾਂ", "12 ਘੰਟੇ", "1 ਦਿਨ", "1 ਹਫ਼ਤਾ"],
        "b25": "{} ਕਿਲੋਮੀਟਰ",
        "open": "C21 ਤੋਂ C25 ਖੋਲ੍ਹੋ",
        "chkT": "{n} ਮੁਕਾਬਲੇ, {ok} ਠੀਕ, {bad} ਗ਼ਲਤ। ਮਾਡਲ GAMS ’ਚ ਤੇ Python ਦੇ ਦੂਜੇ ਤਰੀਕੇ ਨਾਲ ਦੂਜੀ ਵਾਰ ਗਿਣੇ।",
        "licT": "ਮੇਰਾ ਕੋਡ ਤੇ ਲਿਖਤ: MIT ਲਾਇਸੰਸ। ਬਿਜਲੀ ਦੇ ਭਾਅ: Bundesnetzagentur, SMARD.de, CC BY 4.0। ਮੌਸਮ: Copernicus ਦਾ ERA5, Open-Meteo.com ਤੋਂ, CC BY 4.0। ਕੰਪਨੀਆਂ ਦੇ ਨਾਂ ਸਿਰਫ਼ ਇਹ ਦੱਸਦੇ ਕਿ ਸਵਾਲ ਕਿੱਥੋਂ ਆਇਆ। ਮੇਰਾ ਉਨ੍ਹਾਂ ਨਾਲ ਕੋਈ ਸੰਬੰਧ ਨਹੀਂ, ਕੋਈ ਲੋਗੋ ਨਹੀਂ ਤੇ ਛਪੀ ਜਾਣਕਾਰੀ ਤੋਂ ਬਿਨਾਂ ਕੋਈ ਅੰਕੜਾ ਨਹੀਂ।",
        "s": [
            "ਬਿਜਲੀ ਦੇ ਭਾਅ: Bundesnetzagentur, SMARD.de (ਅੰਗਰੇਜ਼ੀ)",
            "ਮੌਸਮ ਦੇ ਅੰਕੜੇ: ERA5, Open-Meteo.com (ਅੰਗਰੇਜ਼ੀ)",
            "Ludwigshafen ਦੇ 54 MW: BASF (ਅੰਗਰੇਜ਼ੀ)",
            "Neuss ਦਾ ਬਿਜਲੀ ਘਰ: gasworld (ਅੰਗਰੇਜ਼ੀ)",
            "ਦਿਨ ਦੀ 28 ਤੇ 4 ਟਨ: Uniper (ਅੰਗਰੇਜ਼ੀ)",
            "ਅਮੋਨੀਆ ਦੀ ਗਰਮੀ ਦੇ ਅੰਕੜੇ: NIST (ਅੰਗਰੇਜ਼ੀ)",
            "Livorno: Eni (ਅੰਗਰੇਜ਼ੀ)",
            "ਸਮੁੰਦਰ ਹੇਠਲੀਆਂ ਪਾਈਪਾਂ: gasworld (ਅੰਗਰੇਜ਼ੀ)",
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
    if i == "C21":
        v = c21["ramps"]
        return [
            (t["b21"][0], v["1.0"]["saved"] / 1e6, 1, "", "grey"),
            *(
                (t["b21"][1].format(k), v[r]["saved"] / 1e6, 1, "")
                for k, r in ((5, "0.05"), (2, "0.02"), (1, "0.01"))
            ),
        ]
    if i == "C22":
        return [
            (t["b22"].format(num(float(k), code, 1 if k == "1.5" else 0)), v, 0, "")
            for k, v in c22["hours"].items()
        ]
    if i == "C23":
        values = (c23["inside"], *(c23["left"][k] for k in ("ideal", "usual", "poor")))
        return [
            (name, v, 1, "", *(["grey"] if k == 0 else []))
            for k, (name, v) in enumerate(zip(t["b23"], values, strict=True))
        ]
    if i == "C24":
        return [
            (name, v * 100, 0, " %", *(["grey"] if k == "0" else []))
            for name, (k, v) in zip(t["b24"], c24["mix"].items(), strict=True)
        ]
    return [(t["b25"].format(k), v["mw_1000km"], 0, "") for k, v in c25["km"].items()]


companies5 = Studies(
    IDS,
    T,
    N,
    CHECKS,
    bars,
    EVIDENCE,
    "c21-c25",
    "company-questions-5",
    "companies-5",
    "company_batch5_gate.png",
    (1650, 1800),
    SOURCES,
    RELATED,
)
