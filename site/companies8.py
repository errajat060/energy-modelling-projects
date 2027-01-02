"""C36 to C40: an eighth set of independent studies with questions behind green hydrogen for industry, in English, German, Italian and Punjabi.

Every calculated number on the page is read from studies/c36-c40/data/results.json and checks.json.
No affiliation with the named companies and no endorsement. No logos, no copied press text.
"""
import json
from pathlib import Path

from companies import T as ONE
from companies import companies
from companies4 import companies4
from companies5 import companies5
from companies6 import companies6
from companies7 import lines_graph
from germany import germany
from studyset import Studies

DATA = Path(__file__).parent.parent / "studies" / "c36-c40" / "data"
R = json.loads((DATA / "results.json").read_text(encoding="utf-8"))
CHECKS = json.loads((DATA / "checks.json").read_text(encoding="utf-8"))
IDS = ["C36", "C37", "C38", "C39", "C40"]
EVIDENCE = {**dict.fromkeys(IDS, "fmanw"), "C36": "fanw", "C38": "fanw"}   # these two use weather data, but no SMARD prices
SOURCES = (
    "https://www.smard.de/en",
    "https://open-meteo.com/en/docs/historical-weather-api",
    "https://www.siemens-energy.com/global/en/home/press-releases/siemens-energy-wins-contract-for-large-scale-hydrogen-project-fr.html",
    "https://cordis.europa.eu/article/id/463255-two-power-deals-for-renewable-hydrogen-electrolyser",
    "https://www.amprion.net/Energy-Market/Market-Platform/Control-Energy/",
    "https://bp.com/de_de/germany/home/presse/pressemeldungen/pm-2024-12-18-bp-verkuendet-investitionsentscheidung-fuer-projekt-lingen-green-hydrogen.html",
    "https://eur-lex.europa.eu/eli/reg_del/2023/1184/oj/eng",
    "https://www.linde.com/clean-energy/our-h2-technology/electrolysis-for-green-hydrogen-production",
    "https://www.hydrogen.energy.gov/pdfs/19001_hydrogen_liquefaction_costs.pdf",
    "https://www.airliquide.com/trailblazer-electrolyzer",
    "https://www.osti.gov/servlets/purl/1977085",
)
RELATED = {"C36": (companies, "C01"), "C37": (germany, "P34"), "C38": (companies4, "C18"), "C39": (companies6, "C28"), "C40": (companies5, "C21")}
c36, c37, c38, c39, c40 = (R[i] for i in IDS)
MORE = json.loads((DATA / "follow_up.json").read_text(encoding="utf-8"))   # later results from the repositories of the five studies
ONE_B, EIGHT = c36["blocks"]["1"], c36["blocks"]["8"]
FIVE = c37["5.0"]
N = {
    "t1": (ONE_B["t"], 0), "t8": (EIGHT["t"], 0), "s1": (ONE_B["stopped"], 0), "s8": (EIGHT["stopped"], 0), "r8": (c36["repair"]["8"] * 100, 0),
    "best": (FIVE["best"], 2), "less": (FIVE["less"], 0), "more": (FIVE["more"], 0), "free": (FIVE["free"] * 100, 0), "b4": (c37["4.0"]["best"], 2), "b6": (c37["6.0"]["best"], 2),
    "l1": (MORE["start_loss"]["1"] * 100, 1), "l8": (MORE["start_loss"]["8"] * 100, 1), "pem": (MORE["warm"]["PEM"], 2), "alk": (MORE["warm"]["alkaline"], 2),
    "month": (c38["month"], 0), "hour": (c38["hour"], 0), "same": (c38["t_same"], 0), "calm": (c38["calm"], 0),
    "kmn": (c39["km"]["new"], 0), "kmo": (c39["km"]["old"], 0), "kmb": (c39["km"]["big_new"], 0), "gas": (c39["gas_kwh"], 1), "share": (c39["share"] * 100, 0), "tl": (c39["trucks"]["liquid"], 0), "tn": (c39["trucks"]["new"], 0), "to": (c39["trucks"]["old"], 0),
    "w400": (MORE["wind"]["battery_400_mwh"], 0), "w150": (MORE["wind"]["plant_150_mw"], 0), "near": (MORE["distance"]["p10"], 0), "far": (MORE["distance"]["p90"], 0),
    "none20": (MORE["store"]["20_mw_none"], 2), "none25": (MORE["store"]["25_mw_none"], 2), "day25": (MORE["store"]["25_mw_24_h"], 2),
    "cheap": (c40["cheaper"], 2), "extra": (c40["extra"], 2), "oxy": (c40["oxygen_eur"], 2), "oxt": (c40["oxygen_t"], 0), "okwh": (c40["saved_kwh"], 1), "ten": (c40["ten"], 0), "fair": (c40["fair"], 0),
}

T = {
    "en": {
        "h": "Questions behind green hydrogen for industry",
        "title": "C36 to C40: questions behind green hydrogen for industry",
        "intro": "This is the eighth set of questions. They come from public plans for electrolyzers at refineries and chemical sites in Germany. I answered them with small models of my own. I have no affiliation with the companies, and they have not endorsed this work.",
        "desc": "Five independent small models: one large electrolyzer or many blocks, a reserve for the power grid, green hydrogen by the month or by the hour, liquid hydrogen on the road and the value of oxygen.",
        "C36": (
            "One large block or many small ones",
            "EWE is building an electrolyzer plant in Emden that takes about 320 MW. If a plant of this size follows the wind, what changes if it has many small blocks instead of one large one?",
            "It stands still less often. Eight blocks make {t8} t per year, one block {t1} t. One large block must stop in {s1} hours, because the wind gives less than its lowest load. Eight blocks stop in {s8} hours. If one of the eight is broken all year, only {r8} % of the hydrogen is lost, because the plant is rarely full. A cold start makes the difference larger: if it takes 50 minutes, one block loses {l1} % of its hydrogen and eight blocks only {l8} %.",
            "Hours per year without hydrogen. Grey: one large block",
            "The plant gets power only from wind farms with 500 MW near the coast. Every block needs at least 25 % of its full load. The wind comes from one place near Papenburg in 2025, so it is less steady than many wind farms together. The first numbers leave out the time to start. The wear from stops is missing in all of them. I do not know how many blocks the real plant has or how it gets its power.",
        ),
        "C37": (
            "What a reserve for the grid costs",
            "Shell is building an electrolyzer with 100 MW at its Rheinland site. Such a plant can help the power grid by using less or more power on call. What must the grid pay at least, so that the plant does not lose money by waiting?",
            "Very little, if the plant may choose. It then loses {best} EUR per MW and hour on average, and nothing at all in {free} % of the four-hour blocks. When power is cheap, it runs and can promise to use less. When power is dear, it stands still and can promise to use more. If it always had to promise the same, it would lose {less} EUR for less or {more} EUR for more. But a cold plant starts too slowly for any reserve. If it stays warm at its lowest load, free choice costs {pem} EUR for a PEM plant and {alk} EUR for an alkaline plant.",
            "EUR per MW and hour. Grey: always the same promise",
            "The refinery pays 5 EUR/kg for hydrogen, and power costs the market price of 2025 without fees. With 4 or 6 EUR/kg, the loss is {b4} or {b6} EUR. In Germany, reserve is sold in blocks of four hours. The model knows all prices in advance. The first numbers leave out the start and the lowest load. Wear and the energy that is really called are missing in all of them. This is the lowest price for the plant, not what the market pays.",
        ),
        "C38": (
            "Green by the month or by the hour",
            "bp is building an electrolyzer with 100 MW in Lingen for up to 11,000 t of hydrogen per year, at first with power from offshore wind. Until the end of 2029, EU rules compare wind power and use per month, from 2030 per hour. How much more wind power does that take?",
            "{hour} MW of offshore wind instead of {month} MW for 11,000 t per year. The wind gives enough energy, but not in every hour. A plant that keeps its contract for {month} MW could make only {same} t of green hydrogen under the rule for every hour. A battery with 400 MWh lowers the need to {w400} MW. An electrolyzer with 150 MW needs only {w150} MW of wind, because it can use strong wind better.",
            "MW of offshore wind in the contract. Grey: rule for every month",
            "The wind comes from one place in the North Sea in 2025, through a simple model of a turbine. In {calm} hours there is no output at all, because the wind is too weak or too strong. Solar power or wind farms in other places would lower the need. The cost of the battery and of the larger plant is not compared. The other EU rules, for example for new wind farms, are left out. The rule can still change. This is not the contract of the company.",
        ),
        "C39": (
            "Liquid or compressed hydrogen on the road",
            "The electrolyzer of Linde in Leuna can make about 10,000 kg of hydrogen per day. Linde also planned to bring liquid hydrogen to customers by truck. From which distance is liquid hydrogen cheaper than compressed hydrogen?",
            "From about {kmn} km, if it competes with new trailers for 1,000 kg. Against old trailers for 350 kg, it is {kmo} km. Making hydrogen liquid takes 11 kWh per kg, which is {share} % of its energy, and the plant is expensive. With a plant five times as large, {kmb} km are enough. The number is not sharp: if the assumptions vary, most results for new trailers lie between {near} and {far} km.",
            "km from which liquid hydrogen is cheaper. Grey: a plant five times as large",
            "Assumed: 3,500 kg per liquid truck and 2.50 EUR per km, paid there and back. For one day, that is {tl} liquid trucks, or {tn} with new and {to} with old trailers. Compression to 500 bar takes {gas} kWh/kg and costs 0.35 EUR/kg for the machine. The cost of the liquefier follows figures of the US Department of Energy, with 1 USD as 1 EUR. The time for filling is left out. Hydrogen that evaporates counts only in the range from {near} to {far} km, which holds 80 % of 20,000 random draws. Corrected on 2 January 2027: the first version used the cost of a whole site with hydrogen production and gave 849 km.",
        ),
        "C40": (
            "Sell the oxygen or build a larger plant",
            "Air Liquide runs an electrolyzer with 20 MW in Oberhausen for up to 2,900 t of hydrogen per year and has named 30 MW as a possible second step. What helps more: using the oxygen, or a larger plant that makes the same hydrogen in cheaper hours?",
            "The larger plant saves more, but it almost eats up its own gain: {cheap} EUR/kg less for power and {extra} EUR/kg more for the plant. The oxygen saves only {oxy} EUR/kg, because oxygen from air needs little power. It would have to bring {ten} EUR per t to lower the power cost by 10 %. If the customer needs the same amount in every hour, a larger plant helps only with a store: 25 MW cost {none25} EUR/kg without a store and {day25} EUR/kg with a store for 24 hours, against {none20} EUR/kg for 20 MW.",
            "EUR per kg of hydrogen. Grey: cost of 10 MW more",
            "The plant also makes {oxt} t of oxygen per year. Oxygen from air takes 0.25 kWh per kg, so the oxygen for each kg of hydrogen saves {okwh} kWh. The electrolyzer costs 2,000 EUR per kW. Below {fair} EUR per kW, the larger plant pays off with the prices of 2025. All prices are known in advance. In the first numbers, the customers can take the hydrogen and the oxygen at any time. Grid fees and the cost of the store are left out.",
        ),
        "b36": ["{} block", "{} blocks"],
        "b37": ["Free choice", "Always less", "Always more"],
        "b38": ["Every hour", "Every month"],
        "b39": ["New trailers", "Old trailers", "Large, new trailers", "Large, old trailers"],
        "b40": ["Oxygen", "Cheaper hours", "10 MW more"],
        "g": {"C38": ("Green hydrogen in t per year", ("Rule for every month", "Rule for every hour"), "MW of wind", "With more than 100 MW of wind, the two rules give different results."),
              "C39": ("Cost in EUR per kg", ("Liquid", "New trailers", "Old trailers"), "km", "Compressed hydrogen starts cheaper, but every km costs more.")},
        "gn": "Numbers of the graph",
        "open": "Open studies C36 to C40",
        "chkT": "{n} comparisons, {ok} passed, {bad} failed. The models were calculated a second time with GAMS, with two different solvers, and with GNU Octave. The power for compression was compared with CoolProp.",
        "licT": "My code and text: MIT licence. Power prices: Bundesnetzagentur, SMARD.de, CC BY 4.0. Weather: ERA5 from Copernicus through Open-Meteo.com, CC BY 4.0. Company names only show where a question comes from. No affiliation or endorsement, no logos and no company data beyond public facts.",
        "s": ["Power prices: Bundesnetzagentur, SMARD.de", "Weather data: ERA5, Open-Meteo.com", "320 MW in Emden: Siemens Energy", "100 MW in the Rheinland: European Commission, CORDIS", "Reserve for the grid: Amprion", "100 MW in Lingen: bp (German)", "Rules for green hydrogen: Regulation (EU) 2023/1184", "Electrolyzer in Leuna: Linde", "Cost and power of liquefaction: US Department of Energy", "20 MW in Oberhausen: Air Liquide", "Power for oxygen from air: OSTI"],
    },
    "de": {
        "h": "Fragen zu grünem Wasserstoff für die Industrie",
        "title": "C36 bis C40: Fragen zu grünem Wasserstoff für die Industrie",
        "intro": "Das ist die achte Reihe von Fragen. Sie kommen aus öffentlichen Plänen für Elektrolyseure an Raffinerien und Chemiestandorten in Deutschland. Ich habe sie mit eigenen kleinen Modellen beantwortet. Ich habe keine Verbindung zu den Unternehmen, und sie haben diese Arbeit weder geprüft noch empfohlen.",
        "desc": "Fünf unabhängige kleine Modelle: ein großer Elektrolyseur oder viele Blöcke, eine Reserve für das Stromnetz, grüner Wasserstoff pro Monat oder pro Stunde, flüssiger Wasserstoff auf der Straße und der Wert von Sauerstoff.",
        "C36": (
            "Ein großer Block oder viele kleine",
            "EWE baut in Emden eine Elektrolyseanlage, die etwa 320 MW aufnimmt. Was ändert sich, wenn eine Anlage dieser Größe dem Wind folgt und aus vielen kleinen Blöcken statt aus einem großen besteht?",
            "Sie steht seltener still. Acht Blöcke erzeugen {t8} t im Jahr, ein Block {t1} t. Ein großer Block muss in {s1} Stunden anhalten, weil der Wind weniger liefert als seine kleinste Last. Acht Blöcke stehen {s8} Stunden. Fällt einer der acht das ganze Jahr aus, gehen nur {r8} % des Wasserstoffs verloren, denn die Anlage ist selten voll ausgelastet. Ein Kaltstart macht den Unterschied größer: Dauert er 50 Minuten, verliert ein Block {l1} % seines Wasserstoffs, acht Blöcke verlieren nur {l8} %.",
            "Stunden im Jahr ohne Wasserstoff. Grau: ein großer Block",
            "Die Anlage bekommt nur Strom aus Windparks mit 500 MW nahe der Küste. Jeder Block braucht mindestens 25 % seiner vollen Last. Der Wind stammt von einem Ort bei Papenburg aus dem Jahr 2025 und schwankt deshalb stärker als viele Windparks zusammen. In den ersten Zahlen fehlt die Zeit zum Anfahren, in allen der Verschleiß durch Stopps. Wie viele Blöcke die echte Anlage hat und woher ihr Strom kommt, weiß ich nicht.",
        ),
        "C37": (
            "Was eine Reserve für das Netz kostet",
            "Shell baut an seinem Standort im Rheinland einen Elektrolyseur mit 100 MW. So eine Anlage kann dem Stromnetz helfen, indem sie auf Abruf weniger oder mehr Strom verbraucht. Was muss das Netz mindestens zahlen, damit die Anlage durch das Bereithalten kein Geld verliert?",
            "Sehr wenig, wenn die Anlage wählen darf. Dann verliert sie im Mittel {best} EUR pro MW und Stunde und in {free} % der Vier-Stunden-Blöcke gar nichts. Ist Strom billig, läuft sie und kann anbieten, weniger zu verbrauchen. Ist Strom teuer, steht sie und kann anbieten, mehr zu verbrauchen. Müsste sie immer dasselbe anbieten, würde sie {less} EUR für weniger oder {more} EUR für mehr Verbrauch verlieren. Eine kalte Anlage startet aber für jede Reserve zu langsam. Bleibt sie mit ihrer kleinsten Last warm, kostet die freie Wahl {pem} EUR bei PEM und {alk} EUR bei einer alkalischen Anlage.",
            "EUR pro MW und Stunde. Grau: immer dasselbe Angebot",
            "Die Raffinerie zahlt 5 EUR/kg für Wasserstoff, und Strom kostet den Marktpreis von 2025 ohne Entgelte. Bei 4 oder 6 EUR/kg beträgt der Verlust {b4} oder {b6} EUR. In Deutschland wird Reserve in Blöcken von vier Stunden verkauft. Das Modell kennt alle Preise im Voraus. In den ersten Zahlen fehlen der Start und die kleinste Last, in allen der Verschleiß und die wirklich abgerufene Energie. Das ist der niedrigste Preis für die Anlage, nicht der Preis am Markt.",
        ),
        "C38": (
            "Grün pro Monat oder pro Stunde",
            "bp baut in Lingen einen Elektrolyseur mit 100 MW für bis zu 11.000 t Wasserstoff im Jahr, zunächst mit Strom aus Offshore-Wind. Bis Ende 2029 vergleichen die EU-Regeln Windstrom und Verbrauch pro Monat, ab 2030 pro Stunde. Wie viel mehr Windstrom braucht man dafür?",
            "{hour} MW Offshore-Wind statt {month} MW für 11.000 t im Jahr. Der Wind liefert genug Energie, aber nicht in jeder Stunde. Bleibt es beim Vertrag über {month} MW, sind nach der Stundenregel nur noch {same} t grüner Wasserstoff möglich. Eine Batterie mit 400 MWh senkt den Bedarf auf {w400} MW. Ein Elektrolyseur mit 150 MW kommt mit {w150} MW Wind aus, weil er starken Wind besser nutzt.",
            "MW Offshore-Wind im Vertrag. Grau: Regel pro Monat",
            "Der Wind stammt von einem Ort in der Nordsee aus dem Jahr 2025, umgerechnet mit einem einfachen Modell einer Turbine. In {calm} Stunden gibt es gar keinen Strom, weil der Wind zu schwach oder zu stark ist. Solarstrom oder Windparks an anderen Orten würden den Bedarf senken. Die Kosten der Batterie und der größeren Anlage sind nicht verglichen. Die anderen EU-Regeln, zum Beispiel für neue Windparks, fehlen. Die Regel kann sich noch ändern. Das ist nicht der Vertrag des Unternehmens.",
        ),
        "C39": (
            "Flüssiger oder verdichteter Wasserstoff auf der Straße",
            "Der Elektrolyseur von Linde in Leuna kann etwa 10.000 kg Wasserstoff am Tag erzeugen. Linde wollte Kunden auch mit flüssigem Wasserstoff per Lkw beliefern. Ab welcher Entfernung ist flüssiger Wasserstoff günstiger als verdichteter?",
            "Ab etwa {kmn} km, verglichen mit neuen Trailern für 1.000 kg. Gegen alte Trailer für 350 kg sind es {kmo} km. Das Verflüssigen braucht 11 kWh pro kg, das sind {share} % der Energie im Wasserstoff, und die Anlage ist teuer. Mit einer fünfmal so großen Anlage reichen {kmb} km. Der Wert ist nicht scharf: Wenn die Annahmen schwanken, liegen die meisten Ergebnisse für neue Trailer zwischen {near} und {far} km.",
            "km, ab denen flüssiger Wasserstoff günstiger ist. Grau: fünfmal so große Anlage",
            "Angenommen: 3.500 kg pro Lkw mit flüssigem Wasserstoff und 2,50 EUR pro km für Hin- und Rückweg. Für einen Tag sind das {tl} Lkw mit flüssigem Wasserstoff oder {tn} mit neuen und {to} mit alten Trailern. Das Verdichten auf 500 bar braucht {gas} kWh/kg, und die Maschine kostet 0,35 EUR/kg. Die Kosten der Verflüssigung folgen Zahlen des US-Energieministeriums, 1 USD als 1 EUR gerechnet. Die Zeit zum Füllen fehlt. Verdampfender Wasserstoff zählt nur im Bereich von {near} bis {far} km, in dem 80 % von 20.000 zufälligen Rechnungen liegen. Korrigiert am 2. Januar 2027: Die erste Version nutzte die Kosten eines ganzen Standorts mit Wasserstofferzeugung und ergab 849 km.",
        ),
        "C40": (
            "Sauerstoff nutzen oder größer bauen",
            "Air Liquide betreibt in Oberhausen einen Elektrolyseur mit 20 MW für bis zu 2.900 t Wasserstoff im Jahr und hat 30 MW als möglichen zweiten Schritt genannt. Was hilft mehr: den Sauerstoff zu nutzen oder eine größere Anlage, die denselben Wasserstoff in günstigeren Stunden erzeugt?",
            "Die größere Anlage spart mehr, zehrt ihren Vorteil aber fast auf: {cheap} EUR/kg weniger für Strom und {extra} EUR/kg mehr für die Anlage. Der Sauerstoff spart nur {oxy} EUR/kg, denn Sauerstoff aus Luft braucht wenig Strom. Er müsste {ten} EUR pro t einbringen, um die Stromkosten um 10 % zu senken. Braucht der Kunde in jeder Stunde gleich viel, hilft eine größere Anlage nur mit Speicher: 25 MW kosten ohne Speicher {none25} EUR/kg und mit einem Speicher für 24 Stunden {day25} EUR/kg, 20 MW dagegen {none20} EUR/kg.",
            "EUR pro kg Wasserstoff. Grau: Kosten für 10 MW mehr",
            "Die Anlage erzeugt auch {oxt} t Sauerstoff im Jahr. Sauerstoff aus Luft braucht 0,25 kWh pro kg, der Sauerstoff zu jedem kg Wasserstoff spart also {okwh} kWh. Der Elektrolyseur kostet 2.000 EUR pro kW. Unter {fair} EUR pro kW lohnt sich die größere Anlage bei den Preisen von 2025. Alle Preise sind im Voraus bekannt. In den ersten Zahlen nehmen die Kunden Wasserstoff und Sauerstoff jederzeit ab. Netzentgelte und die Kosten des Speichers fehlen.",
        ),
        "b36": ["{} Block", "{} Blöcke"],
        "b37": ["Freie Wahl", "Immer weniger", "Immer mehr"],
        "b38": ["Jede Stunde", "Jeder Monat"],
        "b39": ["Neue Trailer", "Alte Trailer", "Groß, neue Trailer", "Groß, alte Trailer"],
        "b40": ["Sauerstoff", "Günstigere Stunden", "10 MW mehr"],
        "g": {"C38": ("Grüner Wasserstoff in t pro Jahr", ("Regel pro Monat", "Regel pro Stunde"), "MW Wind", "Ab mehr als 100 MW Wind führen die beiden Regeln zu verschiedenen Ergebnissen."),
              "C39": ("Kosten in EUR pro kg", ("Flüssig", "Neue Trailer", "Alte Trailer"), "km", "Verdichteter Wasserstoff startet günstiger, aber jeder km kostet mehr.")},
        "gn": "Zahlen der Grafik",
        "open": "Studien C36 bis C40 öffnen",
        "chkT": "{n} Vergleiche, {ok} bestanden, {bad} nicht bestanden. Die Modelle wurden mit GAMS, mit zwei verschiedenen Lösern, und mit GNU Octave ein zweites Mal gerechnet. Der Strom zum Verdichten wurde mit CoolProp verglichen.",
        "licT": "Mein Code und Text: MIT-Lizenz. Strompreise: Bundesnetzagentur, SMARD.de, CC BY 4.0. Wetter: ERA5 von Copernicus über Open-Meteo.com, CC BY 4.0. Die Namen der Unternehmen zeigen nur, woher eine Frage kommt. Keine Verbindung, keine Empfehlung, keine Logos und keine Unternehmensdaten außer öffentlichen Fakten.",
        "s": ["Strompreise: Bundesnetzagentur, SMARD.de", "Wetterdaten: ERA5, Open-Meteo.com", "320 MW in Emden: Siemens Energy (Englisch)", "100 MW im Rheinland: Europäische Kommission, CORDIS (Englisch)", "Reserve für das Netz: Amprion (Englisch)", "100 MW in Lingen: bp", "Regeln für grünen Wasserstoff: Verordnung (EU) 2023/1184 (Englisch)", "Elektrolyseur in Leuna: Linde (Englisch)", "Kosten und Strom der Verflüssigung: US-Energieministerium (Englisch)", "20 MW in Oberhausen: Air Liquide (Englisch)", "Strom für Sauerstoff aus Luft: OSTI (Englisch)"],
    },
    "it": {
        "h": "Domande sull’idrogeno verde per l’industria",
        "title": "C36–C40: domande sull’idrogeno verde per l’industria",
        "intro": "È l’ottava serie di domande. Vengono da piani pubblici per elettrolizzatori presso raffinerie e siti chimici in Germania. Ho risposto con miei piccoli modelli. Non ho legami con le aziende, che non hanno né approvato né verificato questo lavoro.",
        "desc": "Cinque piccoli modelli indipendenti: un grande elettrolizzatore o molti blocchi, una riserva per la rete elettrica, idrogeno verde al mese o all’ora, idrogeno liquido su strada e il valore dell’ossigeno.",
        "C36": (
            "Un blocco grande o molti piccoli",
            "EWE costruisce a Emden un impianto di elettrolisi che assorbe circa 320 MW. Se un impianto di questa taglia segue il vento, che cosa cambia con molti blocchi piccoli invece di uno grande?",
            "Resta fermo meno spesso. Otto blocchi producono {t8} t all’anno, un blocco {t1} t. Un blocco grande deve fermarsi per {s1} ore, perché il vento dà meno del suo carico minimo. Otto blocchi restano fermi {s8} ore. Se uno degli otto è guasto per tutto l’anno, si perde solo il {r8} % dell’idrogeno, perché l’impianto è di rado a pieno carico. Un avviamento a freddo aumenta la differenza: se dura 50 minuti, un blocco perde il {l1} % del suo idrogeno e otto blocchi solo il {l8} %.",
            "Ore all’anno senza idrogeno. In grigio: un blocco grande",
            "L’impianto riceve elettricità solo da parchi eolici per 500 MW vicino alla costa. Ogni blocco ha bisogno di almeno il 25 % del suo pieno carico. Il vento è quello di un solo luogo vicino a Papenburg nel 2025, quindi è meno regolare di molti parchi insieme. Nei primi numeri manca il tempo di avviamento, in tutti l’usura dovuta agli arresti. Non so quanti blocchi abbia l’impianto reale né da dove venga la sua elettricità.",
        ),
        "C37": (
            "Quanto costa una riserva per la rete",
            "Shell costruisce nel suo sito della Renania un elettrolizzatore da 100 MW. Un impianto così può aiutare la rete elettrica consumando meno o più elettricità su richiesta. Quanto deve pagare almeno la rete, perché l’impianto non perda denaro restando a disposizione?",
            "Molto poco, se l’impianto può scegliere. In quel caso perde in media {best} EUR per MW e ora, e nulla nel {free} % dei blocchi di quattro ore. Quando l’elettricità costa poco, funziona e può offrire di consumare meno. Quando costa molto, è fermo e può offrire di consumare di più. Se dovesse offrire sempre la stessa cosa, perderebbe {less} EUR per consumare meno o {more} EUR per consumare di più. Ma un impianto freddo si avvia troppo lentamente per qualsiasi riserva. Se resta caldo al suo carico minimo, la libera scelta costa {pem} EUR per un impianto PEM e {alk} EUR per uno alcalino.",
            "EUR per MW e ora. In grigio: sempre la stessa offerta",
            "La raffineria paga l’idrogeno 5 EUR/kg e l’elettricità costa il prezzo di mercato del 2025, senza tariffe. Con 4 o 6 EUR/kg la perdita è di {b4} o {b6} EUR. In Germania la riserva si vende in blocchi di quattro ore. Il modello conosce tutti i prezzi in anticipo. Nei primi numeri mancano l’avviamento e il carico minimo, in tutti l’usura e l’energia davvero richiesta. È il prezzo minimo per l’impianto, non quello di mercato.",
        ),
        "C38": (
            "Verde al mese o all’ora",
            "bp costruisce a Lingen un elettrolizzatore da 100 MW per un massimo di 11.000 t di idrogeno all’anno, all’inizio con elettricità da eolico in mare. Fino alla fine del 2029 le regole europee confrontano eolico e consumo per mese, dal 2030 per ora. Quanta energia eolica serve in più?",
            "{hour} MW di eolico in mare invece di {month} MW per 11.000 t all’anno. Il vento dà abbastanza energia, ma non in ogni ora. Mantenendo il contratto da {month} MW, con la regola oraria si otterrebbero solo {same} t di idrogeno verde. Una batteria da 400 MWh riduce il fabbisogno a {w400} MW. A un elettrolizzatore da 150 MW bastano {w150} MW di eolico, perché sfrutta meglio il vento forte.",
            "MW di eolico in mare nel contratto. In grigio: regola mensile",
            "Il vento è quello di un solo luogo nel Mare del Nord nel 2025, convertito con un modello semplice di turbina. In {calm} ore la produzione è nulla, perché il vento è troppo debole o troppo forte. Il solare o parchi eolici in altri luoghi ridurrebbero il fabbisogno. I costi della batteria e dell’impianto più grande non sono confrontati. Mancano le altre regole europee, per esempio quelle sui parchi nuovi. La regola può ancora cambiare. Non è il contratto dell’azienda.",
        ),
        "C39": (
            "Idrogeno liquido o compresso su strada",
            "L’elettrolizzatore di Linde a Leuna può produrre circa 10.000 kg di idrogeno al giorno. Linde prevedeva di portare ai clienti anche idrogeno liquido con i camion. Da quale distanza l’idrogeno liquido costa meno di quello compresso?",
            "Da circa {kmn} km, se il confronto è con rimorchi nuovi da 1.000 kg. Con rimorchi vecchi da 350 kg bastano {kmo} km. Liquefare richiede 11 kWh per kg, cioè il {share} % dell’energia contenuta nell’idrogeno, e l’impianto è costoso. Con un impianto cinque volte più grande bastano {kmb} km. Il valore non è preciso: se le ipotesi variano, la maggior parte dei risultati per i rimorchi nuovi sta tra {near} e {far} km.",
            "km oltre i quali l’idrogeno liquido costa meno. In grigio: impianto cinque volte più grande",
            "Ipotesi: 3.500 kg per camion di idrogeno liquido e 2,50 EUR per km, andata e ritorno. Per un giorno servono {tl} camion di idrogeno liquido, oppure {tn} con rimorchi nuovi e {to} con quelli vecchi. Comprimere a 500 bar richiede {gas} kWh/kg e la macchina costa 0,35 EUR/kg. Il costo del liquefattore segue i dati del Dipartimento dell’Energia degli Stati Uniti, con 1 USD pari a 1 EUR. Manca il tempo di riempimento. L’idrogeno che evapora conta solo nell’intervallo da {near} a {far} km, che contiene l’80 % di 20.000 calcoli casuali. Corretto il 2 gennaio 2027: la prima versione usava il costo di un intero sito con produzione di idrogeno e dava 849 km.",
        ),
        "C40": (
            "Usare l’ossigeno o costruire più in grande",
            "Air Liquide gestisce a Oberhausen un elettrolizzatore da 20 MW per un massimo di 2.900 t di idrogeno all’anno e ha indicato 30 MW come possibile secondo passo. Che cosa aiuta di più: usare l’ossigeno, o un impianto più grande che produce lo stesso idrogeno nelle ore più economiche?",
            "L’impianto più grande fa risparmiare di più, ma si mangia quasi tutto il vantaggio: {cheap} EUR/kg in meno per l’elettricità e {extra} EUR/kg in più per l’impianto. L’ossigeno fa risparmiare solo {oxy} EUR/kg, perché ricavarlo dall’aria richiede poca elettricità. Dovrebbe rendere {ten} EUR per t per abbassare del 10 % il costo dell’elettricità. Se il cliente ha bisogno della stessa quantità ogni ora, un impianto più grande aiuta solo con un serbatoio: 25 MW costano {none25} EUR/kg senza serbatoio e {day25} EUR/kg con un serbatoio da 24 ore, contro {none20} EUR/kg per 20 MW.",
            "EUR per kg di idrogeno. In grigio: costo di 10 MW in più",
            "L’impianto produce anche {oxt} t di ossigeno all’anno. L’ossigeno dall’aria richiede 0,25 kWh per kg, quindi quello prodotto con ogni kg di idrogeno fa risparmiare {okwh} kWh. L’elettrolizzatore costa 2.000 EUR per kW. Sotto i {fair} EUR per kW l’impianto più grande conviene, con i prezzi del 2025. Tutti i prezzi sono noti in anticipo. Nei primi numeri i clienti ritirano idrogeno e ossigeno in ogni momento. Mancano le tariffe di rete e il costo del serbatoio.",
        ),
        "b36": ["{} blocco", "{} blocchi"],
        "b37": ["Scelta libera", "Sempre meno", "Sempre di più"],
        "b38": ["Ogni ora", "Ogni mese"],
        "b39": ["Rimorchi nuovi", "Rimorchi vecchi", "Grande, nuovi", "Grande, vecchi"],
        "b40": ["Ossigeno", "Ore economiche", "10 MW in più"],
        "g": {"C38": ("Idrogeno verde in t all’anno", ("Regola mensile", "Regola oraria"), "MW di eolico", "Oltre i 100 MW di eolico le due regole danno risultati diversi."),
              "C39": ("Costo in EUR per kg", ("Liquido", "Rimorchi nuovi", "Rimorchi vecchi"), "km", "L’idrogeno compresso parte da un costo più basso, ma ogni km costa di più.")},
        "gn": "Numeri del grafico",
        "open": "Apri gli studi C36–C40",
        "chkT": "{n} confronti, {ok} superati, {bad} non superati. I modelli sono stati calcolati una seconda volta con GAMS, con due solutori diversi, e con GNU Octave. L’elettricità per la compressione è stata confrontata con CoolProp.",
        "licT": "Il mio codice e il mio testo: licenza MIT. Prezzi dell’elettricità: Bundesnetzagentur, SMARD.de, CC BY 4.0. Meteo: ERA5 di Copernicus tramite Open-Meteo.com, CC BY 4.0. I nomi delle aziende indicano solo da dove viene la domanda. Nessun legame né approvazione, nessun logo e nessun dato aziendale oltre ai fatti pubblici.",
        "s": ["Prezzi dell’elettricità: Bundesnetzagentur, SMARD.de (inglese)", "Dati meteo: ERA5, Open-Meteo.com (inglese)", "320 MW a Emden: Siemens Energy (inglese)", "100 MW in Renania: Commissione europea, CORDIS (inglese)", "Riserva per la rete: Amprion (inglese)", "100 MW a Lingen: bp (tedesco)", "Regole per l’idrogeno verde: regolamento (UE) 2023/1184 (inglese)", "Elettrolizzatore a Leuna: Linde (inglese)", "Costo ed elettricità della liquefazione: Dipartimento dell’Energia USA (inglese)", "20 MW a Oberhausen: Air Liquide (inglese)", "Elettricità per l’ossigeno dall’aria: OSTI (inglese)"],
    },
    "pa": {
        "h": "ਕਾਰਖ਼ਾਨਿਆਂ ਲਈ ਹਰੀ ਹਾਈਡ੍ਰੋਜਨ ਬਾਰੇ ਪੰਜ ਸਵਾਲ",
        "title": "C36 ਤੋਂ C40: ਕਾਰਖ਼ਾਨਿਆਂ ਲਈ ਹਰੀ ਹਾਈਡ੍ਰੋਜਨ ਬਾਰੇ ਪੰਜ ਸਵਾਲ",
        "intro": "ਇਹ ਸਵਾਲਾਂ ਦਾ ਅੱਠਵਾਂ ਹਿੱਸਾ ਆ। ਇਹ ਜਰਮਨੀ ਦੇ ਤੇਲ ਤੇ ਰਸਾਇਣ ਦੇ ਕਾਰਖ਼ਾਨਿਆਂ ਦੀਆਂ ਛਪੀਆਂ ਯੋਜਨਾਵਾਂ ’ਚੋਂ ਨਿਕਲੇ ਨੇ, ਜਿੱਥੇ ਬਿਜਲੀ ਨਾਲ ਹਾਈਡ੍ਰੋਜਨ ਬਣਨੀ ਆ। ਜਵਾਬ ਮੈਂ ਆਪਣੇ ਛੋਟੇ ਮਾਡਲਾਂ ਨਾਲ ਕੱਢੇ। ਮੇਰਾ ਇਨ੍ਹਾਂ ਕੰਪਨੀਆਂ ਨਾਲ ਕੋਈ ਸੰਬੰਧ ਨਹੀਂ, ਤੇ ਉਨ੍ਹਾਂ ਨੇ ਇਹ ਕੰਮ ਪਰਖਿਆ ਵੀ ਨਹੀਂ।",
        "desc": "ਪੰਜ ਛੋਟੇ ਮਾਡਲ: ਇੱਕ ਵੱਡੀ ਮਸ਼ੀਨ ਜਾਂ ਕਈ ਛੋਟੀਆਂ, ਬਿਜਲੀ ਦੀਆਂ ਤਾਰਾਂ ਲਈ ਮਦਦ, ਮਹੀਨੇ ਜਾਂ ਘੰਟੇ ਦੇ ਹਿਸਾਬ ਨਾਲ ਹਰੀ ਹਾਈਡ੍ਰੋਜਨ, ਸੜਕ ’ਤੇ ਤਰਲ ਹਾਈਡ੍ਰੋਜਨ ਤੇ ਆਕਸੀਜਨ ਦਾ ਮੁੱਲ।",
        "C36": (
            "ਇੱਕ ਵੱਡੀ ਮਸ਼ੀਨ ਜਾਂ ਕਈ ਛੋਟੀਆਂ",
            "EWE ਕੰਪਨੀ ਐਮਡਨ ਸ਼ਹਿਰ ’ਚ ਕਰੀਬ 320 ਮੈਗਾਵਾਟ ਦਾ ਹਾਈਡ੍ਰੋਜਨ ਕਾਰਖ਼ਾਨਾ ਲਾ ਰਹੀ ਆ। ਜੇ ਏਡਾ ਕਾਰਖ਼ਾਨਾ ਹਵਾ ਦੇ ਨਾਲ-ਨਾਲ ਚੱਲੇ, ਤਾਂ ਇੱਕ ਵੱਡੀ ਮਸ਼ੀਨ ਦੀ ਥਾਂ ਕਈ ਛੋਟੀਆਂ ਲਾਉਣ ਨਾਲ ਕੀ ਫ਼ਰਕ ਪੈਂਦਾ?",
            "ਕਾਰਖ਼ਾਨਾ ਘੱਟ ਰੁਕਦਾ। ਅੱਠ ਮਸ਼ੀਨਾਂ ਸਾਲ ਦੀ {t8} ਟਨ ਹਾਈਡ੍ਰੋਜਨ ਬਣਾਉਂਦੀਆਂ, ਇੱਕ ਵੱਡੀ {t1} ਟਨ। ਇੱਕ ਵੱਡੀ ਮਸ਼ੀਨ ਨੂੰ {s1} ਘੰਟੇ ਰੁਕਣਾ ਪੈਂਦਾ, ਕਿਉਂਕਿ ਹਵਾ ਏਨੀ ਘੱਟ ਹੁੰਦੀ ਕਿ ਮਸ਼ੀਨ ਚੱਲ ਹੀ ਨਹੀਂ ਸਕਦੀ। ਅੱਠ ਮਸ਼ੀਨਾਂ {s8} ਘੰਟੇ ਰੁਕਦੀਆਂ। ਅੱਠਾਂ ’ਚੋਂ ਇੱਕ ਸਾਰਾ ਸਾਲ ਖ਼ਰਾਬ ਰਹੇ, ਤਾਂ ਵੀ ਸਿਰਫ਼ {r8} % ਹਾਈਡ੍ਰੋਜਨ ਘਟਦੀ ਆ, ਕਿਉਂਕਿ ਕਾਰਖ਼ਾਨਾ ਪੂਰਾ ਘੱਟ ਹੀ ਚੱਲਦਾ।",
            "ਸਾਲ ’ਚ ਕਿੰਨੇ ਘੰਟੇ ਹਾਈਡ੍ਰੋਜਨ ਨਹੀਂ ਬਣਦੀ। ਸਲੇਟੀ: ਇੱਕ ਵੱਡੀ ਮਸ਼ੀਨ",
            "ਕਾਰਖ਼ਾਨੇ ਨੂੰ ਸਿਰਫ਼ ਸਮੁੰਦਰ ਨੇੜੇ ਦੀਆਂ 500 ਮੈਗਾਵਾਟ ਪੌਣ-ਚੱਕੀਆਂ ਦੀ ਬਿਜਲੀ ਮਿਲਦੀ ਆ। ਹਰ ਮਸ਼ੀਨ ਨੂੰ ਘੱਟੋ-ਘੱਟ ਚੌਥਾ ਹਿੱਸਾ ਬਿਜਲੀ ਚਾਹੀਦੀ ਆ। ਹਵਾ ਇੱਕੋ ਥਾਂ ਦੀ ਆ, ਪਾਪਨਬੁਰਗ ਨੇੜੇ, 2025 ਦੀ। ਅਸਲ ’ਚ ਕਈ ਥਾਵਾਂ ਦੀ ਹਵਾ ਰਲ ਕੇ ਵੱਧ ਇਕਸਾਰ ਹੁੰਦੀ। ਮਸ਼ੀਨ ਚਾਲੂ ਕਰਨ ਦਾ ਵੇਲਾ ਤੇ ਰੁਕਣ ਨਾਲ ਹੋਈ ਘਸਾਈ ਨਹੀਂ ਗਿਣੀ। ਅਸਲੀ ਕਾਰਖ਼ਾਨੇ ’ਚ ਕਿੰਨੀਆਂ ਮਸ਼ੀਨਾਂ ਨੇ ਤੇ ਬਿਜਲੀ ਕਿੱਥੋਂ ਆਊ, ਮੈਨੂੰ ਨਹੀਂ ਪਤਾ।",
        ),
        "C37": (
            "ਬਿਜਲੀ ਦੀਆਂ ਤਾਰਾਂ ਦੀ ਮਦਦ ਕਿੰਨੇ ਦੀ ਪੈਂਦੀ ਆ",
            "Shell ਕੰਪਨੀ ਜਰਮਨੀ ਦੇ ਰਾਈਨਲੈਂਡ ’ਚ 100 ਮੈਗਾਵਾਟ ਦੀ ਹਾਈਡ੍ਰੋਜਨ ਮਸ਼ੀਨ ਲਾ ਰਹੀ ਆ। ਲੋੜ ਪੈਣ ’ਤੇ ਇਹੋ ਜਿਹੀ ਮਸ਼ੀਨ ਬਿਜਲੀ ਘੱਟ ਜਾਂ ਵੱਧ ਵਰਤ ਕੇ ਤਾਰਾਂ ਦੀ ਮਦਦ ਕਰ ਸਕਦੀ ਆ। ਇਹਦੇ ਘੱਟੋ-ਘੱਟ ਕਿੰਨੇ ਪੈਸੇ ਮਿਲਣ, ਤਾਂ ਕਿ ਮਸ਼ੀਨ ਨੂੰ ਘਾਟਾ ਨਾ ਪਵੇ?",
            "ਬਹੁਤ ਥੋੜ੍ਹੇ, ਜੇ ਮਸ਼ੀਨ ਆਪ ਚੁਣ ਸਕੇ। ਫਿਰ ਇੱਕ ਮੈਗਾਵਾਟ ਪਿੱਛੇ ਘੰਟੇ ਦਾ ਔਸਤ {best} ਯੂਰੋ ਘਾਟਾ ਆ, ਤੇ ਚਾਰ-ਚਾਰ ਘੰਟਿਆਂ ਦੇ {free} % ਹਿੱਸਿਆਂ ’ਚ ਕੋਈ ਘਾਟਾ ਨਹੀਂ। ਬਿਜਲੀ ਸਸਤੀ ਹੋਵੇ ਤਾਂ ਮਸ਼ੀਨ ਚੱਲਦੀ ਆ, ਤੇ ਕਹਿ ਸਕਦੀ ਕਿ ਮੈਂ ਘੱਟ ਵਰਤ ਲਊਂ। ਬਿਜਲੀ ਮਹਿੰਗੀ ਹੋਵੇ ਤਾਂ ਖੜ੍ਹੀ ਆ, ਤੇ ਕਹਿ ਸਕਦੀ ਕਿ ਮੈਂ ਵੱਧ ਵਰਤ ਲਊਂ। ਜੇ ਹਮੇਸ਼ਾ ਇੱਕੋ ਵਾਅਦਾ ਕਰਨਾ ਪਵੇ, ਤਾਂ ਘੱਟ ਲਈ {less} ਯੂਰੋ ਤੇ ਵੱਧ ਲਈ {more} ਯੂਰੋ ਘਾਟਾ ਪੈਂਦਾ।",
            "ਮੈਗਾਵਾਟ ਪਿੱਛੇ ਘੰਟੇ ਦੇ ਯੂਰੋ। ਸਲੇਟੀ: ਹਮੇਸ਼ਾ ਇੱਕੋ ਵਾਅਦਾ",
            "ਮੇਰੇ ਅੰਦਾਜ਼ੇ: ਤੇਲ ਦਾ ਕਾਰਖ਼ਾਨਾ ਹਾਈਡ੍ਰੋਜਨ ਦੇ ਕਿਲੋ ਦੇ 5 ਯੂਰੋ ਦਿੰਦਾ, ਤੇ ਬਿਜਲੀ 2025 ਦੇ ਮੰਡੀ ਦੇ ਭਾਅ ’ਤੇ ਆ, ਕਿਰਾਏ ਤੋਂ ਬਿਨਾਂ। 4 ਜਾਂ 6 ਯੂਰੋ ਹੋਣ ਤਾਂ ਘਾਟਾ {b4} ਜਾਂ {b6} ਯੂਰੋ ਆ। ਜਰਮਨੀ ’ਚ ਇਹ ਮਦਦ ਚਾਰ-ਚਾਰ ਘੰਟਿਆਂ ਲਈ ਵਿਕਦੀ ਆ। ਮਾਡਲ ਨੂੰ ਸਾਰੇ ਭਾਅ ਪਹਿਲਾਂ ਪਤਾ ਹੁੰਦੇ। ਮਸ਼ੀਨ ਚਾਲੂ ਕਰਨ ਦਾ ਖ਼ਰਚਾ ਤੇ ਘਸਾਈ ਨਹੀਂ ਗਿਣੀ। ਇਹ ਮਸ਼ੀਨ ਲਈ ਸਭ ਤੋਂ ਘੱਟ ਮੁੱਲ ਆ, ਮੰਡੀ ਦਾ ਭਾਅ ਨਹੀਂ।",
        ),
        "C38": (
            "ਹਰੀ ਹਾਈਡ੍ਰੋਜਨ: ਹਿਸਾਬ ਮਹੀਨੇ ਦਾ ਜਾਂ ਘੰਟੇ ਦਾ",
            "bp ਕੰਪਨੀ ਲਿੰਗਨ ਸ਼ਹਿਰ ’ਚ 100 ਮੈਗਾਵਾਟ ਦੀ ਮਸ਼ੀਨ ਲਾ ਰਹੀ ਆ, ਸਾਲ ਦੀ 11,000 ਟਨ ਤੱਕ ਹਾਈਡ੍ਰੋਜਨ ਲਈ। ਬਿਜਲੀ ਪਹਿਲਾਂ ਸਮੁੰਦਰ ਦੀਆਂ ਪੌਣ-ਚੱਕੀਆਂ ਤੋਂ ਆਊ। 2029 ਤੱਕ ਯੂਰਪ ਦਾ ਕਾਨੂੰਨ ਹਵਾ ਦੀ ਬਿਜਲੀ ਤੇ ਵਰਤੋਂ ਦਾ ਹਿਸਾਬ ਮਹੀਨੇ ਨਾਲ ਕਰਦਾ, 2030 ਤੋਂ ਹਰ ਘੰਟੇ ਨਾਲ। ਇਹਦੇ ਲਈ ਕਿੰਨੀ ਵੱਧ ਹਵਾ ਚਾਹੀਦੀ ਆ?",
            "ਸਾਲ ਦੀ 11,000 ਟਨ ਲਈ {month} ਦੀ ਥਾਂ {hour} ਮੈਗਾਵਾਟ ਪੌਣ-ਚੱਕੀਆਂ। ਹਵਾ ਕੁੱਲ ਮਿਲਾ ਕੇ ਤਾਂ ਪੂਰੀ ਆ, ਪਰ ਹਰ ਘੰਟੇ ਨਹੀਂ। ਜੇ ਸੌਦਾ {month} ਮੈਗਾਵਾਟ ਦਾ ਹੀ ਰਹੇ, ਤਾਂ ਘੰਟੇ ਦੇ ਹਿਸਾਬ ਨਾਲ ਸਿਰਫ਼ {same} ਟਨ ਹਰੀ ਹਾਈਡ੍ਰੋਜਨ ਬਣਦੀ ਆ।",
            "ਕਿੰਨੇ ਮੈਗਾਵਾਟ ਪੌਣ-ਚੱਕੀਆਂ ਚਾਹੀਦੀਆਂ। ਸਲੇਟੀ: ਮਹੀਨੇ ਦਾ ਹਿਸਾਬ",
            "ਹਵਾ ਉੱਤਰੀ ਸਮੁੰਦਰ ਦੀ ਇੱਕੋ ਥਾਂ ਦੀ ਆ, 2025 ਦੀ, ਤੇ ਚੱਕੀ ਦਾ ਮਾਡਲ ਸੌਖਾ ਜਿਹਾ ਆ। ਸਾਲ ਦੇ {calm} ਘੰਟੇ ਬਿਜਲੀ ਬਣਦੀ ਹੀ ਨਹੀਂ, ਕਿਉਂਕਿ ਹਵਾ ਬਹੁਤ ਘੱਟ ਜਾਂ ਬਹੁਤ ਤੇਜ਼ ਹੁੰਦੀ। ਧੁੱਪ ਦੀ ਬਿਜਲੀ, ਬੈਟਰੀ ਜਾਂ ਹੋਰ ਥਾਵਾਂ ਦੀ ਹਵਾ ਨਾਲ ਲੋੜ ਘਟ ਜਾਂਦੀ। ਕਾਨੂੰਨ ਦੀਆਂ ਬਾਕੀ ਸ਼ਰਤਾਂ ਨਹੀਂ ਗਿਣੀਆਂ। ਇਹ ਕਾਨੂੰਨ ਅਜੇ ਬਦਲ ਵੀ ਸਕਦਾ। ਇਹ ਕੰਪਨੀ ਦਾ ਅਸਲੀ ਸੌਦਾ ਨਹੀਂ।",
        ),
        "C39": (
            "ਸੜਕ ’ਤੇ ਹਾਈਡ੍ਰੋਜਨ: ਤਰਲ ਜਾਂ ਦਬਾ ਕੇ",
            "ਲੋਇਨਾ ਸ਼ਹਿਰ ’ਚ Linde ਕੰਪਨੀ ਦੀ ਮਸ਼ੀਨ ਦਿਨ ਦੀ ਕਰੀਬ 10,000 ਕਿਲੋ ਹਾਈਡ੍ਰੋਜਨ ਬਣਾ ਸਕਦੀ ਆ। ਕੰਪਨੀ ਨੇ ਟਰੱਕਾਂ ’ਤੇ ਤਰਲ ਹਾਈਡ੍ਰੋਜਨ ਭੇਜਣ ਦੀ ਵੀ ਸੋਚੀ ਸੀ। ਕਿੰਨੀ ਦੂਰ ਜਾਣਾ ਹੋਵੇ ਤਾਂ ਤਰਲ ਹਾਈਡ੍ਰੋਜਨ ਸਸਤੀ ਪੈਂਦੀ ਆ?",
            "ਕਰੀਬ {kmn} ਕਿਲੋਮੀਟਰ ਤੋਂ, ਜੇ ਦੂਜੇ ਪਾਸੇ 1,000 ਕਿਲੋ ਵਾਲੇ ਨਵੇਂ ਟਰਾਲੇ ਹੋਣ। 350 ਕਿਲੋ ਵਾਲੇ ਪੁਰਾਣੇ ਟਰਾਲੇ ਹੋਣ ਤਾਂ {kmo} ਕਿਲੋਮੀਟਰ ਤੋਂ। ਹਾਈਡ੍ਰੋਜਨ ਨੂੰ ਤਰਲ ਬਣਾਉਣ ’ਤੇ ਕਿਲੋ ਪਿੱਛੇ 11 ਯੂਨਿਟ ਬਿਜਲੀ ਲੱਗਦੀ, ਯਾਨੀ ਉਹਦੀ ਆਪਣੀ ਊਰਜਾ ਦਾ {share} %, ਤੇ ਕਾਰਖ਼ਾਨਾ ਵੀ ਮਹਿੰਗਾ। ਪੰਜ ਗੁਣਾ ਵੱਡਾ ਕਾਰਖ਼ਾਨਾ ਹੋਵੇ ਤਾਂ {kmb} ਕਿਲੋਮੀਟਰ ਕਾਫ਼ੀ।",
            "ਕਿੰਨੇ ਕਿਲੋਮੀਟਰ ਤੋਂ ਤਰਲ ਸਸਤੀ। ਸਲੇਟੀ: ਪੰਜ ਗੁਣਾ ਵੱਡਾ ਕਾਰਖ਼ਾਨਾ",
            "ਮੇਰੇ ਅੰਦਾਜ਼ੇ: ਤਰਲ ਵਾਲੇ ਟਰੱਕ ’ਚ 3,500 ਕਿਲੋ, ਤੇ ਹਰ ਕਿਲੋਮੀਟਰ ਦੇ 2.50 ਯੂਰੋ, ਜਾਣ ਤੇ ਆਉਣ ਦੋਵਾਂ ਦੇ। ਇੱਕ ਦਿਨ ਦੇ ਮਾਲ ਲਈ ਤਰਲ ਦੇ {tl} ਟਰੱਕ, ਨਵੇਂ {tn} ਟਰਾਲੇ ਜਾਂ ਪੁਰਾਣੇ {to} ਟਰਾਲੇ ਲੱਗਦੇ। ਦਬਾਉਣ ’ਤੇ ਕਿਲੋ ਪਿੱਛੇ {gas} ਯੂਨਿਟ ਬਿਜਲੀ ਤੇ ਮਸ਼ੀਨ ਦੇ 0.35 ਯੂਰੋ ਲੱਗਦੇ। ਤਰਲ ਬਣਾਉਣ ਵਾਲੇ ਕਾਰਖ਼ਾਨੇ ਦਾ ਖ਼ਰਚਾ ਅਮਰੀਕਾ ਦੇ ਊਰਜਾ ਮਹਿਕਮੇ ਦੇ ਅੰਕੜਿਆਂ ਤੋਂ ਆ, ਇੱਕ ਡਾਲਰ ਨੂੰ ਇੱਕ ਯੂਰੋ ਮੰਨ ਕੇ। ਰਾਹ ’ਚ ਉੱਡ ਜਾਂਦੀ ਹਾਈਡ੍ਰੋਜਨ ਤੇ ਭਰਨ ਦਾ ਵੇਲਾ ਨਹੀਂ ਗਿਣਿਆ। 2 ਜਨਵਰੀ 2027 ਨੂੰ ਠੀਕ ਕੀਤਾ: ਪਹਿਲਾਂ ਕਾਰਖ਼ਾਨੇ ਦਾ ਖ਼ਰਚਾ ਵੱਧ ਗਿਣਿਆ ਸੀ ਤੇ ਜਵਾਬ 849 ਕਿਲੋਮੀਟਰ ਸੀ।",
        ),
        "C40": (
            "ਆਕਸੀਜਨ ਵਰਤੀਏ ਜਾਂ ਮਸ਼ੀਨ ਵੱਡੀ ਲਾਈਏ",
            "Air Liquide ਕੰਪਨੀ ਓਬਰਹਾਊਜ਼ਨ ਸ਼ਹਿਰ ’ਚ 20 ਮੈਗਾਵਾਟ ਦੀ ਮਸ਼ੀਨ ਚਲਾਉਂਦੀ ਆ, ਸਾਲ ਦੀ 2,900 ਟਨ ਤੱਕ ਹਾਈਡ੍ਰੋਜਨ ਲਈ, ਤੇ ਅੱਗੇ 30 ਮੈਗਾਵਾਟ ਦੀ ਗੱਲ ਵੀ ਕੀਤੀ ਆ। ਕਿਹੜੀ ਚੀਜ਼ ਵੱਧ ਫ਼ਾਇਦੇ ਦੀ: ਨਾਲ ਬਣਦੀ ਆਕਸੀਜਨ ਵਰਤਣੀ, ਜਾਂ ਵੱਡੀ ਮਸ਼ੀਨ ਜਿਹੜੀ ਓਨੀ ਹੀ ਹਾਈਡ੍ਰੋਜਨ ਸਸਤੇ ਘੰਟਿਆਂ ’ਚ ਬਣਾ ਲਵੇ?",
            "ਵੱਡੀ ਮਸ਼ੀਨ ਵੱਧ ਬਚਾਉਂਦੀ ਆ, ਪਰ ਬੱਚਤ ਕਰੀਬ-ਕਰੀਬ ਆਪ ਹੀ ਖਾ ਜਾਂਦੀ: ਬਿਜਲੀ ’ਤੇ ਕਿਲੋ ਪਿੱਛੇ {cheap} ਯੂਰੋ ਘੱਟ, ਤੇ ਮਸ਼ੀਨ ’ਤੇ {extra} ਯੂਰੋ ਵੱਧ। ਆਕਸੀਜਨ ਨਾਲ ਸਿਰਫ਼ {oxy} ਯੂਰੋ ਬਚਦੇ, ਕਿਉਂਕਿ ਹਵਾ ’ਚੋਂ ਆਕਸੀਜਨ ਕੱਢਣ ’ਤੇ ਬਿਜਲੀ ਘੱਟ ਲੱਗਦੀ ਆ। ਬਿਜਲੀ ਦਾ ਖ਼ਰਚਾ 10 % ਘਟਾਉਣ ਲਈ ਆਕਸੀਜਨ ਦੇ ਟਨ ਦੇ {ten} ਯੂਰੋ ਮਿਲਣੇ ਚਾਹੀਦੇ।",
            "ਹਾਈਡ੍ਰੋਜਨ ਦੇ ਕਿਲੋ ਪਿੱਛੇ ਯੂਰੋ। ਸਲੇਟੀ: 10 ਮੈਗਾਵਾਟ ਵੱਧ ਦਾ ਖ਼ਰਚਾ",
            "ਨਾਲ-ਨਾਲ ਸਾਲ ਦੀ {oxt} ਟਨ ਆਕਸੀਜਨ ਵੀ ਬਣਦੀ ਆ। ਹਵਾ ’ਚੋਂ ਆਕਸੀਜਨ ਕੱਢਣ ’ਤੇ ਕਿਲੋ ਪਿੱਛੇ 0.25 ਯੂਨਿਟ ਲੱਗਦੀ, ਇਸ ਕਰਕੇ ਹਾਈਡ੍ਰੋਜਨ ਦੇ ਹਰ ਕਿਲੋ ਨਾਲ {okwh} ਯੂਨਿਟ ਬਚਦੀਆਂ। ਮਸ਼ੀਨ ਕਿਲੋਵਾਟ ਪਿੱਛੇ 2,000 ਯੂਰੋ ਦੀ ਆ। {fair} ਯੂਰੋ ਤੋਂ ਸਸਤੀ ਹੋਵੇ ਤਾਂ 2025 ਦੇ ਭਾਅ ’ਤੇ ਵੱਡੀ ਮਸ਼ੀਨ ਦਾ ਫ਼ਾਇਦਾ। ਸਾਰੇ ਭਾਅ ਪਹਿਲਾਂ ਪਤਾ ਮੰਨੇ ਨੇ, ਤੇ ਗਾਹਕ ਹਾਈਡ੍ਰੋਜਨ ਤੇ ਆਕਸੀਜਨ ਜਦੋਂ ਮਰਜ਼ੀ ਲੈ ਲੈਂਦੇ। ਤਾਰਾਂ ਦਾ ਕਿਰਾਇਆ ਨਹੀਂ ਗਿਣਿਆ।",
        ),
        "b36": ["{} ਮਸ਼ੀਨ", "{} ਮਸ਼ੀਨਾਂ"],
        "b37": ["ਆਪਣੀ ਮਰਜ਼ੀ", "ਹਮੇਸ਼ਾ ਘੱਟ", "ਹਮੇਸ਼ਾ ਵੱਧ"],
        "b38": ["ਹਰ ਘੰਟੇ ਦਾ ਹਿਸਾਬ", "ਮਹੀਨੇ ਦਾ ਹਿਸਾਬ"],
        "b39": ["ਨਵੇਂ ਟਰਾਲੇ", "ਪੁਰਾਣੇ ਟਰਾਲੇ", "ਵੱਡਾ, ਨਵੇਂ ਟਰਾਲੇ", "ਵੱਡਾ, ਪੁਰਾਣੇ ਟਰਾਲੇ"],
        "b40": ["ਆਕਸੀਜਨ", "ਸਸਤੇ ਘੰਟੇ", "10 ਮੈਗਾਵਾਟ ਵੱਧ"],
        "g": {"C38": ("ਸਾਲ ਦੀ ਹਰੀ ਹਾਈਡ੍ਰੋਜਨ, ਟਨ", ("ਮਹੀਨੇ ਦਾ ਹਿਸਾਬ", "ਘੰਟੇ ਦਾ ਹਿਸਾਬ"), "ਹਵਾ, ਮੈਗਾਵਾਟ", "100 ਮੈਗਾਵਾਟ ਤੋਂ ਵੱਧ ਹਵਾ ਹੋਵੇ ਤਾਂ ਦੋਵਾਂ ਹਿਸਾਬਾਂ ’ਚ ਫ਼ਰਕ ਪੈਣ ਲੱਗਦਾ।"),
              "C39": ("ਕਿਲੋ ਦਾ ਖ਼ਰਚਾ, ਯੂਰੋ", ("ਤਰਲ", "ਨਵੇਂ ਟਰਾਲੇ", "ਪੁਰਾਣੇ ਟਰਾਲੇ"), "ਕਿਲੋਮੀਟਰ", "ਦਬਾਈ ਹੋਈ ਹਾਈਡ੍ਰੋਜਨ ਸ਼ੁਰੂ ’ਚ ਸਸਤੀ ਆ, ਪਰ ਹਰ ਕਿਲੋਮੀਟਰ ਮਹਿੰਗਾ ਪੈਂਦਾ।")},
        "gn": "ਗ੍ਰਾਫ਼ ਦੇ ਅੰਕੜੇ",
        "open": "C36 ਤੋਂ C40 ਖੋਲ੍ਹੋ",
        "chkT": "{n} ਮੁਕਾਬਲੇ, {ok} ਠੀਕ, {bad} ਗ਼ਲਤ। ਮਾਡਲ GAMS ਦੇ ਦੋ ਤਰੀਕਿਆਂ ਨਾਲ ਤੇ GNU Octave ’ਚ ਦੂਜੀ ਵਾਰ ਗਿਣੇ। ਦਬਾਉਣ ਦੀ ਬਿਜਲੀ CoolProp ਨਾਲ ਮਿਲਾਈ।",
        "licT": "ਮੇਰਾ ਕੋਡ ਤੇ ਲਿਖਤ: MIT ਲਾਇਸੰਸ। ਬਿਜਲੀ ਦੇ ਭਾਅ: Bundesnetzagentur, SMARD.de, CC BY 4.0। ਮੌਸਮ: Copernicus ਦਾ ERA5, Open-Meteo.com ਤੋਂ, CC BY 4.0। ਕੰਪਨੀਆਂ ਦੇ ਨਾਂ ਸਿਰਫ਼ ਇਹ ਦੱਸਦੇ ਕਿ ਸਵਾਲ ਕਿੱਥੋਂ ਆਇਆ। ਮੇਰਾ ਉਨ੍ਹਾਂ ਨਾਲ ਕੋਈ ਸੰਬੰਧ ਨਹੀਂ, ਕੋਈ ਲੋਗੋ ਨਹੀਂ ਤੇ ਛਪੀ ਜਾਣਕਾਰੀ ਤੋਂ ਬਿਨਾਂ ਕੋਈ ਅੰਕੜਾ ਨਹੀਂ।",
        "s": ["ਬਿਜਲੀ ਦੇ ਭਾਅ: Bundesnetzagentur, SMARD.de (ਅੰਗਰੇਜ਼ੀ)", "ਮੌਸਮ ਦੇ ਅੰਕੜੇ: ERA5, Open-Meteo.com (ਅੰਗਰੇਜ਼ੀ)", "ਐਮਡਨ ’ਚ 320 ਮੈਗਾਵਾਟ: Siemens Energy (ਅੰਗਰੇਜ਼ੀ)", "ਰਾਈਨਲੈਂਡ ’ਚ 100 ਮੈਗਾਵਾਟ: ਯੂਰਪੀ ਕਮਿਸ਼ਨ, CORDIS (ਅੰਗਰੇਜ਼ੀ)", "ਤਾਰਾਂ ਦੀ ਮਦਦ: Amprion (ਅੰਗਰੇਜ਼ੀ)", "ਲਿੰਗਨ ’ਚ 100 ਮੈਗਾਵਾਟ: bp (ਜਰਮਨ)", "ਹਰੀ ਹਾਈਡ੍ਰੋਜਨ ਦਾ ਕਾਨੂੰਨ: ਯੂਰਪ 2023/1184 (ਅੰਗਰੇਜ਼ੀ)", "ਲੋਇਨਾ ਦੀ ਮਸ਼ੀਨ: Linde (ਅੰਗਰੇਜ਼ੀ)", "ਤਰਲ ਬਣਾਉਣ ਦਾ ਖ਼ਰਚਾ ਤੇ ਬਿਜਲੀ: ਅਮਰੀਕਾ ਦਾ ਊਰਜਾ ਮਹਿਕਮਾ (ਅੰਗਰੇਜ਼ੀ)", "ਓਬਰਹਾਊਜ਼ਨ ’ਚ 20 ਮੈਗਾਵਾਟ: Air Liquide (ਅੰਗਰੇਜ਼ੀ)", "ਹਵਾ ’ਚੋਂ ਆਕਸੀਜਨ ਦੀ ਬਿਜਲੀ: OSTI (ਅੰਗਰੇਜ਼ੀ)"],
    },
}
# badges and short labels are the same as for C01 to C05
SHARED = ("ev", "rel", "lim", "chk", "chkM", "cols", "lic", "src", "fig", "sources")
T = {code: {**{k: v for k, v in ONE[code].items() if k in SHARED}, **t} for code, t in T.items()}


def bars(i, code):
    """Label, value, decimals, unit of every bar. A fifth entry makes the bar grey."""
    b = T[code]["b" + i[1:]]
    if i == "C36":
        return [(b[k != "1"].format(k), v["stopped"], 0, "", *(["grey"] if k == "1" else [])) for k, v in c36["blocks"].items()]
    if i == "C37":
        return [(b[0], FIVE["best"], 1, ""), (b[1], FIVE["less"], 1, "", "grey"), (b[2], FIVE["more"], 1, "", "grey")]
    if i == "C38":
        return [(b[0], c38["hour"], 0, ""), (b[1], c38["month"], 0, "", "grey")]
    if i == "C39":
        return [(name, c39["km"][k], 0, "", *(["grey"] if "big" in k else [])) for name, k in zip(b, ("new", "old", "big_new", "big_old"), strict=True)]
    return [(b[0], c40["oxygen_eur"], 2, ""), (b[1], c40["cheaper"], 2, ""), (b[2], c40["extra"], 2, "", "grey")]


TEAL, AMBER, BLUE = "#0F766E", "#B45309", "#4338CA"
LINES = {   # x values, lines with colours, steps of the y axis, steps of the x axis, rows of the table
    "C38": (c38["sizes"], ((c38["by_month"], AMBER), (c38["by_hour"], TEAL)), range(0, 20001, 5000), range(0, 401, 100), 2),
    "C39": (c39["way"], ((c39["eur"]["liquid"], TEAL), (c39["eur"]["new"], AMBER), (c39["eur"]["old"], BLUE)), range(0, 16, 5), range(0, 1001, 250), 4),
}


def graph(i, code):
    return lines_graph(T[code]["g"][i], T[code]["gn"], LINES[i], code, 1 if i == "C39" else 0) if i in LINES else ""


companies8 = Studies(IDS, T, N, CHECKS, bars, EVIDENCE, "c36-c40", "company-questions-8", "companies-8", "company_batch8_dispatch.png", (1650, 1800), SOURCES, RELATED, graph)
