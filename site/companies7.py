"""C31 to C35: a seventh set of independent studies with questions about places where energy is handed over, in English, German, Italian and Punjabi.

Every calculated number on the page is read from studies/c31-c35/data/results.json and checks.json.
No affiliation with the named companies and no endorsement. No logos, no copied press text.
"""
import json
from pathlib import Path

from batch import e, fold, num, table
from companies import T as ONE
from companies3 import companies3
from companies4 import companies4
from studyset import Studies

DATA = Path(__file__).parent.parent / "studies" / "c31-c35" / "data"
R = json.loads((DATA / "results.json").read_text(encoding="utf-8"))
CHECKS = json.loads((DATA / "checks.json").read_text(encoding="utf-8"))
IDS = ["C31", "C32", "C33", "C34", "C35"]
EVIDENCE = {**dict.fromkeys(IDS, "fmanw"), "C33": "fanw", "C35": "fanw"}   # these two use no SMARD prices
SOURCES = (
    "https://www.smard.de/en",
    "https://open-meteo.com/en/docs/historical-weather-api",
    "https://www.bundesnetzagentur.de/SharedDocs/Pressemitteilungen/DE/2024/20241120_BKZ.html",
    "https://www.bundesnetzagentur.de/SharedDocs/Pressemitteilungen/DE/2025/20250714_Hochlauf.html",
    "https://www.imws.fraunhofer.de/en/presse/pressemitteilungen/gruen-methanol-co2-wasserstoff-leuna.html",
    "https://www.mbenergy.com/en/press-releases/permit-granted-mb-energy-can-build-ammonia-import-terminal-in-hamburg",
    "https://eur-lex.europa.eu/eli/reg/2024/1789/oj/eng",
    "https://www.autobrennero.it/en/sustainability/hydrogen/projects-from-the-national-recovery-and-resilience-plan-pnrr/",
)
RELATED = {"C31": (companies3, "C14"), "C32": (companies3, "C11"), "C33": (companies4, "C16"), "C34": (companies4, "C19"), "C35": "https://github.com/errajat060/italy-h2-valley-rail-refueling-opt"}
c31, c32, c33, c34, c35 = (R[i] for i in IDS)
N = {
    "bonus": (c31["bonus"], 2), "way": (c31["way"], 2), "g5": (c31["gain"]["500"], 2), "enough": (c31["enough"], 0), "windy": (c31["windy_price"], 0), "mean": (c31["mean_price"], 0), "rebate": (c31["rebate"], 0),
    "part": (c32["share"] * 100, 0), "cold": (c32["cost"]["cold"], 0), "hot": (c32["cost"]["hot"], 0), "both": (c32["cost"]["both"], 0), "feec": (c32["fee"]["cold"], 0), "feeh": (c32["fee"]["hot"], 0),
    "need": (c32["need"], 2), "heat": (c32["heat"], 2), "stp": (c32["steam_price"], 0),
    "t7": (c33["tank"]["7"], 0), "t14": (c33["tank"]["14"], 0), "s7": (c33["small"]["7"], 0), "gwh": (c33["gwh"], 0), "gap": (c33["gap"], 0), "flow": (c33["flow"], 0), "lost": (c33["lost"], 0),
    "sh": (c34["share"] * 100, 1), "mwh": (c34["h2_mw"], 0), "emw": (c34["size"], 0), "kg": (c34["kg"], 2), "pay": (c34["need_price"], 2), "hours": (c34["hours"], 0), "earn": (c34["earned"], 0), "fix": (c34["fixed"], 0),
    "wrong": (c34["wrong"], 0), "less": (c34["less"] * 100, 1), "wob": (c34["wobbe"] * 100, 1),
    "trucks": (c35["trucks"], 0), "rush": (c35["rush"], 0), "w3": (c35["wait"]["3"], 0), "w4": (c35["wait"]["4"], 0), "two": (c35["two"], 0), "buf": (c35["buffer"], 0), "buf12": (c35["day_only"], 0),
}

T = {
    "en": {
        "h": "Questions about ports, borders and mountain roads",
        "title": "C31 to C35: questions about ports, borders and mountain roads",
        "intro": "This is the seventh set of questions. They come from places where energy is handed over: the windy grid in the east of Germany, a chemical site, a port, a border and the road over the Alps. I answered them with small models of my own. I have no affiliation with the companies, and they have not endorsed this work.",
        "desc": "Five independent small models: a cheaper grid connection for electrolyzers, steam from a methanol reactor, an ammonia tank in a port, 2 % hydrogen at a border and trucks at a hydrogen station.",
        "C31": (
            "Does a cheaper connection bring electrolyzers to the wind?",
            "In 2024 the German network agency proposed that new users pay less for a connection to the large power grid where this helps the grid. For 600 MW it names about 60 million EUR, or 12 million in the cheapest step. Is this enough to build an electrolyzer near the wind and not near the customer?",
            "Not alone. The cheaper connection saves {bonus} EUR/kg, but the way through the hydrogen network costs {way} EUR/kg. If the plant gets power for free in the 500 windiest hours, it saves another {g5} EUR/kg. About {enough} such hours per year pay for the way.",
            "EUR per kg of hydrogen. Grey: the cost of the way through the hydrogen network",
            "The plant runs in the 4,000 cheapest hours of 2025. Free power is an assumption: it stands for wind power that the grid cannot take, in the windiest hours near Cottbus. These hours are already cheap, {windy} EUR/MWh on average instead of {mean}, so free power saves less than one might think. The saving of {rebate} EUR/kW is spread over 20 years with 7 % interest. Other grid fees and taxes are left out. This is not advice for a real site.",
        ),
        "C32": (
            "Steam for the electrolyzer from the methanol reactor",
            "In Leuna, TotalEnergies, Sunfire and Fraunhofer started a test project for methanol from CO₂ and hydrogen. It uses an electrolyzer that works with hot steam. The methanol reactor gives off heat. Can this heat make all the steam?",
            "No, only {part} % of it. The steam needs {need} MWh per t of methanol, and the reaction gives {heat} MWh. The hot electrolyzer still lowers the energy cost from {cold} to {hot} EUR per t of methanol, and to {both} EUR with the heat of the reactor. Every 20 EUR/MWh of grid fees add {feec} EUR with a normal electrolyzer and {feeh} EUR with the hot one.",
            "EUR for energy per t of methanol. Grey: a normal electrolyzer",
            "Assumed: 54 kWh of power per kg of hydrogen for the normal electrolyzer and 40 kWh for the hot one, which also needs steam of 150 °C. The missing steam comes from a gas boiler at {stp} EUR/MWh. Power costs the mean market price of 2025 without fees. The heat to clean the methanol, the CO₂ and the cost of the plants are left out. Cleaning needs heat too, so less may be left for the steam. This is not a model of the real project.",
        ),
        "C33": (
            "One ammonia tank and late ships",
            "MB Energy has a permit for an ammonia terminal in the port of Hamburg for about 600,000 t per year. Ships bring a lot at once, but the customers need the same amount every day. How large must the tank be if ships are late?",
            "{t7} t, if every ship brings 30,000 t and can be up to 7 days late. With 14 days it is {t14} t. Ships with half the load save more than punctual ships: {s7} t are enough with 7 days of delay. The tank for 7 days holds {gwh} GWh of energy, almost as much as the hydrogen cavern of 230 GWh in C16.",
            "t of tank, by days of delay. Grey: ships with half the load",
            "The size of the ships and the delays are my assumptions. All customers together take {flow} t every day, and a ship comes every {gap} days. The tank never runs empty in the worst case. If one ship does not come at all, it takes {lost} t. Space that cannot be used, gas that evaporates and the loss when ammonia is split are left out. I do not know the tank that the company plans.",
        ),
        "C34": (
            "2 % hydrogen at the border",
            "EU rules for the gas network allow up to 2 % of hydrogen by volume in the natural gas at borders. Is it worth making hydrogen for this, and what does it do to the gas bill?",
            "2 % of the volume is only {sh} % of the energy. At a border point with 5,000 MW of gas, this is {mwh} MW of hydrogen from {emw} MW of electrolyzers. There the hydrogen only replaces gas and is worth {kg} EUR/kg. The plant would need {pay} EUR/kg. If the meters did not notice the hydrogen, customers would pay {wrong} million EUR per year too much.",
            "EUR per kW and year. Grey: what the electrolyzer costs",
            "The gas flow of 5,000 MW is assumed and the same in every hour. Gas costs 35 EUR/MWh and CO₂ 80 EUR/t. The electrolyzer costs 2,000 EUR per kW and runs in the {hours} hours of 2025 in which power was cheap enough. The mix has {less} % less energy per cubic metre. The Wobbe index, which matters for burners, falls by only {wob} %. Real gas companies measure the quality of the gas to avoid wrong bills.",
        ),
        "C35": (
            "Trucks at a hydrogen station in the Alps",
            "The motorway company of the Brenner route plans new hydrogen stations. For one plant it names about 2,000 kg per day and four dispensers for cars and trucks. How long would trucks wait in the rush hour, and how much hydrogen must be stored?",
            "About {w4} minutes on average with four dispensers, but {w3} minutes with three. Two separate stations with two dispensers each make the trucks wait {two} minutes, although they have the same number of dispensers. For one day the store must hold at least {buf} kg.",
            "Minutes in the queue during the rush hour. Grey: two separate stations",
            "Assumed: 40 kg and 20 minutes per truck, {trucks} trucks per day and {rush} of them in every rush hour, from 6 to 9 h and from 16 to 19 h. Trucks come at random and in my model all dispensers fit all trucks. If some of them are only for cars, trucks wait longer. The hydrogen arrives evenly all day. If all trucks came between 6 and 18 h, the store would need {buf12} kg. A real station needs more, because tanks cannot be emptied and a compressor can fail. This is not the plan of the company.",
        ),
        "b31": ["Cheaper connection", "{} free hours", "Way through the network"],
        "b32": ["Normal electrolyzer", "Hot, steam from gas", "Hot, with reactor heat"],
        "b33": ["{} days", "{} days, small ships"],
        "b34": ["Earned in 2025", "Cost per year"],
        "b35": ["{} dispensers", "2 stations with 2"],
        "g": {"C33": ("Ammonia in the tank in t, one ship 10 days late", ("All ships on time", "Fourth ship late"), "Day", "The reserve is just enough until the late ship arrives."),
              "C35": ("Hydrogen in the store in kg during one day", ("Store",), "Hour", "The store is full before the morning rush and empty after the evening rush.")},
        "gn": "Numbers of the graph",
        "open": "Open studies C31 to C35",
        "chkT": "{n} comparisons, {ok} passed, {bad} failed. The models were calculated a second time with GAMS, with two different solvers, and with GNU Octave. The heat of the steam was compared with CoolProp.",
        "licT": "My code and text: MIT licence. Power prices: Bundesnetzagentur, SMARD.de, CC BY 4.0. Weather: ERA5 from Copernicus through Open-Meteo.com, CC BY 4.0. Company names only show where a question comes from. No affiliation or endorsement, no logos and no company data beyond public facts.",
        "s": ["Power prices: Bundesnetzagentur, SMARD.de", "Weather data: ERA5, Open-Meteo.com", "Cheaper connections: Bundesnetzagentur (German)", "Fee for the hydrogen network: Bundesnetzagentur (German)", "Methanol in Leuna: Fraunhofer IMWS", "Ammonia terminal in Hamburg: MB Energy", "2 % hydrogen at borders: Regulation (EU) 2024/1789", "Hydrogen stations on the A22: Autostrada del Brennero"],
    },
    "de": {
        "h": "Fragen zu Häfen, Grenzen und Bergstraßen",
        "title": "C31 bis C35: Fragen zu Häfen, Grenzen und Bergstraßen",
        "intro": "Das ist die siebte Reihe von Fragen. Sie kommen von Orten, an denen Energie übergeben wird: aus dem windreichen Stromnetz im Osten Deutschlands, von einem Chemiestandort, aus einem Hafen, von einer Grenze und von der Straße über die Alpen. Ich habe sie mit eigenen kleinen Modellen beantwortet. Ich habe keine Verbindung zu den Unternehmen, und sie haben diese Arbeit weder geprüft noch empfohlen.",
        "desc": "Fünf unabhängige kleine Modelle: ein günstigerer Netzanschluss für Elektrolyseure, Dampf aus einem Methanolreaktor, ein Ammoniaktank im Hafen, 2 % Wasserstoff an der Grenze und Lkw an einer Wasserstofftankstelle.",
        "C31": (
            "Bringt ein günstiger Anschluss Elektrolyseure zum Wind?",
            "Die Bundesnetzagentur hat 2024 vorgeschlagen, dass neue Abnehmer für einen Anschluss an das Übertragungsnetz dort weniger zahlen, wo es dem Netz hilft. Für 600 MW nennt sie rund 60 Millionen Euro oder 12 Millionen in der günstigsten Stufe. Reicht das, um einen Elektrolyseur beim Wind statt beim Kunden zu bauen?",
            "Allein nicht. Der günstigere Anschluss spart {bonus} EUR/kg, der Weg durch das Wasserstoffnetz kostet aber {way} EUR/kg. Bekommt die Anlage in den 500 windreichsten Stunden kostenlosen Strom, spart sie weitere {g5} EUR/kg. Rund {enough} solche Stunden im Jahr bezahlen den Weg.",
            "EUR pro kg Wasserstoff. Grau: Kosten für den Weg durch das Wasserstoffnetz",
            "Die Anlage läuft in den 4.000 günstigsten Stunden von 2025. Der kostenlose Strom ist eine Annahme: Er steht für Windstrom, den das Netz nicht aufnehmen kann, in den windreichsten Stunden bei Cottbus. Diese Stunden sind ohnehin günstig, im Mittel {windy} statt {mean} EUR/MWh. Deshalb spart kostenloser Strom weniger, als man denkt. Die Ersparnis von {rebate} EUR/kW ist mit 7 % Zins auf 20 Jahre verteilt. Andere Netzentgelte und Steuern fehlen. Das ist keine Empfehlung für einen echten Standort.",
        ),
        "C32": (
            "Dampf für den Elektrolyseur aus dem Methanolreaktor",
            "In Leuna haben TotalEnergies, Sunfire und Fraunhofer ein Testprojekt für Methanol aus CO₂ und Wasserstoff gestartet. Der Elektrolyseur arbeitet dort mit heißem Dampf. Der Methanolreaktor gibt Wärme ab. Reicht sie für den ganzen Dampf?",
            "Nein, nur für {part} %. Der Dampf braucht {need} MWh pro t Methanol, die Reaktion liefert {heat} MWh. Trotzdem senkt der heiße Elektrolyseur die Energiekosten von {cold} auf {hot} EUR pro t Methanol, mit der Wärme des Reaktors auf {both} EUR. Je 20 EUR/MWh Netzentgelt kommen mit einem normalen Elektrolyseur {feec} EUR dazu, mit dem heißen {feeh} EUR.",
            "EUR für Energie pro t Methanol. Grau: normaler Elektrolyseur",
            "Angenommen: 54 kWh Strom pro kg Wasserstoff für den normalen Elektrolyseur und 40 kWh für den heißen, der zusätzlich Dampf mit 150 °C braucht. Der fehlende Dampf kommt aus einem Gaskessel für {stp} EUR/MWh. Strom kostet den mittleren Marktpreis von 2025 ohne Entgelte. Die Wärme zum Reinigen des Methanols, das CO₂ und die Kosten der Anlagen fehlen. Auch das Reinigen braucht Wärme, für den Dampf bleibt also vielleicht weniger übrig. Das ist kein Modell des echten Projekts.",
        ),
        "C33": (
            "Ein Ammoniaktank und verspätete Schiffe",
            "MB Energy hat die Genehmigung für ein Ammoniakterminal im Hamburger Hafen für rund 600.000 t im Jahr. Schiffe bringen viel auf einmal, die Kunden brauchen aber jeden Tag gleich viel. Wie groß muss der Tank sein, wenn Schiffe zu spät kommen?",
            "{t7} t, wenn jedes Schiff 30.000 t bringt und bis zu 7 Tage zu spät kommt. Bei 14 Tagen sind es {t14} t. Schiffe mit halber Ladung sparen mehr als pünktliche Schiffe: Bei 7 Tagen Verspätung reichen {s7} t. Der Tank für 7 Tage enthält {gwh} GWh Energie, fast so viel wie die Wasserstoffkaverne mit 230 GWh in C16.",
            "t Tankgröße, nach Tagen Verspätung. Grau: Schiffe mit halber Ladung",
            "Die Größe der Schiffe und die Verspätungen sind meine Annahmen. Alle Kunden zusammen nehmen jeden Tag {flow} t ab, und alle {gap} Tage kommt ein Schiff. Der Tank wird auch im schlechtesten Fall nicht leer. Fällt ein Schiff ganz aus, sind {lost} t nötig. Nicht nutzbarer Raum, verdampfendes Gas und der Verlust beim Spalten von Ammoniak fehlen. Den geplanten Tank des Unternehmens kenne ich nicht.",
        ),
        "C34": (
            "2 % Wasserstoff an der Grenze",
            "Die EU-Regeln für das Gasnetz erlauben an Grenzen bis zu 2 % Wasserstoff im Erdgas, gemessen am Volumen. Lohnt es sich, dafür Wasserstoff herzustellen, und was bedeutet das für die Gasrechnung?",
            "2 % des Volumens sind nur {sh} % der Energie. An einem Grenzpunkt mit 5.000 MW Gas sind das {mwh} MW Wasserstoff aus Elektrolyseuren mit {emw} MW. Der Wasserstoff ersetzt dort nur Gas und ist {kg} EUR/kg wert. Die Anlage bräuchte {pay} EUR/kg. Würden die Zähler den Wasserstoff nicht bemerken, zahlten die Kunden {wrong} Millionen Euro im Jahr zu viel.",
            "EUR pro kW und Jahr. Grau: Kosten des Elektrolyseurs",
            "Der Gasfluss von 5.000 MW ist angenommen und in jeder Stunde gleich. Gas kostet 35 EUR/MWh und CO₂ 80 EUR/t. Der Elektrolyseur kostet 2.000 EUR pro kW und läuft in den {hours} Stunden von 2025, in denen Strom billig genug war. Die Mischung enthält {less} % weniger Energie pro Kubikmeter. Der Wobbe-Index, der für Brenner wichtig ist, sinkt nur um {wob} %. Echte Gasnetzbetreiber messen die Gasqualität, damit die Rechnungen stimmen.",
        ),
        "C35": (
            "Lkw an einer Wasserstofftankstelle in den Alpen",
            "Die Autobahngesellschaft der Brennerstrecke plant neue Wasserstofftankstellen. Für eine Anlage nennt sie rund 2.000 kg am Tag und vier Zapfsäulen für Pkw und Lkw. Wie lange würden Lkw zur Hauptzeit warten, und wie viel Wasserstoff muss gespeichert werden?",
            "Mit vier Zapfsäulen im Mittel etwa {w4} Minuten, mit drei {w3} Minuten. An zwei getrennten Tankstellen mit je zwei Zapfsäulen warten die Lkw {two} Minuten, obwohl es gleich viele Zapfsäulen sind. Für einen Tag muss der Speicher mindestens {buf} kg fassen.",
            "Minuten Wartezeit zur Hauptzeit. Grau: zwei getrennte Tankstellen",
            "Angenommen: 40 kg und 20 Minuten pro Lkw, {trucks} Lkw am Tag und {rush} davon in jeder Hauptstunde, von 6 bis 9 Uhr und von 16 bis 19 Uhr. Die Lkw kommen zufällig, und in meinem Modell passt jede Zapfsäule für jeden Lkw. Sind einige nur für Pkw, warten Lkw länger. Der Wasserstoff kommt den ganzen Tag gleichmäßig an. Kämen alle Lkw zwischen 6 und 18 Uhr, bräuchte der Speicher {buf12} kg. Eine echte Tankstelle braucht mehr, weil Tanks nie ganz leer werden und ein Verdichter ausfallen kann. Das ist nicht der Plan der Gesellschaft.",
        ),
        "b31": ["Günstiger Anschluss", "{} Gratisstunden", "Weg durch das Netz"],
        "b32": ["Normal", "Heiß, Dampf aus Gas", "Heiß, mit Reaktorwärme"],
        "b33": ["{} Tage", "{} Tage, kleine Schiffe"],
        "b34": ["Verdient in 2025", "Kosten pro Jahr"],
        "b35": ["{} Zapfsäulen", "2 Stationen mit je 2"],
        "g": {"C33": ("Ammoniak im Tank in t, ein Schiff 10 Tage zu spät", ("Alle Schiffe pünktlich", "Viertes Schiff zu spät"), "Tag", "Die Reserve reicht gerade, bis das verspätete Schiff ankommt."),
              "C35": ("Wasserstoff im Speicher in kg an einem Tag", ("Speicher",), "Uhr", "Der Speicher ist vor dem Morgenverkehr voll und nach dem Abendverkehr leer.")},
        "gn": "Zahlen der Grafik",
        "open": "Studien C31 bis C35 öffnen",
        "chkT": "{n} Vergleiche, {ok} bestanden, {bad} nicht bestanden. Die Modelle wurden mit GAMS, mit zwei verschiedenen Lösern, und mit GNU Octave ein zweites Mal gerechnet. Die Wärme des Dampfs wurde mit CoolProp verglichen.",
        "licT": "Mein Code und Text: MIT-Lizenz. Strompreise: Bundesnetzagentur, SMARD.de, CC BY 4.0. Wetter: ERA5 von Copernicus über Open-Meteo.com, CC BY 4.0. Die Namen der Unternehmen zeigen nur, woher eine Frage kommt. Keine Verbindung, keine Empfehlung, keine Logos und keine Unternehmensdaten außer öffentlichen Fakten.",
        "s": ["Strompreise: Bundesnetzagentur, SMARD.de", "Wetterdaten: ERA5, Open-Meteo.com", "Günstigere Anschlüsse: Bundesnetzagentur", "Entgelt für das Wasserstoffnetz: Bundesnetzagentur", "Methanol in Leuna: Fraunhofer IMWS (Englisch)", "Ammoniakterminal in Hamburg: MB Energy (Englisch)", "2 % Wasserstoff an Grenzen: Verordnung (EU) 2024/1789 (Englisch)", "Wasserstofftankstellen an der A22: Brennerautobahn (Englisch)"],
    },
    "it": {
        "h": "Domande su porti, confini e strade di montagna",
        "title": "C31–C35: domande su porti, confini e strade di montagna",
        "intro": "È la settima serie di domande. Vengono da luoghi in cui l’energia passa di mano: la rete ventosa dell’est della Germania, un sito chimico, un porto, un confine e la strada che attraversa le Alpi. Ho risposto con miei piccoli modelli. Non ho legami con le aziende, che non hanno né approvato né verificato questo lavoro.",
        "desc": "Cinque piccoli modelli indipendenti: un allacciamento più economico per gli elettrolizzatori, vapore da un reattore per metanolo, un serbatoio di ammoniaca in porto, il 2 % di idrogeno al confine e i camion a una stazione di idrogeno.",
        "C31": (
            "Un allacciamento più economico porta gli elettrolizzatori verso il vento?",
            "Nel 2024 l’autorità tedesca per le reti ha proposto che i nuovi utenti paghino meno l’allacciamento alla rete di trasmissione dove questo aiuta la rete. Per 600 MW indica circa 60 milioni di euro, oppure 12 milioni nella fascia più bassa. Basta per costruire un elettrolizzatore vicino al vento e non vicino al cliente?",
            "Da solo no. L’allacciamento più economico fa risparmiare {bonus} EUR/kg, ma il trasporto nella rete dell’idrogeno costa {way} EUR/kg. Se nelle 500 ore più ventose l’elettricità è gratuita, si risparmiano altri {g5} EUR/kg. Circa {enough} ore di questo tipo all’anno pagano il trasporto.",
            "EUR per kg di idrogeno. In grigio: il costo del trasporto nella rete dell’idrogeno",
            "L’impianto funziona nelle 4.000 ore più economiche del 2025. L’elettricità gratuita è un’ipotesi: rappresenta l’energia eolica che la rete non può accogliere, nelle ore più ventose vicino a Cottbus. Queste ore costano già poco, in media {windy} invece di {mean} EUR/MWh, quindi il risparmio è minore di quanto si pensi. I {rebate} EUR/kW risparmiati sono distribuiti su 20 anni con il 7 % di interesse. Mancano altre tariffe di rete e le imposte. Non è un consiglio per un sito reale.",
        ),
        "C32": (
            "Vapore per l’elettrolizzatore dal reattore del metanolo",
            "A Leuna TotalEnergies, Sunfire e Fraunhofer hanno avviato un progetto di prova per produrre metanolo da CO₂ e idrogeno, con un elettrolizzatore che lavora con vapore caldo. Il reattore del metanolo cede calore. Basta per tutto il vapore?",
            "No, solo per il {part} %. Il vapore richiede {need} MWh per t di metanolo, la reazione ne dà {heat}. L’elettrolizzatore caldo abbassa comunque il costo dell’energia da {cold} a {hot} EUR per t di metanolo, e a {both} EUR con il calore del reattore. Ogni 20 EUR/MWh di tariffe di rete aggiungono {feec} EUR con un elettrolizzatore normale e {feeh} EUR con quello caldo.",
            "EUR di energia per t di metanolo. In grigio: elettrolizzatore normale",
            "Ipotesi: 54 kWh di elettricità per kg di idrogeno per l’elettrolizzatore normale e 40 kWh per quello caldo, che richiede anche vapore a 150 °C. Il vapore mancante viene da una caldaia a gas a {stp} EUR/MWh. L’elettricità costa il prezzo medio di mercato del 2025, senza tariffe. Mancano il calore per purificare il metanolo, la CO₂ e il costo degli impianti. Anche la purificazione richiede calore, quindi per il vapore può restarne meno. Non è un modello del progetto reale.",
        ),
        "C33": (
            "Un serbatoio di ammoniaca e navi in ritardo",
            "MB Energy ha il permesso per un terminale di ammoniaca nel porto di Amburgo da circa 600.000 t all’anno. Le navi portano molto in una volta, ma i clienti hanno bisogno della stessa quantità ogni giorno. Quanto deve essere grande il serbatoio se le navi arrivano in ritardo?",
            "{t7} t, se ogni nave porta 30.000 t e può avere fino a 7 giorni di ritardo. Con 14 giorni sono {t14} t. Navi con metà carico fanno risparmiare più delle navi puntuali: con 7 giorni di ritardo bastano {s7} t. Il serbatoio per 7 giorni contiene {gwh} GWh di energia, quasi quanto la caverna di idrogeno da 230 GWh dello studio C16.",
            "t di serbatoio, secondo i giorni di ritardo. In grigio: navi con metà carico",
            "La dimensione delle navi e i ritardi sono mie ipotesi. Tutti i clienti insieme prelevano {flow} t al giorno e una nave arriva ogni {gap} giorni. Il serbatoio non si svuota mai, neanche nel caso peggiore. Se una nave non arriva affatto, servono {lost} t. Mancano lo spazio non utilizzabile, il gas che evapora e la perdita quando si scompone l’ammoniaca. Non conosco il serbatoio previsto dall’azienda.",
        ),
        "C34": (
            "Il 2 % di idrogeno al confine",
            "Le regole europee per la rete del gas ammettono ai confini fino al 2 % di idrogeno in volume nel gas naturale. Conviene produrre idrogeno per questo, e che cosa cambia nella bolletta del gas?",
            "Il 2 % del volume è solo lo {sh} % dell’energia. In un punto di confine con 5.000 MW di gas sono {mwh} MW di idrogeno da elettrolizzatori per {emw} MW. Lì l’idrogeno sostituisce soltanto il gas e vale {kg} EUR/kg. All’impianto servirebbero {pay} EUR/kg. Se i contatori non si accorgessero dell’idrogeno, i clienti pagherebbero {wrong} milioni di euro all’anno di troppo.",
            "EUR per kW all’anno. In grigio: il costo dell’elettrolizzatore",
            "Il flusso di gas di 5.000 MW è un’ipotesi ed è uguale in ogni ora. Il gas costa 35 EUR/MWh e la CO₂ 80 EUR/t. L’elettrolizzatore costa 2.000 EUR per kW e funziona nelle {hours} ore del 2025 in cui l’elettricità costava abbastanza poco. La miscela contiene il {less} % di energia in meno per metro cubo. L’indice di Wobbe, importante per i bruciatori, scende solo dello {wob} %. I veri gestori misurano la qualità del gas per evitare bollette sbagliate.",
        ),
        "C35": (
            "Camion a una stazione di idrogeno nelle Alpi",
            "La società dell’autostrada del Brennero prevede nuove stazioni di idrogeno. Per un impianto indica circa 2.000 kg al giorno e quattro erogatori per auto e camion. Quanto aspetterebbero i camion nelle ore di punta, e quanto idrogeno bisogna accumulare?",
            "In media circa {w4} minuti con quattro erogatori, ma {w3} minuti con tre. In due stazioni separate con due erogatori ciascuna i camion aspettano {two} minuti, anche se gli erogatori sono gli stessi. Per un giorno l’accumulo deve contenere almeno {buf} kg.",
            "Minuti di attesa nell’ora di punta. In grigio: due stazioni separate",
            "Ipotesi: 40 kg e 20 minuti per camion, {trucks} camion al giorno, di cui {rush} in ogni ora di punta, dalle 6 alle 9 e dalle 16 alle 19. I camion arrivano in modo casuale e nel mio modello ogni erogatore va bene per tutti. Se alcuni sono solo per auto, i camion aspettano di più. L’idrogeno arriva in modo uniforme tutto il giorno. Se tutti i camion venissero tra le 6 e le 18, servirebbero {buf12} kg. Una stazione reale ha bisogno di più, perché i serbatoi non si svuotano del tutto e un compressore può guastarsi. Non è il piano della società.",
        ),
        "b31": ["Allacciamento economico", "{} ore gratuite", "Trasporto nella rete"],
        "b32": ["Normale", "Caldo, vapore da gas", "Caldo, con il reattore"],
        "b33": ["{} giorni", "{} giorni, navi piccole"],
        "b34": ["Guadagno nel 2025", "Costo all’anno"],
        "b35": ["{} erogatori", "2 stazioni da 2"],
        "g": {"C33": ("Ammoniaca nel serbatoio in t, una nave con 10 giorni di ritardo", ("Tutte le navi puntuali", "Quarta nave in ritardo"), "Giorno", "La riserva basta appena fino all’arrivo della nave in ritardo."),
              "C35": ("Idrogeno nell’accumulo in kg durante un giorno", ("Accumulo",), "Ora", "L’accumulo è pieno prima della punta del mattino e vuoto dopo quella della sera.")},
        "gn": "Numeri del grafico",
        "open": "Apri gli studi C31–C35",
        "chkT": "{n} confronti, {ok} superati, {bad} non superati. I modelli sono stati calcolati una seconda volta con GAMS, con due solutori diversi, e con GNU Octave. Il calore del vapore è stato confrontato con CoolProp.",
        "licT": "Il mio codice e il mio testo: licenza MIT. Prezzi dell’elettricità: Bundesnetzagentur, SMARD.de, CC BY 4.0. Meteo: ERA5 di Copernicus tramite Open-Meteo.com, CC BY 4.0. I nomi delle aziende indicano solo da dove viene la domanda. Nessun legame né approvazione, nessun logo e nessun dato aziendale oltre ai fatti pubblici.",
        "s": ["Prezzi dell’elettricità: Bundesnetzagentur, SMARD.de (inglese)", "Dati meteo: ERA5, Open-Meteo.com (inglese)", "Allacciamenti più economici: Bundesnetzagentur (tedesco)", "Tariffa della rete dell’idrogeno: Bundesnetzagentur (tedesco)", "Metanolo a Leuna: Fraunhofer IMWS (inglese)", "Terminale di ammoniaca ad Amburgo: MB Energy (inglese)", "2 % di idrogeno ai confini: regolamento (UE) 2024/1789 (inglese)", "Stazioni di idrogeno sulla A22: Autostrada del Brennero (inglese)"],
    },
    "pa": {
        "h": "ਬੰਦਰਗਾਹ, ਸਰਹੱਦ ਤੇ ਪਹਾੜੀ ਸੜਕ ਬਾਰੇ ਪੰਜ ਸਵਾਲ",
        "title": "C31 ਤੋਂ C35: ਬੰਦਰਗਾਹ, ਸਰਹੱਦ ਤੇ ਪਹਾੜੀ ਸੜਕ ਬਾਰੇ ਪੰਜ ਸਵਾਲ",
        "intro": "ਇਹ ਸਵਾਲਾਂ ਦਾ ਸੱਤਵਾਂ ਹਿੱਸਾ ਆ। ਇਹ ਉਨ੍ਹਾਂ ਥਾਵਾਂ ਬਾਰੇ ਨੇ ਜਿੱਥੇ ਊਰਜਾ ਇੱਕ ਤੋਂ ਦੂਜੇ ਕੋਲ ਜਾਂਦੀ ਆ: ਜਰਮਨੀ ਦੇ ਪੂਰਬ ’ਚ ਹਵਾ ਦੀ ਬਿਜਲੀ, ਇੱਕ ਰਸਾਇਣ ਦਾ ਕਾਰਖ਼ਾਨਾ, ਇੱਕ ਬੰਦਰਗਾਹ, ਇੱਕ ਸਰਹੱਦ ਤੇ ਐਲਪਸ ਪਹਾੜਾਂ ਦੀ ਸੜਕ। ਜਵਾਬ ਮੈਂ ਆਪਣੇ ਛੋਟੇ ਮਾਡਲਾਂ ਨਾਲ ਕੱਢੇ। ਮੇਰਾ ਇਨ੍ਹਾਂ ਕੰਪਨੀਆਂ ਨਾਲ ਕੋਈ ਸੰਬੰਧ ਨਹੀਂ, ਤੇ ਉਨ੍ਹਾਂ ਨੇ ਇਹ ਕੰਮ ਪਰਖਿਆ ਵੀ ਨਹੀਂ।",
        "desc": "ਪੰਜ ਛੋਟੇ ਮਾਡਲ: ਬਿਜਲੀ ਦਾ ਸਸਤਾ ਕੁਨੈਕਸ਼ਨ, ਮੀਥੇਨੌਲ ਬਣਾਉਣ ਵੇਲੇ ਦੀ ਗਰਮੀ ਤੋਂ ਭਾਫ਼, ਬੰਦਰਗਾਹ ’ਤੇ ਅਮੋਨੀਆ ਦੀ ਟੈਂਕੀ, ਸਰਹੱਦ ’ਤੇ 2 % ਹਾਈਡ੍ਰੋਜਨ ਤੇ ਹਾਈਡ੍ਰੋਜਨ ਪੰਪ ’ਤੇ ਟਰੱਕ।",
        "C31": (
            "ਸਸਤਾ ਕੁਨੈਕਸ਼ਨ ਮਸ਼ੀਨਾਂ ਨੂੰ ਹਵਾ ਕੋਲ ਲਿਆਊ?",
            "2024 ’ਚ ਜਰਮਨੀ ਦੇ ਬਿਜਲੀ ਮਹਿਕਮੇ ਨੇ ਕਿਹਾ ਕਿ ਜਿੱਥੇ ਤਾਰਾਂ ਨੂੰ ਫ਼ਾਇਦਾ ਹੋਵੇ, ਉੱਥੇ ਨਵਾਂ ਕੁਨੈਕਸ਼ਨ ਸਸਤਾ ਹੋਣਾ ਚਾਹੀਦਾ। 600 ਮੈਗਾਵਾਟ ਲਈ ਕਰੀਬ 6 ਕਰੋੜ ਯੂਰੋ ਲੱਗਦੇ, ਤੇ ਸਭ ਤੋਂ ਸਸਤੀ ਥਾਂ 1 ਕਰੋੜ 20 ਲੱਖ। ਕੀ ਏਨੇ ਨਾਲ ਹਾਈਡ੍ਰੋਜਨ ਬਣਾਉਣ ਵਾਲੀ ਮਸ਼ੀਨ ਗਾਹਕ ਦੀ ਥਾਂ ਹਵਾ ਕੋਲ ਲੱਗੂ?",
            "ਇਕੱਲੇ ਏਨੇ ਨਾਲ ਨਹੀਂ। ਸਸਤੇ ਕੁਨੈਕਸ਼ਨ ਨਾਲ ਕਿਲੋ ਪਿੱਛੇ {bonus} ਯੂਰੋ ਬਚਦੇ, ਪਰ ਪਾਈਪਾਂ ਰਾਹੀਂ ਭੇਜਣ ’ਤੇ {way} ਯੂਰੋ ਲੱਗਦੇ। ਜੇ ਸਾਲ ਦੇ ਸਭ ਤੋਂ ਵੱਧ ਹਵਾ ਵਾਲੇ 500 ਘੰਟੇ ਬਿਜਲੀ ਮੁਫ਼ਤ ਮਿਲੇ, ਤਾਂ {g5} ਯੂਰੋ ਹੋਰ ਬਚਦੇ। ਸਾਲ ’ਚ ਕਰੀਬ {enough} ਇਹੋ ਜਿਹੇ ਘੰਟੇ ਹੋਣ ਤਾਂ ਭੇਜਣ ਦਾ ਖ਼ਰਚਾ ਨਿਕਲ ਆਉਂਦਾ।",
            "ਹਾਈਡ੍ਰੋਜਨ ਦੇ ਕਿਲੋ ਪਿੱਛੇ ਯੂਰੋ। ਸਲੇਟੀ: ਪਾਈਪਾਂ ਰਾਹੀਂ ਭੇਜਣ ਦਾ ਖ਼ਰਚਾ",
            "ਮਸ਼ੀਨ 2025 ਦੇ ਸਭ ਤੋਂ ਸਸਤੇ 4,000 ਘੰਟੇ ਚੱਲਦੀ ਆ। ਮੁਫ਼ਤ ਬਿਜਲੀ ਮੇਰਾ ਅੰਦਾਜ਼ਾ ਆ: ਇਹ ਹਵਾ ਦੀ ਉਹ ਬਿਜਲੀ ਆ ਜਿਹੜੀ ਤਾਰਾਂ ’ਚ ਨਹੀਂ ਸਮਾਉਂਦੀ। ਇਹ ਘੰਟੇ ਪਹਿਲਾਂ ਹੀ ਸਸਤੇ ਹੁੰਦੇ, {mean} ਦੀ ਥਾਂ {windy} ਯੂਰੋ, ਇਸ ਕਰਕੇ ਬੱਚਤ ਸੋਚ ਨਾਲੋਂ ਘੱਟ ਆ। ਕਿਲੋਵਾਟ ਪਿੱਛੇ {rebate} ਯੂਰੋ ਦੀ ਬੱਚਤ 7 % ਵਿਆਜ ਨਾਲ 20 ਸਾਲਾਂ ’ਤੇ ਵੰਡੀ ਆ। ਹੋਰ ਕਿਰਾਏ ਤੇ ਟੈਕਸ ਨਹੀਂ ਗਿਣੇ। ਇਹ ਕਿਸੇ ਅਸਲੀ ਥਾਂ ਲਈ ਸਲਾਹ ਨਹੀਂ।",
        ),
        "C32": (
            "ਮੀਥੇਨੌਲ ਦੀ ਗਰਮੀ ਤੋਂ ਮਸ਼ੀਨ ਲਈ ਭਾਫ਼",
            "ਜਰਮਨੀ ਦੇ ਲੋਇਨਾ ਸ਼ਹਿਰ ’ਚ TotalEnergies, Sunfire ਤੇ Fraunhofer ਨੇ CO₂ ਤੇ ਹਾਈਡ੍ਰੋਜਨ ਤੋਂ ਮੀਥੇਨੌਲ ਬਣਾਉਣ ਦੀ ਪਰਖ ਸ਼ੁਰੂ ਕੀਤੀ। ਉੱਥੇ ਹਾਈਡ੍ਰੋਜਨ ਵਾਲੀ ਮਸ਼ੀਨ ਗਰਮ ਭਾਫ਼ ਨਾਲ ਚੱਲਦੀ ਆ। ਮੀਥੇਨੌਲ ਬਣਦੇ ਵੇਲੇ ਗਰਮੀ ਨਿਕਲਦੀ ਆ। ਕੀ ਇਸ ਗਰਮੀ ਨਾਲ ਸਾਰੀ ਭਾਫ਼ ਬਣ ਜਾਊ?",
            "ਨਹੀਂ, ਸਿਰਫ਼ {part} %। ਇੱਕ ਟਨ ਮੀਥੇਨੌਲ ਲਈ ਭਾਫ਼ ਨੂੰ {need} ਮੈਗਾਵਾਟ-ਘੰਟੇ ਗਰਮੀ ਚਾਹੀਦੀ ਆ, ਤੇ ਮਿਲਦੀ {heat} ਆ। ਫਿਰ ਵੀ ਗਰਮ ਮਸ਼ੀਨ ਨਾਲ ਊਰਜਾ ਦਾ ਖ਼ਰਚਾ ਟਨ ਪਿੱਛੇ {cold} ਤੋਂ ਘਟ ਕੇ {hot} ਯੂਰੋ ਰਹਿ ਜਾਂਦਾ, ਤੇ ਇਹ ਗਰਮੀ ਵਰਤ ਕੇ {both} ਯੂਰੋ। ਬਿਜਲੀ ’ਤੇ 20 ਯੂਰੋ ਕਿਰਾਇਆ ਹੋਰ ਲੱਗੇ ਤਾਂ ਆਮ ਮਸ਼ੀਨ ਨਾਲ {feec} ਯੂਰੋ ਵਧਦੇ, ਗਰਮ ਨਾਲ {feeh}।",
            "ਇੱਕ ਟਨ ਮੀਥੇਨੌਲ ਲਈ ਊਰਜਾ ਦਾ ਖ਼ਰਚਾ, ਯੂਰੋ। ਸਲੇਟੀ: ਆਮ ਮਸ਼ੀਨ",
            "ਮੇਰੇ ਅੰਦਾਜ਼ੇ: ਆਮ ਮਸ਼ੀਨ ਨੂੰ ਇੱਕ ਕਿਲੋ ਹਾਈਡ੍ਰੋਜਨ ਲਈ 54 ਯੂਨਿਟ ਬਿਜਲੀ ਲੱਗਦੀ, ਗਰਮ ਮਸ਼ੀਨ ਨੂੰ 40, ਪਰ ਉਹਨੂੰ 150 ਡਿਗਰੀ ਦੀ ਭਾਫ਼ ਵੀ ਚਾਹੀਦੀ ਆ। ਬਾਕੀ ਭਾਫ਼ ਗੈਸ ਨਾਲ ਬਣਦੀ ਆ, {stp} ਯੂਰੋ ਦੇ ਭਾਅ। ਬਿਜਲੀ 2025 ਦੇ ਔਸਤ ਭਾਅ ’ਤੇ ਆ, ਕਿਰਾਏ ਤੋਂ ਬਿਨਾਂ। ਮੀਥੇਨੌਲ ਸਾਫ਼ ਕਰਨ ਦੀ ਗਰਮੀ, CO₂ ਤੇ ਕਾਰਖ਼ਾਨੇ ਦਾ ਖ਼ਰਚਾ ਨਹੀਂ ਗਿਣਿਆ। ਸਾਫ਼ ਕਰਨ ਨੂੰ ਵੀ ਗਰਮੀ ਲੱਗਦੀ ਆ, ਇਸ ਕਰਕੇ ਭਾਫ਼ ਲਈ ਘੱਟ ਬਚ ਸਕਦੀ ਆ। ਇਹ ਅਸਲੀ ਕਾਰਖ਼ਾਨੇ ਦਾ ਮਾਡਲ ਨਹੀਂ।",
        ),
        "C33": (
            "ਅਮੋਨੀਆ ਦੀ ਟੈਂਕੀ ਤੇ ਲੇਟ ਜਹਾਜ਼",
            "MB Energy ਨੂੰ ਹੈਮਬਰਗ ਦੀ ਬੰਦਰਗਾਹ ’ਤੇ ਸਾਲ ਦਾ ਕਰੀਬ 6 ਲੱਖ ਟਨ ਅਮੋਨੀਆ ਲਾਹੁਣ ਦੀ ਮਨਜ਼ੂਰੀ ਮਿਲੀ ਆ। ਜਹਾਜ਼ ਇੱਕੋ ਵਾਰੀ ਬਹੁਤ ਮਾਲ ਲਿਆਉਂਦਾ, ਪਰ ਗਾਹਕਾਂ ਨੂੰ ਰੋਜ਼ ਇੱਕੋ ਜਿੰਨਾ ਚਾਹੀਦਾ। ਜਹਾਜ਼ ਲੇਟ ਹੋ ਜਾਵੇ ਤਾਂ ਟੈਂਕੀ ਕਿੰਨੀ ਵੱਡੀ ਚਾਹੀਦੀ ਆ?",
            "{t7} ਟਨ, ਜੇ ਹਰ ਜਹਾਜ਼ 30,000 ਟਨ ਲਿਆਵੇ ਤੇ 7 ਦਿਨ ਤੱਕ ਲੇਟ ਹੋ ਸਕੇ। 14 ਦਿਨ ਲਈ {t14} ਟਨ। ਅੱਧੇ ਮਾਲ ਵਾਲੇ ਜਹਾਜ਼ਾਂ ਨਾਲ ਹੋਰ ਵੀ ਬੱਚਤ ਆ: 7 ਦਿਨ ਲੇਟ ਹੋਣ ’ਤੇ {s7} ਟਨ ਨਾਲ ਸਰ ਜਾਂਦਾ। 7 ਦਿਨ ਵਾਲੀ ਟੈਂਕੀ ’ਚ {gwh} ਗੀਗਾਵਾਟ-ਘੰਟੇ ਊਰਜਾ ਆ, ਕਰੀਬ ਓਨੀ ਜਿੰਨੀ C16 ਵਾਲੇ ਹਾਈਡ੍ਰੋਜਨ ਦੇ ਗੋਦਾਮ ’ਚ (230)।",
            "ਟੈਂਕੀ ਕਿੰਨੇ ਟਨ ਦੀ, ਜਹਾਜ਼ ਕਿੰਨੇ ਦਿਨ ਲੇਟ। ਸਲੇਟੀ: ਅੱਧੇ ਮਾਲ ਵਾਲੇ ਜਹਾਜ਼",
            "ਜਹਾਜ਼ ਦਾ ਮਾਲ ਤੇ ਲੇਟ ਹੋਣ ਦੇ ਦਿਨ ਮੇਰੇ ਅੰਦਾਜ਼ੇ ਨੇ। ਸਾਰੇ ਗਾਹਕ ਰਲ ਕੇ ਰੋਜ਼ {flow} ਟਨ ਲੈਂਦੇ, ਤੇ ਹਰ {gap} ਦਿਨਾਂ ਬਾਅਦ ਜਹਾਜ਼ ਆਉਂਦਾ। ਮਾੜੇ ਤੋਂ ਮਾੜੇ ਵੇਲੇ ਵੀ ਟੈਂਕੀ ਖ਼ਾਲੀ ਨਹੀਂ ਹੁੰਦੀ। ਜੇ ਇੱਕ ਜਹਾਜ਼ ਆਵੇ ਹੀ ਨਾ, ਤਾਂ {lost} ਟਨ ਚਾਹੀਦੇ। ਜਿਹੜੀ ਥਾਂ ਵਰਤੀ ਨਹੀਂ ਜਾਂਦੀ, ਜਿਹੜੀ ਗੈਸ ਉੱਡ ਜਾਂਦੀ ਤੇ ਅਮੋਨੀਆ ਤੋੜਨ ਵੇਲੇ ਦਾ ਨੁਕਸਾਨ ਨਹੀਂ ਗਿਣਿਆ। ਕੰਪਨੀ ਕਿੰਨੀ ਟੈਂਕੀ ਬਣਾਊ, ਮੈਨੂੰ ਨਹੀਂ ਪਤਾ।",
        ),
        "C34": (
            "ਸਰਹੱਦ ’ਤੇ 2 % ਹਾਈਡ੍ਰੋਜਨ",
            "ਯੂਰਪ ਦੇ ਕਾਨੂੰਨ ਮੁਤਾਬਕ ਸਰਹੱਦ ’ਤੇ ਗੈਸ ’ਚ 2 % ਤੱਕ ਹਾਈਡ੍ਰੋਜਨ ਰਲੀ ਹੋ ਸਕਦੀ ਆ। ਕੀ ਇਹਦੇ ਲਈ ਹਾਈਡ੍ਰੋਜਨ ਬਣਾਉਣ ਦਾ ਫ਼ਾਇਦਾ, ਤੇ ਗੈਸ ਦੇ ਬਿੱਲ ’ਤੇ ਕੀ ਅਸਰ ਪੈਂਦਾ?",
            "2 % ਗੈਸ ’ਚ ਸਿਰਫ਼ {sh} % ਊਰਜਾ ਹਾਈਡ੍ਰੋਜਨ ਦੀ ਆ। ਜਿੱਥੋਂ 5,000 ਮੈਗਾਵਾਟ ਗੈਸ ਲੰਘਦੀ, ਉੱਥੇ ਇਹ {mwh} ਮੈਗਾਵਾਟ ਹਾਈਡ੍ਰੋਜਨ ਬਣਦੀ, ਤੇ ਮਸ਼ੀਨਾਂ {emw} ਮੈਗਾਵਾਟ ਦੀਆਂ। ਉੱਥੇ ਹਾਈਡ੍ਰੋਜਨ ਦਾ ਮੁੱਲ ਗੈਸ ਜਿੰਨਾ ਹੀ ਆ, ਕਿਲੋ ਦਾ {kg} ਯੂਰੋ। ਮਸ਼ੀਨ ਦਾ ਖ਼ਰਚਾ ਕੱਢਣ ਲਈ {pay} ਯੂਰੋ ਚਾਹੀਦੇ। ਜੇ ਮੀਟਰ ਨੂੰ ਹਾਈਡ੍ਰੋਜਨ ਦਾ ਪਤਾ ਨਾ ਲੱਗੇ, ਤਾਂ ਲੋਕ ਸਾਲ ਦੇ {wrong} ਮਿਲੀਅਨ ਯੂਰੋ ਵੱਧ ਦੇਣਗੇ।",
            "ਕਿਲੋਵਾਟ ਪਿੱਛੇ ਸਾਲ ਦੇ ਯੂਰੋ। ਸਲੇਟੀ: ਮਸ਼ੀਨ ਦਾ ਖ਼ਰਚਾ",
            "5,000 ਮੈਗਾਵਾਟ ਗੈਸ ਮੇਰਾ ਅੰਦਾਜ਼ਾ ਆ, ਹਰ ਘੰਟੇ ਇੱਕੋ ਜਿੰਨੀ। ਗੈਸ 35 ਯੂਰੋ ਤੇ CO₂ 80 ਯੂਰੋ ਟਨ। ਮਸ਼ੀਨ ਕਿਲੋਵਾਟ ਪਿੱਛੇ 2,000 ਯੂਰੋ ਦੀ ਆ, ਤੇ 2025 ਦੇ ਉਹ {hours} ਘੰਟੇ ਚੱਲਦੀ ਜਦੋਂ ਬਿਜਲੀ ਸਸਤੀ ਸੀ। ਰਲੀ ਹੋਈ ਗੈਸ ’ਚ {less} % ਘੱਟ ਊਰਜਾ ਆ। ਚੁੱਲ੍ਹੇ ਦੀ ਅੱਗ ’ਤੇ ਅਸਰ (ਵੌਬੇ ਨੰਬਰ) ਸਿਰਫ਼ {wob} % ਆ। ਅਸਲ ’ਚ ਗੈਸ ਕੰਪਨੀਆਂ ਗੈਸ ਪਰਖਦੀਆਂ ਰਹਿੰਦੀਆਂ, ਤਾਂ ਕਿ ਬਿੱਲ ਠੀਕ ਬਣੇ।",
        ),
        "C35": (
            "ਪਹਾੜਾਂ ’ਚ ਹਾਈਡ੍ਰੋਜਨ ਪੰਪ ’ਤੇ ਟਰੱਕ",
            "ਇਟਲੀ ਦੀ ਬ੍ਰੈਨਰ ਸੜਕ ਵਾਲੀ ਕੰਪਨੀ ਹਾਈਡ੍ਰੋਜਨ ਦੇ ਨਵੇਂ ਪੰਪ ਲਾਉਣ ਲੱਗੀ ਆ। ਇੱਕ ਪੰਪ ਲਈ ਉਹ ਰੋਜ਼ ਦੇ ਕਰੀਬ 2,000 ਕਿਲੋ ਤੇ ਕਾਰਾਂ-ਟਰੱਕਾਂ ਲਈ ਚਾਰ ਨੋਜ਼ਲਾਂ ਦੱਸਦੀ ਆ। ਭੀੜ ਵੇਲੇ ਟਰੱਕਾਂ ਨੂੰ ਕਿੰਨਾ ਚਿਰ ਖੜ੍ਹਨਾ ਪਊ, ਤੇ ਕਿੰਨੀ ਹਾਈਡ੍ਰੋਜਨ ਸਾਂਭਣੀ ਪਊ?",
            "ਚਾਰ ਨੋਜ਼ਲਾਂ ਨਾਲ ਔਸਤ ਕਰੀਬ {w4} ਮਿੰਟ, ਪਰ ਤਿੰਨ ਨਾਲ {w3} ਮਿੰਟ। ਜੇ ਦੋ-ਦੋ ਨੋਜ਼ਲਾਂ ਵਾਲੇ ਦੋ ਵੱਖਰੇ ਪੰਪ ਹੋਣ, ਤਾਂ {two} ਮਿੰਟ ਖੜ੍ਹਨਾ ਪੈਂਦਾ, ਭਾਵੇਂ ਨੋਜ਼ਲਾਂ ਓਨੀਆਂ ਹੀ ਨੇ। ਇੱਕ ਦਿਨ ਲਈ ਘੱਟੋ-ਘੱਟ {buf} ਕਿਲੋ ਸਾਂਭਣੀ ਪੈਂਦੀ ਆ।",
            "ਭੀੜ ਵੇਲੇ ਲਾਈਨ ’ਚ ਮਿੰਟ। ਸਲੇਟੀ: ਦੋ ਵੱਖਰੇ ਪੰਪ",
            "ਮੇਰੇ ਅੰਦਾਜ਼ੇ: ਹਰ ਟਰੱਕ ’ਚ 40 ਕਿਲੋ ਤੇ 20 ਮਿੰਟ, ਦਿਨ ਦੇ {trucks} ਟਰੱਕ, ਤੇ ਭੀੜ ਦੇ ਹਰ ਘੰਟੇ {rush}, ਸਵੇਰੇ 6 ਤੋਂ 9 ਤੇ ਸ਼ਾਮ 4 ਤੋਂ 7 ਵਜੇ। ਟਰੱਕ ਕਿਸੇ ਵੇਲੇ ਵੀ ਆ ਜਾਂਦੇ, ਤੇ ਮੇਰੇ ਮਾਡਲ ’ਚ ਹਰ ਨੋਜ਼ਲ ਹਰ ਟਰੱਕ ਨੂੰ ਲੱਗਦੀ। ਜੇ ਕੁਝ ਸਿਰਫ਼ ਕਾਰਾਂ ਲਈ ਹੋਣ, ਤਾਂ ਟਰੱਕ ਹੋਰ ਖੜ੍ਹਨਗੇ। ਹਾਈਡ੍ਰੋਜਨ ਸਾਰਾ ਦਿਨ ਇੱਕੋ ਜਿਹੀ ਆਉਂਦੀ ਆ। ਜੇ ਸਾਰੇ ਟਰੱਕ ਸਵੇਰੇ 6 ਤੋਂ ਸ਼ਾਮ 6 ਵਜੇ ਤੱਕ ਆਉਣ, ਤਾਂ {buf12} ਕਿਲੋ ਚਾਹੀਦੀ। ਅਸਲੀ ਪੰਪ ਨੂੰ ਹੋਰ ਵੱਧ ਚਾਹੀਦੀ, ਕਿਉਂਕਿ ਟੈਂਕੀ ਪੂਰੀ ਖ਼ਾਲੀ ਨਹੀਂ ਹੁੰਦੀ ਤੇ ਮਸ਼ੀਨ ਖ਼ਰਾਬ ਵੀ ਹੋ ਸਕਦੀ। ਇਹ ਕੰਪਨੀ ਦੀ ਯੋਜਨਾ ਨਹੀਂ।",
        ),
        "b31": ["ਸਸਤਾ ਕੁਨੈਕਸ਼ਨ", "{} ਮੁਫ਼ਤ ਘੰਟੇ", "ਪਾਈਪਾਂ ਦਾ ਖ਼ਰਚਾ"],
        "b32": ["ਆਮ ਮਸ਼ੀਨ", "ਗਰਮ, ਭਾਫ਼ ਗੈਸ ਤੋਂ", "ਗਰਮ, ਗਰਮੀ ਵਰਤ ਕੇ"],
        "b33": ["{} ਦਿਨ", "{} ਦਿਨ, ਛੋਟੇ ਜਹਾਜ਼"],
        "b34": ["2025 ਦੀ ਕਮਾਈ", "ਸਾਲ ਦਾ ਖ਼ਰਚਾ"],
        "b35": ["{} ਨੋਜ਼ਲਾਂ", "2 ਪੰਪ, 2-2 ਨੋਜ਼ਲਾਂ"],
        "g": {"C33": ("ਟੈਂਕੀ ’ਚ ਅਮੋਨੀਆ, ਟਨ, ਇੱਕ ਜਹਾਜ਼ 10 ਦਿਨ ਲੇਟ", ("ਸਾਰੇ ਜਹਾਜ਼ ਵੇਲੇ ਸਿਰ", "ਚੌਥਾ ਜਹਾਜ਼ ਲੇਟ"), "ਦਿਨ", "ਲੇਟ ਜਹਾਜ਼ ਦੇ ਆਉਣ ਤੱਕ ਬਚਿਆ ਮਾਲ ਮਸਾਂ ਪੂਰਾ ਹੁੰਦਾ।"),
              "C35": ("ਇੱਕ ਦਿਨ ’ਚ ਸਾਂਭੀ ਹਾਈਡ੍ਰੋਜਨ, ਕਿਲੋ", ("ਹਾਈਡ੍ਰੋਜਨ",), "ਵਜੇ", "ਸਵੇਰ ਦੀ ਭੀੜ ਤੋਂ ਪਹਿਲਾਂ ਟੈਂਕੀ ਭਰੀ ਹੁੰਦੀ ਆ, ਤੇ ਸ਼ਾਮ ਦੀ ਭੀੜ ਤੋਂ ਬਾਅਦ ਖ਼ਾਲੀ।")},
        "gn": "ਗ੍ਰਾਫ਼ ਦੇ ਅੰਕੜੇ",
        "open": "C31 ਤੋਂ C35 ਖੋਲ੍ਹੋ",
        "chkT": "{n} ਮੁਕਾਬਲੇ, {ok} ਠੀਕ, {bad} ਗ਼ਲਤ। ਮਾਡਲ GAMS ਦੇ ਦੋ ਤਰੀਕਿਆਂ ਨਾਲ ਤੇ GNU Octave ’ਚ ਦੂਜੀ ਵਾਰ ਗਿਣੇ। ਭਾਫ਼ ਦੀ ਗਰਮੀ CoolProp ਨਾਲ ਮਿਲਾਈ।",
        "licT": "ਮੇਰਾ ਕੋਡ ਤੇ ਲਿਖਤ: MIT ਲਾਇਸੰਸ। ਬਿਜਲੀ ਦੇ ਭਾਅ: Bundesnetzagentur, SMARD.de, CC BY 4.0। ਮੌਸਮ: Copernicus ਦਾ ERA5, Open-Meteo.com ਤੋਂ, CC BY 4.0। ਕੰਪਨੀਆਂ ਦੇ ਨਾਂ ਸਿਰਫ਼ ਇਹ ਦੱਸਦੇ ਕਿ ਸਵਾਲ ਕਿੱਥੋਂ ਆਇਆ। ਮੇਰਾ ਉਨ੍ਹਾਂ ਨਾਲ ਕੋਈ ਸੰਬੰਧ ਨਹੀਂ, ਕੋਈ ਲੋਗੋ ਨਹੀਂ ਤੇ ਛਪੀ ਜਾਣਕਾਰੀ ਤੋਂ ਬਿਨਾਂ ਕੋਈ ਅੰਕੜਾ ਨਹੀਂ।",
        "s": ["ਬਿਜਲੀ ਦੇ ਭਾਅ: Bundesnetzagentur, SMARD.de (ਅੰਗਰੇਜ਼ੀ)", "ਮੌਸਮ ਦੇ ਅੰਕੜੇ: ERA5, Open-Meteo.com (ਅੰਗਰੇਜ਼ੀ)", "ਸਸਤਾ ਕੁਨੈਕਸ਼ਨ: Bundesnetzagentur (ਜਰਮਨ)", "ਪਾਈਪਾਂ ਦਾ ਕਿਰਾਇਆ: Bundesnetzagentur (ਜਰਮਨ)", "ਲੋਇਨਾ ’ਚ ਮੀਥੇਨੌਲ: Fraunhofer IMWS (ਅੰਗਰੇਜ਼ੀ)", "ਹੈਮਬਰਗ ’ਚ ਅਮੋਨੀਆ: MB Energy (ਅੰਗਰੇਜ਼ੀ)", "ਸਰਹੱਦ ’ਤੇ 2 % ਹਾਈਡ੍ਰੋਜਨ: ਯੂਰਪ ਦਾ ਕਾਨੂੰਨ 2024/1789 (ਅੰਗਰੇਜ਼ੀ)", "A22 ’ਤੇ ਹਾਈਡ੍ਰੋਜਨ ਪੰਪ: Autostrada del Brennero (ਅੰਗਰੇਜ਼ੀ)"],
    },
}
# badges and short labels are the same as for C01 to C05
SHARED = ("ev", "rel", "lim", "chk", "chkM", "cols", "lic", "src", "fig", "sources")
T = {code: {**{k: v for k, v in ONE[code].items() if k in SHARED}, **t} for code, t in T.items()}


def bars(i, code):
    """Label, value, decimals, unit of every bar. A fifth entry makes the bar grey."""
    t = T[code]
    if i == "C31":
        return [(t["b31"][0], c31["bonus"], 2, ""), *((t["b31"][1].format(num(int(k), code, 0)), c31["gain"][k], 2, "") for k in ("250", "500", "1000")), (t["b31"][2], c31["way"], 2, "", "grey")]
    if i == "C32":
        return [(name, c32["cost"][k], 0, "", *(["grey"] if k == "cold" else [])) for name, k in zip(t["b32"], ("cold", "hot", "both"), strict=True)]
    if i == "C33":
        return [*((t["b33"][0].format(k), v, 0, "") for k, v in c33["tank"].items()), (t["b33"][1].format(7), c33["small"]["7"], 0, "", "grey")]
    if i == "C34":
        return [(t["b34"][0], c34["earned"], 0, ""), (t["b34"][1], c34["fixed"], 0, "", "grey")]
    return [*((t["b35"][0].format(k), v, 1, "") for k, v in c35["wait"].items()), (t["b35"][1], c35["two"], 1, "", "grey")]


INK, LEFT, RIGHT, TOP, BOTTOM = "#334155", 54, 346, 12, 196
LINES = {   # x values, lines with colours, steps of the y axis, steps of the x axis, rows of the table
    "C33": (c33["days"], ((c33["plan"], "#B45309"), (c33["late"], "#0F766E")), range(0, 50001, 10000), range(0, 101, 25), 20),
    "C35": (list(range(25)), ((c35["level"], "#0F766E"),), range(0, 801, 200), range(0, 25, 6), 3),
}


def lines_graph(text, note, line, code, places=0):
    """A graph with a legend, a sentence and the numbers as a table. No script needed. places: decimals in the table."""
    title, names, axis, sentence = text
    xs, lines, ys, ticks, every = line

    def px(x):
        return round(LEFT + x / xs[-1] * (RIGHT - LEFT), 1)

    def py(y):
        return round(BOTTOM - y / ys[-1] * (BOTTOM - TOP), 1)

    grid = "".join(f'<path d="M{LEFT} {py(y)}H{RIGHT}" stroke="{"#E2E8F0" if y else "#64748B"}"/><text x="{LEFT - 6}" y="{py(y) + 4}" text-anchor="end">{num(y, code, 0)}</text>' for y in ys)
    grid += "".join(f'<text x="{px(x)}" y="{BOTTOM + 18}" text-anchor="{"middle" if px(x) < RIGHT - 9 or x < 1000 else "end"}">{num(x, code, 0)}</text>' for x in ticks)
    draw = "".join(f'<path d="M{"L".join(f"{px(x)} {py(y)}" for x, y in zip(xs, v, strict=True))}" fill="none" stroke="{c}" stroke-width="2" stroke-linejoin="round"/>' for v, c in lines)
    legend = "" if len(lines) == 1 else '<ul style="display:flex;flex-wrap:wrap;gap:4px 16px;margin:4px 0;font-size:14px">' + "".join(
        f'<li style="display:flex;align-items:center;gap:6px"><svg width="18" height="4" aria-hidden="true"><path d="M0 2H18" stroke="{c}" stroke-width="4"/></svg>{e(n)}</li>' for n, (_, c) in zip(names, lines, strict=True)) + "</ul>"
    rows = [(num(x, code, 0), *(num(v[k], code, places) for v, _ in lines)) for k, x in enumerate(xs) if k % every == 0]
    return (f'<figure class="gg" style="margin:16px 0"><figcaption class="gc">{e(title)}</figcaption>{legend}'
            f'<svg viewBox="0 0 360 222" role="img" aria-label="{e(title)}. {e(sentence)}" style="display:block;width:100%;height:auto" font-size="14" fill="{INK}">{grid}{draw}</svg>'
            f'<p>{e(sentence)}</p></figure>{fold(note, table((axis, *names), rows))}')


def graph(i, code):
    return lines_graph(T[code]["g"][i], T[code]["gn"], LINES[i], code) if i in LINES else ""


companies7 = Studies(IDS, T, N, CHECKS, bars, EVIDENCE, "c31-c35", "company-questions-7", "companies-7", "company_batch7_dispatch.png", (1650, 1800), SOURCES, RELATED, graph)
