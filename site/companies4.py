"""C16 to C20: a fourth set of independent studies with questions from public projects, in English, German, Italian and Punjabi.

Every calculated number on the page is read from studies/c16-c20/data/results.json and checks.json.
Three studies also show a graph, drawn here from the same results.
No affiliation with the named companies and no endorsement. No logos, no copied press text.
"""

import json
from pathlib import Path

from batch import e, fold, num, table
from companies import T as ONE
from companies import companies
from companies2 import companies2
from companies3 import companies3
from studyset import Studies

DATA = Path(__file__).parent.parent / "studies" / "c16-c20" / "data"
R = json.loads((DATA / "results.json").read_text(encoding="utf-8"))
CHECKS = json.loads((DATA / "checks.json").read_text(encoding="utf-8"))
IDS = ["C16", "C17", "C18", "C19", "C20"]
EVIDENCE = {**dict.fromkeys(IDS, "fmanw"), "C17": "fanw", "C19": "fanw"}  # these two use no SMARD prices
SOURCES = (
    "https://www.smard.de/en",
    "https://open-meteo.com/en/docs/historical-weather-api",
    "https://www.uniper.energy/energy-storage-uniper/hydrogen-storage/hpc-krummhorn",
    "https://www.pnnl.gov/sites/default/files/media/file/Hydrogen_Methodology.pdf",
    "https://fnb-gas.de/en/news/gascade-puts-400-kilometers-of-hydrogen-core-network-into-operation/",
    "https://www.bundesnetzagentur.de/SharedDocs/Pressemitteilungen/DE/2025/20250714_Hochlauf.html",
    "https://www.bloomberg.com/news/articles/2024-10-22/germany-approves-plans-for-19-billion-hydrogen-network",
    "https://www.covestro.com/press/covestro-goes-for-green-electricity",
    "https://orsted.com/en/media/news/2019/12/799146415974816",
    "https://www.italgas.it/en/innovation/hyround/hydrogen-in-sestus-digitally-native-network",
    "https://www.powermag.com/press-releases/new-ansaldo-energia-gt36-validation-accomplished",
    "https://www.turbomachinerymag.com/view/presentation-of-the-first-gt36-gas-turbine-produced-in-genoa",
    "https://ukerc.rl.ac.uk/publications/technical_report/AdHoc_CCS_CC1011_12.pdf",
)
RELATED = {
    "C16": (companies, "C01"),
    "C17": (companies, "C04"),
    "C18": (companies3, "C11"),
    "C19": (companies3, "C15"),
    "C20": (companies2, "C06"),
}
c16, c17, c18, c19, c20 = (R[i] for i in IDS)
CURVES = R["CURVES"]
two = c18["contract"]["200"]
N = {
    "s3": (c16["store"]["3"]["saved"] / 1e6, 0),
    "sc": (c16["store"]["cavern"]["saved"] / 1e6, 0),
    "pk": (c16["peaks"]["gwh"], 0),
    "pl": (c16["plant"] / 1e6, 0),
    "salt": (c16["salt_kg"], 0),
    "bl": (c16["blind"]["cavern"]["saved"] / 1e6, 0),
    "gw": (c17["need"]["2040"], 0),
    "late": (c17["fee_late"], 1),
    "less": (c17["fee_less"], 1),
    "h6": (c17["hours"]["6000"], 2),
    "h2": (c17["hours"]["2000"], 2),
    "low": (-c17["low"] / 1e9, 1),
    "ly": (str(c17["low_year"]), None),
    "c1": (c18["contract"]["100"]["cover"] * 100, 0),
    "c2": (two["cover"] * 100, 0),
    "mk": (two["market"], 0),
    "mean": (c18["mean"], 0),
    "ws": (two["with_steam"], 0),
    "bo": (two["boiler"], 0),
    "fac": (c18["factor"], 2),
    "fh": (c18["hours"], 0),
    "st": (c18["steam"], 0),
    "sco": (round(two["co2"], -2), 0),
    "free": (c18["free"] * 100, 0),
    "n20": (round(c19["need"]["0.2"], -2), 0),
    "n5": (round(c19["need"]["0.05"], -2), 0),
    "nm": (round(c19["mean"], -2), 0),
    "nt": (round(c19["no_tank"], -2), 0),
    "kg": (c19["kg"] / 1000, 0),
    "en": (c19["energy"]["0.2"] * 100, 0),
    "co": (c19["co2"], 0),
    "le": (c19["less"] * 100, 0),
    "ha": (c19["half"] * 100, 0),
    "ph": (round(c19["plan_hours"], -2), 0),
    "g": (round(c20["gas"]["on"], -2), 0),
    "h4": (round(c20["mix"]["4.0"]["on"], -2), 0),
    "sh": (c20["share"]["0.5"] * 100, 0),
    "th": (c20["kg_h"] / 1000, 1),
    "ev": (c20["even"], 1),
    "ab": (round(c20["abate"], -1), 0),
    "el": (round(c20["electrolyzers"], -1), 0),
    "sg": (c20["gas"]["starts"], 0),
}

T = {
    "en": {
        "h": "Questions about storage, pipelines and turbines",
        "title": "C16 to C20: questions about hydrogen storage, pipelines and turbines",
        "intro": "This is the fourth set of questions from projects in Germany and Italy: a salt cavern, the fee for the hydrogen network, wind power for a chemical site, hydrogen in a town gas network and a gas turbine with hydrogen. I answered them with small models of my own. I have no affiliation with the companies, and they have not endorsed this work.",
        "desc": "Five independent small models: what a hydrogen cavern earns, one fee for the German hydrogen network, surplus wind power as steam, hydrogen in a town gas network in Sardinia, and a gas turbine with hydrogen.",
        "C16": (
            "What a hydrogen cavern earns",
            "Uniper is testing a salt cavern for hydrogen in Krummhörn and plans to offer at least 230 GWh of storage by the end of 2035. Can such a cavern pay for itself by buying power when it is cheap?",
            "Not in this model. With a store for 3 days, a hydrogen plant saves {s3} million EUR of power costs per year. A cavern for 230 GWh saves {sc} million EUR, hardly more. Large caverns are useful for something else: if the same hydrogen is needed only in the 1,000 dearest hours of the year, the store must hold {pk} GWh.",
            "EUR per year that each kg of storage earns after the extra electrolyzers are paid. Grey: what a cavern costs",
            "Assumed: electrolyzers with 500 MW for a steady need of 250 MW, 54 kWh per kg, 1.5 kWh per kg to fill the store, 1 % loss, 2,000 EUR per kW, 7 % interest and 20 years. The extra electrolyzers cost {pl} million EUR per year. A cavern costs 3.66 USD per kWh in a US study, taken here as the same number in EUR. That makes {salt} EUR per kg and year. The model knows all prices of 2025 in advance. If it only knows them until the end of the day, the cavern saves {bl} million EUR. Grid fees and the gas that must always stay in the cavern are left out.",
        ),
        "C17": (
            "One fee for the whole hydrogen network",
            "GASCADE has put about 400 km of former natural gas pipeline into operation for hydrogen. All users of the German core network pay the same fee: 25 EUR per kWh/h and year at the entry and again at the exit. How much must be booked so that the costs are paid back by 2055?",
            "About {gw} GW by 2040, entries and exits together. If these bookings come five years later, the fee would have to be {late} EUR. For one kg, entry and exit cost {h6} EUR if they are used for 6,000 full hours per year, and {h2} EUR with 2,000 hours.",
            "EUR per kg for one entry and one exit, by full hours per year",
            "Assumed: 19 billion EUR spent in equal parts from 2025 to 2032, bookings that grow in equal steps, 5 % interest on the network, 3 % on the account and 1.5 % upkeep per year, all without inflation. At the lowest point, in {ly}, {low} billion EUR are missing. With 30 % fewer bookings the fee would have to be {less} EUR. Capacity counts with the upper heating value of 39.4 kWh per kg. Discounts, the share paid by the state and real bookings are left out. The Bundesnetzagentur reviews the fee at least every three years.",
        ),
        "C18": (
            "Surplus wind power as steam",
            "Covestro buys the power of 100 MW in the wind farm Borkum Riffgrund 3 for ten years. If a site always needs 100 MW, how much of it comes from such a contract in the same hour, and what can be done with the surplus?",
            "With 100 MW of wind power, {c1} % of the need is covered in the same hour, with 200 MW {c2} %. The surplus then brings {mk} EUR/MWh at the market, while the mean price is {mean} EUR. An electric boiler that turns it into steam in cheap hours raises this to {ws} EUR. With fees of 20 EUR/MWh on its power, the boiler is hardly worth building.",
            "Share of a steady need of 100 MW covered in the same hour, by size of the contract",
            "I had no wind data for the sea. The model uses the wind in Papenburg in 2025, {fac} times as strong, so that it gives {fh} full hours per year. That number is an assumption too. Also assumed: a boiler with {bo} MW for 150 EUR per kW, gas at 35 EUR/MWh and CO₂ at 80 EUR/t, so that 1 MWh of power is worth {st} EUR as steam. With 200 MW of wind power the boiler saves {sco} t of CO₂ per year. {free} % of the surplus comes in hours with a price of zero or less. The real need and the contract price of Covestro are not public.",
        ),
        "C19": (
            "Solar hydrogen in a town gas network",
            "In Sestu in Sardinia, Italgas makes hydrogen from solar power and mixes it into the gas network, with a goal of 20 % by volume. The sun is strong in summer, but homes need most of their gas in winter. How many homes must be connected so that all the hydrogen finds a place?",
            "About {n20} homes at 20 %. With the mean of the year one would expect only {nm}. Without the tank for 550 kg it takes {nt} homes, and with a limit of 5 % about {n5}.",
            "Homes that are needed to take all the hydrogen, by limit for the mix",
            "Public are 0.5 MW of electrolyzers, 1 MW of panels and the tank. Weather data for Sestu in 2025. Assumed: 250 m³ of gas per home and year for hot water and cooking and 450 m³ for heating, no shops or factories, and electrolyzers that only follow the sun. They make {kg} t per year in the model, Italgas names about 21 t. 20 % of the volume is only {en} % of the energy and saves {co} t of CO₂ per year. Each m³ then holds {le} % less energy, so the bill has to take the mix into account. With half the homes, {ha} % of the hydrogen finds no place. The planned 70 t per year would need {ph} full hours of these electrolyzers, more than the sun gives.",
        ),
        "C20": (
            "A gas turbine with hydrogen",
            "Ansaldo Energia in Genoa builds the gas turbine GT36, which can also burn mixes with hydrogen. How often would a power plant with this turbine run at the German prices of 2025, and what changes with hydrogen?",
            "With natural gas it runs about {g} hours per year. With half the volume as hydrogen at 4 EUR/kg it runs only {h4}. Half the volume is just {sh} % of the energy, but already {th} t of hydrogen per hour. Hydrogen costs as much as gas with its CO₂ price only at {ev} EUR/kg.",
            "Hours in operation in 2025, natural gas and mixes with 50 % hydrogen by volume",
            "The efficiency of 62.6 % with a steam turbine is public. Assumed: 800 MW, a smallest load of 30 %, 60 EUR per MW for each start, 3 EUR/MWh for upkeep, gas at 35 EUR/MWh and CO₂ at 80 EUR/t. At half load the efficiency is 10 % lower, from a UK report. The model knows all prices in advance and starts {sg} times with natural gas. Full load with the mix needs about {el} MW of electrolyzers. Each t of CO₂ that is saved with hydrogen at 4 EUR/kg costs about {ab} EUR. Heat, reserve power and changes of the efficiency with hydrogen are left out.",
        ),
        "b16": ["{} day", "{} days", "230 GWh", "Cost of a cavern"],
        "b17": "{} hours",
        "b18": "{} MW",
        "b19": ["{} %", "20 %, no tank"],
        "b20": ["Natural gas", "{} EUR/kg"],
        "g": {
            "C16": ("Level of the store in 2025, in % of its size", ("3 days", "230 GWh"), "Month", "The small store fills and empties all the time. The large cavern moves slowly through the year."),
            "C17": ("Account of the network, in billion EUR", ("as planned", "5 years late"), "Year", "The account falls until the end of the 2030s. If the bookings come five years late, it does not get back to zero by 2055."),
            "C20": ("Hours in operation in 2025, by price of hydrogen in EUR/kg", ("30 % H₂", "50 % H₂", "70 % H₂"), "EUR/kg", "The more hydrogen is in the mix, the faster the running hours fall when hydrogen gets dearer."),
        },
        "gn": "Numbers of the graph",
        "mo": "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec",
        "open": "Open studies C16 to C20",
        "chkT": "{n} comparisons, {ok} passed, {bad} failed. The models were calculated a second time with GAMS, GNU Octave and with another method in Python.",
        "licT": "My code and text: MIT licence. Power prices: Bundesnetzagentur, SMARD.de, CC BY 4.0. Weather: ERA5 from Copernicus through Open-Meteo.com, CC BY 4.0. Company names only show where a question comes from. No affiliation or endorsement, no logos and no company data beyond public facts.",
        "s": [
            "Power prices: Bundesnetzagentur, SMARD.de",
            "Weather data: ERA5, Open-Meteo.com",
            "Krummhörn: Uniper",
            "Cost of a cavern: Pacific Northwest National Laboratory",
            "400 km of hydrogen pipeline: FNB Gas",
            "Fee for the core network: Bundesnetzagentur (German)",
            "Cost of the core network: Bloomberg",
            "Contract for wind power: Covestro",
            "Contract for wind power: Ørsted",
            "Sestu: Italgas",
            "Tests of the GT36: Power Magazine",
            "Efficiency of the GT36: Turbomachinery International",
            "Efficiency at half load: UK Energy Research Centre",
        ],
    },
    "de": {
        "h": "Fragen zu Speichern, Leitungen und Turbinen",
        "title": "C16 bis C20: Fragen zu Wasserstoffspeichern, Leitungen und Turbinen",
        "intro": "Das ist die vierte Reihe mit Fragen aus Projekten in Deutschland und Italien: eine Salzkaverne, das Entgelt für das Wasserstoffnetz, Windstrom für einen Chemiestandort, Wasserstoff im Gasnetz einer Stadt und eine Gasturbine mit Wasserstoff. Ich habe sie mit eigenen kleinen Modellen beantwortet. Ich stehe mit den Unternehmen in keiner Verbindung, und sie haben diese Arbeit nicht empfohlen oder geprüft.",
        "desc": "Fünf unabhängige kleine Modelle: was eine Wasserstoffkaverne einbringt, ein Entgelt für das deutsche Wasserstoffnetz, überschüssiger Windstrom als Dampf, Wasserstoff im Gasnetz einer Stadt auf Sardinien und eine Gasturbine mit Wasserstoff.",
        "C16": (
            "Was eine Wasserstoffkaverne einbringt",
            "Uniper testet in Krummhörn eine Salzkaverne für Wasserstoff und will bis Ende 2035 mindestens 230 GWh Speicher anbieten. Kann sich eine solche Kaverne allein dadurch bezahlt machen, dass der Strom gekauft wird, wenn er billig ist?",
            "In diesem Modell nicht. Mit einem Speicher für 3 Tage spart eine Wasserstoffanlage {s3} Millionen EUR Stromkosten pro Jahr. Eine Kaverne mit 230 GWh spart {sc} Millionen EUR, also kaum mehr. Große Kavernen nützen an anderer Stelle: Wird der gleiche Wasserstoff nur in den 1.000 teuersten Stunden des Jahres gebraucht, muss der Speicher {pk} GWh fassen.",
            "EUR, die jedes kg Speicher pro Jahr einbringt, wenn die zusätzlichen Elektrolyseure bezahlt sind. Grau: Kosten einer Kaverne",
            "Angenommen: Elektrolyseure mit 500 MW für einen gleichmäßigen Bedarf von 250 MW, 54 kWh pro kg, 1,5 kWh pro kg zum Einspeichern, 1 % Verlust, 2.000 EUR pro kW, 7 % Zinsen und 20 Jahre. Die zusätzlichen Elektrolyseure kosten {pl} Millionen EUR pro Jahr. Eine Kaverne kostet in einer Studie aus den USA 3,66 USD pro kWh, hier als gleiche Zahl in EUR gerechnet. Das sind {salt} EUR pro kg und Jahr. Das Modell kennt alle Preise von 2025 im Voraus. Kennt es sie nur bis zum Ende des Tages, spart die Kaverne {bl} Millionen EUR. Netzentgelte und das Gas, das immer in der Kaverne bleiben muss, fehlen.",
        ),
        "C17": (
            "Ein Entgelt für das ganze Wasserstoffnetz",
            "GASCADE hat rund 400 km ehemalige Erdgasleitung für Wasserstoff in Betrieb genommen. Alle Nutzer des deutschen Kernnetzes zahlen das gleiche Entgelt: 25 EUR pro kWh/h und Jahr bei der Einspeisung und noch einmal bei der Ausspeisung. Wie viel muss gebucht werden, damit die Kosten bis 2055 bezahlt sind?",
            "Rund {gw} GW bis 2040, Einspeisung und Ausspeisung zusammen. Kommen diese Buchungen fünf Jahre später, müsste das Entgelt {late} EUR betragen. Für ein kg kosten Einspeisung und Ausspeisung {h6} EUR, wenn sie 6.000 Volllaststunden im Jahr genutzt werden, und {h2} EUR bei 2.000 Stunden.",
            "EUR pro kg für eine Einspeisung und eine Ausspeisung, nach Volllaststunden im Jahr",
            "Angenommen: 19 Milliarden EUR, in gleichen Teilen von 2025 bis 2032 ausgegeben, Buchungen, die gleichmäßig wachsen, 5 % Zinsen auf das Netz, 3 % auf das Konto und 1,5 % Betriebskosten pro Jahr, alles ohne Inflation. Am tiefsten Punkt, im Jahr {ly}, fehlen {low} Milliarden EUR. Bei 30 % weniger Buchungen müsste das Entgelt {less} EUR betragen. Die Kapazität zählt mit dem Brennwert von 39,4 kWh pro kg. Rabatte, der Anteil des Staates und echte Buchungen fehlen. Die Bundesnetzagentur prüft das Entgelt mindestens alle drei Jahre.",
        ),
        "C18": (
            "Überschüssiger Windstrom als Dampf",
            "Covestro kauft zehn Jahre lang den Strom von 100 MW aus dem Windpark Borkum Riffgrund 3. Wenn ein Standort immer 100 MW braucht, wie viel davon liefert ein solcher Vertrag in derselben Stunde, und was kann man mit dem Überschuss machen?",
            "Mit 100 MW Windstrom sind {c1} % des Bedarfs in derselben Stunde gedeckt, mit 200 MW {c2} %. Der Überschuss bringt dann am Markt {mk} EUR/MWh, während der mittlere Preis bei {mean} EUR liegt. Ein Elektrokessel, der daraus in billigen Stunden Dampf macht, hebt das auf {ws} EUR. Mit Entgelten von 20 EUR/MWh auf seinen Strom lohnt sich der Kessel kaum noch.",
            "Anteil eines gleichmäßigen Bedarfs von 100 MW, der in derselben Stunde gedeckt ist, nach Größe des Vertrags",
            "Ich hatte keine Winddaten für die See. Das Modell nimmt den Wind von 2025 in Papenburg, {fac}-mal so stark, damit er {fh} Volllaststunden im Jahr ergibt. Auch diese Zahl ist eine Annahme. Außerdem angenommen: ein Kessel mit {bo} MW für 150 EUR pro kW, Gas zu 35 EUR/MWh und CO₂ zu 80 EUR/t. Damit ist 1 MWh Strom als Dampf {st} EUR wert. Bei 200 MW Windstrom spart der Kessel {sco} t CO₂ pro Jahr. {free} % des Überschusses fallen in Stunden mit einem Preis von null oder weniger. Der echte Bedarf und der Vertragspreis von Covestro sind nicht öffentlich.",
        ),
        "C19": (
            "Solarer Wasserstoff im Gasnetz einer Stadt",
            "In Sestu auf Sardinien macht Italgas Wasserstoff aus Solarstrom und mischt ihn ins Gasnetz. Das Ziel sind 20 % des Volumens. Die Sonne ist im Sommer stark, aber Haushalte brauchen ihr Gas vor allem im Winter. Wie viele Haushalte müssen angeschlossen sein, damit der ganze Wasserstoff einen Platz findet?",
            "Rund {n20} Haushalte bei 20 %. Mit dem Jahresmittel würde man nur {nm} erwarten. Ohne den Tank für 550 kg sind es {nt} Haushalte, mit einer Grenze von 5 % rund {n5}.",
            "Haushalte, die den ganzen Wasserstoff aufnehmen können, nach Grenze für die Beimischung",
            "Öffentlich sind 0,5 MW Elektrolyseure, 1 MW Solarmodule und der Tank. Wetterdaten für Sestu 2025. Angenommen: 250 m³ Gas pro Haushalt und Jahr für Warmwasser und Kochen und 450 m³ zum Heizen, kein Gewerbe und Elektrolyseure, die nur der Sonne folgen. Sie machen im Modell {kg} t pro Jahr, Italgas nennt rund 21 t. 20 % des Volumens sind nur {en} % der Energie und sparen {co} t CO₂ pro Jahr. Jeder m³ enthält dann {le} % weniger Energie, die Rechnung muss die Mischung also berücksichtigen. Mit halb so vielen Haushalten finden {ha} % des Wasserstoffs keinen Platz. Die geplanten 70 t pro Jahr bräuchten {ph} Volllaststunden dieser Elektrolyseure, mehr als die Sonne liefert.",
        ),
        "C20": (
            "Eine Gasturbine mit Wasserstoff",
            "Ansaldo Energia in Genua baut die Gasturbine GT36, die auch Mischungen mit Wasserstoff verbrennen kann. Wie oft würde ein Kraftwerk mit dieser Turbine bei den deutschen Preisen von 2025 laufen, und was ändert Wasserstoff?",
            "Mit Erdgas läuft es rund {g} Stunden im Jahr. Ist die Hälfte des Volumens Wasserstoff zu 4 EUR/kg, sind es nur {h4}. Die Hälfte des Volumens ist nur {sh} % der Energie, aber schon {th} t Wasserstoff pro Stunde. So viel wie Gas mit seinem CO₂-Preis kostet Wasserstoff erst bei {ev} EUR/kg.",
            "Betriebsstunden 2025, Erdgas und Mischungen mit 50 % Wasserstoff im Volumen",
            "Der Wirkungsgrad von 62,6 % mit Dampfturbine ist öffentlich. Angenommen: 800 MW, 30 % kleinste Last, 60 EUR pro MW für jeden Start, 3 EUR/MWh für den Betrieb, Gas zu 35 EUR/MWh und CO₂ zu 80 EUR/t. Bei halber Last ist der Wirkungsgrad 10 % niedriger, nach einem Bericht aus Großbritannien. Das Modell kennt alle Preise im Voraus und startet mit Erdgas {sg}-mal. Volle Last mit der Mischung braucht rund {el} MW Elektrolyseure. Jede Tonne CO₂, die mit Wasserstoff zu 4 EUR/kg gespart wird, kostet rund {ab} EUR. Wärme, Regelenergie und ein anderer Wirkungsgrad mit Wasserstoff fehlen.",
        ),
        "b16": ["{} Tag", "{} Tage", "230 GWh", "Kosten einer Kaverne"],
        "b17": "{} Stunden",
        "b18": "{} MW",
        "b19": ["{} %", "20 %, ohne Tank"],
        "b20": ["Erdgas", "{} EUR/kg"],
        "g": {
            "C16": ("Füllstand des Speichers 2025 in % seiner Größe", ("3 Tage", "230 GWh"), "Monat", "Der kleine Speicher füllt und leert sich ständig. Die große Kaverne bewegt sich langsam durch das Jahr."),
            "C17": ("Konto des Netzes in Milliarden EUR", ("wie geplant", "5 Jahre später"), "Jahr", "Das Konto fällt bis Ende der 2030er Jahre. Kommen die Buchungen fünf Jahre später, ist es 2055 noch nicht ausgeglichen."),
            "C20": ("Betriebsstunden 2025 nach Preis des Wasserstoffs in EUR/kg", ("30 % H₂", "50 % H₂", "70 % H₂"), "EUR/kg", "Je mehr Wasserstoff in der Mischung ist, desto schneller sinken die Betriebsstunden, wenn er teurer wird."),
        },
        "gn": "Zahlen der Grafik",
        "mo": "Jan Feb Mär Apr Mai Jun Jul Aug Sep Okt Nov Dez",
        "open": "Studien C16 bis C20 öffnen",
        "chkT": "{n} Vergleiche, {ok} bestanden, {bad} nicht bestanden. Die Modelle wurden mit GAMS, GNU Octave und mit einer anderen Methode in Python ein zweites Mal gerechnet.",
        "licT": "Mein Code und Text: MIT-Lizenz. Strompreise: Bundesnetzagentur, SMARD.de, CC BY 4.0. Wetter: ERA5 von Copernicus über Open-Meteo.com, CC BY 4.0. Die Namen der Unternehmen zeigen nur, woher eine Frage kommt. Keine Verbindung, keine Empfehlung, keine Logos und keine Unternehmensdaten außer öffentlichen Fakten.",
        "s": [
            "Strompreise: Bundesnetzagentur, SMARD.de",
            "Wetterdaten: ERA5, Open-Meteo.com",
            "Krummhörn: Uniper (Englisch)",
            "Kosten einer Kaverne: Pacific Northwest National Laboratory (Englisch)",
            "400 km Wasserstoffleitung: FNB Gas (Englisch)",
            "Entgelt für das Kernnetz: Bundesnetzagentur",
            "Kosten des Kernnetzes: Bloomberg (Englisch)",
            "Vertrag über Windstrom: Covestro (Englisch)",
            "Vertrag über Windstrom: Ørsted (Englisch)",
            "Sestu: Italgas (Englisch)",
            "Tests der GT36: Power Magazine (Englisch)",
            "Wirkungsgrad der GT36: Turbomachinery International (Englisch)",
            "Wirkungsgrad bei halber Last: UK Energy Research Centre (Englisch)",
        ],
    },
    "it": {
        "h": "Domande su stoccaggio, condotte e turbine",
        "title": "C16–C20: domande su stoccaggio di idrogeno, condotte e turbine",
        "intro": "È la quarta serie di domande da progetti in Germania e in Italia: una caverna salina, la tariffa per la rete dell’idrogeno, energia eolica per un sito chimico, idrogeno nella rete gas di una città e una turbina a gas con idrogeno. Ho risposto con miei piccoli modelli. Non ho legami con le aziende, che non hanno né approvato né verificato questo lavoro.",
        "desc": "Cinque piccoli modelli indipendenti: quanto rende una caverna per l’idrogeno, una tariffa unica per la rete tedesca, l’eccesso di energia eolica come vapore, idrogeno nella rete gas di una città in Sardegna e una turbina a gas con idrogeno.",
        "C16": (
            "Quanto rende una caverna per l’idrogeno",
            "Uniper sta provando una caverna salina per l’idrogeno a Krummhörn e vuole offrire almeno 230 GWh di stoccaggio entro la fine del 2035. Una caverna così può ripagarsi solo comprando elettricità quando costa poco?",
            "In questo modello no. Con uno stoccaggio per 3 giorni, un impianto risparmia {s3} milioni di EUR di elettricità all’anno. Una caverna da 230 GWh ne risparmia {sc} milioni, quasi lo stesso. Le grandi caverne servono ad altro: se lo stesso idrogeno serve solo nelle 1.000 ore più care dell’anno, lo stoccaggio deve contenere {pk} GWh.",
            "EUR all’anno che rende ogni kg di stoccaggio, una volta pagati gli elettrolizzatori in più. In grigio: il costo di una caverna",
            "Ipotesi: elettrolizzatori da 500 MW per un fabbisogno costante di 250 MW, 54 kWh per kg, 1,5 kWh per kg per riempire lo stoccaggio, 1 % di perdite, 2.000 EUR per kW, 7 % di interesse e 20 anni. Gli elettrolizzatori in più costano {pl} milioni di EUR all’anno. In uno studio degli Stati Uniti una caverna costa 3,66 USD per kWh, qui presi come lo stesso numero in EUR. Sono {salt} EUR per kg all’anno. Il modello conosce in anticipo tutti i prezzi del 2025. Se li conosce solo fino alla fine del giorno, la caverna risparmia {bl} milioni di EUR. Mancano gli oneri di rete e il gas che deve restare sempre nella caverna.",
        ),
        "C17": (
            "Una tariffa unica per la rete dell’idrogeno",
            "GASCADE ha messo in funzione per l’idrogeno circa 400 km di ex gasdotto. Tutti gli utenti della rete tedesca pagano la stessa tariffa: 25 EUR per kWh/h all’anno all’ingresso e di nuovo all’uscita. Quanta capacità va prenotata per ripagare i costi entro il 2055?",
            "Circa {gw} GW entro il 2040, tra ingressi e uscite. Se queste prenotazioni arrivano cinque anni dopo, la tariffa dovrebbe essere di {late} EUR. Per un kg, ingresso e uscita costano {h6} EUR con 6.000 ore equivalenti all’anno e {h2} EUR con 2.000 ore.",
            "EUR per kg per un ingresso e un’uscita, secondo le ore equivalenti all’anno",
            "Ipotesi: 19 miliardi di EUR spesi in parti uguali dal 2025 al 2032, prenotazioni che crescono in modo costante, 5 % di interesse sulla rete, 3 % sul conto e 1,5 % di esercizio all’anno, tutto senza inflazione. Nel punto più basso, nel {ly}, mancano {low} miliardi di EUR. Con il 30 % di prenotazioni in meno la tariffa dovrebbe essere di {less} EUR. La capacità è contata con il potere calorifico superiore, 39,4 kWh per kg. Mancano sconti, la quota dello Stato e le prenotazioni reali. La Bundesnetzagentur verifica la tariffa almeno ogni tre anni.",
        ),
        "C18": (
            "L’eccesso di energia eolica come vapore",
            "Covestro compra per dieci anni l’elettricità di 100 MW del parco eolico Borkum Riffgrund 3. Se un sito ha sempre bisogno di 100 MW, quanto arriva da un contratto così nella stessa ora, e che cosa si può fare con l’eccesso?",
            "Con 100 MW di eolico è coperto nella stessa ora il {c1} % del fabbisogno, con 200 MW il {c2} %. L’eccesso rende allora {mk} EUR/MWh sul mercato, mentre il prezzo medio è di {mean} EUR. Una caldaia elettrica che nelle ore economiche lo trasforma in vapore porta il valore a {ws} EUR. Con oneri di 20 EUR/MWh sulla sua elettricità, la caldaia conviene a malapena.",
            "Quota di un fabbisogno costante di 100 MW coperta nella stessa ora, secondo la dimensione del contratto",
            "Non avevo dati sul vento in mare. Il modello usa il vento del 2025 a Papenburg, {fac} volte più forte, in modo da avere {fh} ore equivalenti all’anno. Anche questo numero è un’ipotesi. Altre ipotesi: una caldaia da {bo} MW a 150 EUR per kW, gas a 35 EUR/MWh e CO₂ a 80 EUR/t. Così 1 MWh di elettricità vale {st} EUR come vapore. Con 200 MW di eolico la caldaia evita {sco} t di CO₂ all’anno. Il {free} % dell’eccesso arriva in ore con un prezzo pari o inferiore a zero. Il fabbisogno reale e il prezzo del contratto di Covestro non sono pubblici.",
        ),
        "C19": (
            "Idrogeno solare nella rete gas di una città",
            "A Sestu, in Sardegna, Italgas produce idrogeno dal sole e lo miscela nella rete del gas, con l’obiettivo del 20 % in volume. Il sole è forte d’estate, ma le famiglie usano il gas soprattutto d’inverno. Quante famiglie devono essere allacciate perché tutto l’idrogeno trovi posto?",
            "Circa {n20} famiglie con il 20 %. Con la media dell’anno se ne aspetterebbero solo {nm}. Senza il serbatoio da 550 kg ne servono {nt}, e con un limite del 5 % circa {n5}.",
            "Famiglie necessarie per assorbire tutto l’idrogeno, secondo il limite della miscela",
            "Sono pubblici 0,5 MW di elettrolizzatori, 1 MW di pannelli e il serbatoio. Dati meteo di Sestu per il 2025. Ipotesi: 250 m³ di gas all’anno per famiglia per acqua calda e cucina e 450 m³ per il riscaldamento, nessuna attività commerciale ed elettrolizzatori che seguono solo il sole. Nel modello producono {kg} t all’anno, Italgas indica circa 21 t. Il 20 % del volume è solo il {en} % dell’energia ed evita {co} t di CO₂ all’anno. Ogni m³ contiene allora il {le} % di energia in meno, quindi la bolletta deve tenere conto della miscela. Con metà delle famiglie, il {ha} % dell’idrogeno non trova posto. Le 70 t all’anno previste richiederebbero {ph} ore equivalenti di questi elettrolizzatori, più di quanto dia il sole.",
        ),
        "C20": (
            "Una turbina a gas con idrogeno",
            "Ansaldo Energia, a Genova, costruisce la turbina a gas GT36, che può bruciare anche miscele con idrogeno. Quante ore funzionerebbe una centrale con questa turbina ai prezzi tedeschi del 2025, e che cosa cambia con l’idrogeno?",
            "Con il gas naturale funziona circa {g} ore all’anno. Se metà del volume è idrogeno a 4 EUR/kg, solo {h4}. Metà del volume è appena il {sh} % dell’energia, ma sono già {th} t di idrogeno all’ora. L’idrogeno costa quanto il gas con il suo prezzo della CO₂ solo a {ev} EUR/kg.",
            "Ore di funzionamento nel 2025, gas naturale e miscele con il 50 % di idrogeno in volume",
            "Il rendimento del 62,6 % con turbina a vapore è pubblico. Ipotesi: 800 MW, carico minimo del 30 %, 60 EUR per MW a ogni avvio, 3 EUR/MWh per l’esercizio, gas a 35 EUR/MWh e CO₂ a 80 EUR/t. A metà carico il rendimento è più basso del 10 %, da un rapporto britannico. Il modello conosce tutti i prezzi in anticipo e con il gas naturale si avvia {sg} volte. A pieno carico la miscela richiede circa {el} MW di elettrolizzatori. Ogni t di CO₂ evitata con idrogeno a 4 EUR/kg costa circa {ab} EUR. Mancano il calore, i servizi di riserva e le variazioni di rendimento con l’idrogeno.",
        ),
        "b16": ["{} giorno", "{} giorni", "230 GWh", "Costo di una caverna"],
        "b17": "{} ore",
        "b18": "{} MW",
        "b19": ["{} %", "20 %, senza serbatoio"],
        "b20": ["Gas naturale", "{} EUR/kg"],
        "g": {
            "C16": ("Livello dello stoccaggio nel 2025, in % della sua dimensione", ("3 giorni", "230 GWh"), "Mese", "Lo stoccaggio piccolo si riempie e si svuota di continuo. La grande caverna si muove lentamente durante l’anno."),
            "C17": ("Conto della rete, in miliardi di EUR", ("come previsto", "5 anni dopo"), "Anno", "Il conto scende fino alla fine degli anni Trenta. Se le prenotazioni arrivano cinque anni dopo, nel 2055 non è ancora in pari."),
            "C20": ("Ore di funzionamento nel 2025, secondo il prezzo dell’idrogeno in EUR/kg", ("30 % H₂", "50 % H₂", "70 % H₂"), "EUR/kg", "Più idrogeno c’è nella miscela, più in fretta calano le ore quando l’idrogeno diventa più caro."),
        },
        "gn": "Numeri del grafico",
        "mo": "gen feb mar apr mag giu lug ago set ott nov dic",
        "open": "Apri gli studi C16–C20",
        "chkT": "{n} confronti, {ok} superati, {bad} non superati. I modelli sono stati calcolati una seconda volta con GAMS, GNU Octave e con un altro metodo in Python.",
        "licT": "Il mio codice e il mio testo: licenza MIT. Prezzi dell’elettricità: Bundesnetzagentur, SMARD.de, CC BY 4.0. Meteo: ERA5 di Copernicus tramite Open-Meteo.com, CC BY 4.0. I nomi delle aziende indicano solo da dove viene la domanda. Nessun legame né approvazione, nessun logo e nessun dato aziendale oltre ai fatti pubblici.",
        "s": [
            "Prezzi dell’elettricità: Bundesnetzagentur, SMARD.de (inglese)",
            "Dati meteo: ERA5, Open-Meteo.com (inglese)",
            "Krummhörn: Uniper (inglese)",
            "Costo di una caverna: Pacific Northwest National Laboratory (inglese)",
            "400 km di condotta per l’idrogeno: FNB Gas (inglese)",
            "Tariffa della rete: Bundesnetzagentur (tedesco)",
            "Costo della rete: Bloomberg (inglese)",
            "Contratto per l’energia eolica: Covestro (inglese)",
            "Contratto per l’energia eolica: Ørsted (inglese)",
            "Sestu: Italgas (inglese)",
            "Prove della GT36: Power Magazine (inglese)",
            "Rendimento della GT36: Turbomachinery International (inglese)",
            "Rendimento a metà carico: UK Energy Research Centre (inglese)",
        ],
    },
    "pa": {
        "h": "ਹਾਈਡ੍ਰੋਜਨ ਸਾਂਭਣ, ਪਾਈਪਾਂ ਤੇ ਟਰਬਾਈਨਾਂ ਬਾਰੇ ਪੰਜ ਸਵਾਲ",
        "title": "C16 ਤੋਂ C20: ਹਾਈਡ੍ਰੋਜਨ ਸਾਂਭਣ, ਪਾਈਪਾਂ ਤੇ ਟਰਬਾਈਨਾਂ ਬਾਰੇ ਪੰਜ ਸਵਾਲ",
        "intro": "ਜਰਮਨੀ ਤੇ ਇਟਲੀ ਦੇ ਕੰਮਾਂ ’ਚੋਂ ਪੰਜ ਹੋਰ ਸਵਾਲ: ਜ਼ਮੀਨ ਹੇਠ ਲੂਣ ’ਚ ਬਣਿਆ ਗੋਦਾਮ, ਪਾਈਪਾਂ ਦਾ ਕਿਰਾਇਆ, ਫ਼ੈਕਟਰੀ ਲਈ ਹਵਾ ਦੀ ਬਿਜਲੀ, ਸ਼ਹਿਰ ਦੀ ਗੈਸ ’ਚ ਹਾਈਡ੍ਰੋਜਨ ਤੇ ਹਾਈਡ੍ਰੋਜਨ ਵਾਲੀ ਟਰਬਾਈਨ। ਜਵਾਬ ਮੈਂ ਆਪਣੇ ਛੋਟੇ ਮਾਡਲਾਂ ਨਾਲ ਕੱਢੇ। ਮੇਰਾ ਇਨ੍ਹਾਂ ਕੰਪਨੀਆਂ ਨਾਲ ਕੋਈ ਸੰਬੰਧ ਨਹੀਂ ਤੇ ਨਾ ਹੀ ਉਨ੍ਹਾਂ ਨੇ ਇਹ ਕੰਮ ਪਰਖਿਆ।",
        "desc": "ਪੰਜ ਛੋਟੇ ਮਾਡਲ: ਹਾਈਡ੍ਰੋਜਨ ਦੇ ਵੱਡੇ ਗੋਦਾਮ ਦੀ ਕਮਾਈ, ਜਰਮਨੀ ਦੀਆਂ ਪਾਈਪਾਂ ਦਾ ਕਿਰਾਇਆ, ਹਵਾ ਦੀ ਵਾਧੂ ਬਿਜਲੀ ਤੋਂ ਭਾਫ਼, ਸ਼ਹਿਰ ਦੀ ਗੈਸ ’ਚ ਹਾਈਡ੍ਰੋਜਨ ਤੇ ਹਾਈਡ੍ਰੋਜਨ ਵਾਲੀ ਟਰਬਾਈਨ।",
        "C16": (
            "ਜ਼ਮੀਨ ਹੇਠਲੇ ਗੋਦਾਮ ਦੀ ਕਮਾਈ",
            "Uniper ਕੰਪਨੀ ਜਰਮਨੀ ਦੇ Krummhörn ’ਚ ਜ਼ਮੀਨ ਹੇਠ ਲੂਣ ’ਚ ਹਾਈਡ੍ਰੋਜਨ ਸਾਂਭ ਕੇ ਪਰਖ ਰਹੀ। 2035 ਦੇ ਅਖ਼ੀਰ ਤੱਕ ਘੱਟੋ-ਘੱਟ 230 GWh ਦੀ ਥਾਂ ਬਣਾਉਣੀ। ਕੀ ਸਸਤੀ ਬਿਜਲੀ ਵੇਲੇ ਗੋਦਾਮ ਭਰ ਕੇ ਇਹਦਾ ਖ਼ਰਚਾ ਨਿਕਲ ਸਕਦਾ?",
            "ਇਸ ਮਾਡਲ ’ਚ ਨਹੀਂ। 3 ਦਿਨਾਂ ਵਾਲੇ ਗੋਦਾਮ ਨਾਲ ਸਾਲ ਦੀ ਬਿਜਲੀ ਦੇ {s3} ਮਿਲੀਅਨ ਯੂਰੋ ਬਚਦੇ। 230 GWh ਵਾਲੇ ਨਾਲ {sc} ਮਿਲੀਅਨ, ਬੱਸ ਥੋੜ੍ਹੇ ਹੀ ਵੱਧ। ਵੱਡਾ ਗੋਦਾਮ ਹੋਰ ਕੰਮ ਆਉਂਦਾ: ਜੇ ਓਨੀ ਹੀ ਹਾਈਡ੍ਰੋਜਨ ਸਿਰਫ਼ ਸਾਲ ਦੇ ਸਭ ਤੋਂ ਮਹਿੰਗੇ 1,000 ਘੰਟਿਆਂ ’ਚ ਚਾਹੀਦੀ ਹੋਵੇ, ਤਾਂ {pk} GWh ਸਾਂਭਣੀ ਪੈਂਦੀ।",
            "ਗੋਦਾਮ ਦੀ ਹਰ ਕਿਲੋ ਥਾਂ ਦੀ ਸਾਲ ਦੀ ਕਮਾਈ ਯੂਰੋ ’ਚ, ਵਾਧੂ ਮਸ਼ੀਨਾਂ ਦਾ ਖ਼ਰਚਾ ਕੱਢ ਕੇ। ਸਲੇਟੀ: ਗੋਦਾਮ ਦਾ ਖ਼ਰਚਾ",
            "ਮੰਨਿਆ ਹੋਇਆ: ਲੋੜ ਹਰ ਵੇਲੇ 250 MW ਦੀ, ਮਸ਼ੀਨਾਂ 500 MW ਦੀਆਂ, ਇੱਕ ਕਿਲੋ ਲਈ 54 kWh, ਗੋਦਾਮ ਭਰਨ ਲਈ 1.5 kWh ਕਿਲੋ ਪਿੱਛੇ, 1 % ਘਾਟਾ, ਮਸ਼ੀਨਾਂ 2,000 ਯੂਰੋ ਪ੍ਰਤੀ kW, 7 % ਵਿਆਜ ਤੇ 20 ਸਾਲ। ਵਾਧੂ ਮਸ਼ੀਨਾਂ ਦਾ ਖ਼ਰਚਾ ਸਾਲ ਦਾ {pl} ਮਿਲੀਅਨ ਯੂਰੋ। ਅਮਰੀਕਾ ਦੀ ਇੱਕ ਰਿਪੋਰਟ ’ਚ ਗੋਦਾਮ 3.66 ਡਾਲਰ ਪ੍ਰਤੀ kWh, ਇੱਥੇ ਓਨੇ ਹੀ ਯੂਰੋ ਮੰਨੇ। ਇਹ ਸਾਲ ਦੇ {salt} ਯੂਰੋ ਕਿਲੋ ਪਿੱਛੇ। ਮਾਡਲ ਨੂੰ 2025 ਦੇ ਸਾਰੇ ਭਾਅ ਪਹਿਲਾਂ ਪਤਾ। ਜੇ ਸਿਰਫ਼ ਉਸੇ ਦਿਨ ਦੇ ਪਤਾ ਹੋਣ ਤਾਂ ਵੱਡਾ ਗੋਦਾਮ {bl} ਮਿਲੀਅਨ ਬਚਾਉਂਦਾ। ਤਾਰਾਂ ਦਾ ਕਿਰਾਇਆ ਤੇ ਜਿਹੜੀ ਗੈਸ ਹਮੇਸ਼ਾ ਅੰਦਰ ਰੱਖਣੀ ਪੈਂਦੀ, ਨਹੀਂ ਗਿਣੀ।",
        ),
        "C17": (
            "ਸਾਰੀਆਂ ਪਾਈਪਾਂ ਦਾ ਇੱਕੋ ਕਿਰਾਇਆ",
            "GASCADE ਕੰਪਨੀ ਨੇ ਲਗਭਗ 400 ਕਿਲੋਮੀਟਰ ਪੁਰਾਣੀ ਗੈਸ ਦੀ ਪਾਈਪ ਹਾਈਡ੍ਰੋਜਨ ਲਈ ਚਾਲੂ ਕੀਤੀ। ਜਰਮਨੀ ’ਚ ਸਾਰੇ ਇੱਕੋ ਕਿਰਾਇਆ ਦਿੰਦੇ: ਸਾਲ ਦੇ 25 ਯੂਰੋ ਪ੍ਰਤੀ kWh/h, ਪਾਉਣ ਵੇਲੇ ਵੀ ਤੇ ਕੱਢਣ ਵੇਲੇ ਵੀ। 2055 ਤੱਕ ਸਾਰਾ ਖ਼ਰਚਾ ਮੁੜਨ ਲਈ ਕਿੰਨੀ ਥਾਂ ਬੁੱਕ ਹੋਵੇ?",
            "2040 ਤੱਕ ਲਗਭਗ {gw} GW, ਪਾਉਣ ਤੇ ਕੱਢਣ ਵਾਲੀ ਮਿਲਾ ਕੇ। ਜੇ ਇਹ ਪੰਜ ਸਾਲ ਲੇਟ ਹੋਵੇ ਤਾਂ ਕਿਰਾਇਆ {late} ਯੂਰੋ ਚਾਹੀਦਾ। ਪਾਈਪ ਸਾਲ ’ਚ 6,000 ਘੰਟੇ ਭਰੀ ਚੱਲੇ ਤਾਂ ਇੱਕ ਕਿਲੋ ਦਾ ਕਿਰਾਇਆ {h6} ਯੂਰੋ, 2,000 ਘੰਟੇ ਚੱਲੇ ਤਾਂ {h2} ਯੂਰੋ।",
            "ਇੱਕ ਕਿਲੋ ਦਾ ਕਿਰਾਇਆ ਯੂਰੋ ’ਚ, ਸਾਲ ਦੇ ਭਰੇ ਘੰਟਿਆਂ ਮੁਤਾਬਕ",
            "ਮੰਨਿਆ ਹੋਇਆ: 19 ਅਰਬ ਯੂਰੋ, 2025 ਤੋਂ 2032 ਤੱਕ ਬਰਾਬਰ ਹਿੱਸਿਆਂ ’ਚ, ਬੁਕਿੰਗ ਹਰ ਸਾਲ ਇੱਕੋ ਜਿਹੀ ਵਧਦੀ, ਪਾਈਪਾਂ ਉੱਤੇ 5 % ਤੇ ਖਾਤੇ ਉੱਤੇ 3 % ਵਿਆਜ, ਸਾਂਭ-ਸੰਭਾਲ ਸਾਲ ਦੀ 1.5 %, ਮਹਿੰਗਾਈ ਨਹੀਂ ਗਿਣੀ। ਸਭ ਤੋਂ ਮਾੜੇ ਸਾਲ {ly} ’ਚ {low} ਅਰਬ ਯੂਰੋ ਘਟਦੇ। ਬੁਕਿੰਗ 30 % ਘੱਟ ਹੋਵੇ ਤਾਂ ਕਿਰਾਇਆ {less} ਯੂਰੋ ਚਾਹੀਦਾ। ਇੱਕ ਕਿਲੋ ’ਚ 39.4 kWh ਗਿਣੇ। ਛੋਟਾਂ, ਸਰਕਾਰ ਦਾ ਹਿੱਸਾ ਤੇ ਅਸਲੀ ਬੁਕਿੰਗ ਨਹੀਂ ਗਿਣੀ। ਸਰਕਾਰੀ ਦਫ਼ਤਰ ਘੱਟੋ-ਘੱਟ ਹਰ ਤਿੰਨ ਸਾਲ ਬਾਅਦ ਕਿਰਾਇਆ ਪਰਖਦਾ।",
        ),
        "C18": (
            "ਹਵਾ ਦੀ ਵਾਧੂ ਬਿਜਲੀ ਤੋਂ ਭਾਫ਼",
            "Covestro ਕੰਪਨੀ ਦਸ ਸਾਲ ਲਈ ਸਮੁੰਦਰ ਦੀਆਂ ਪੌਣ ਚੱਕੀਆਂ Borkum Riffgrund 3 ਤੋਂ 100 MW ਦੀ ਬਿਜਲੀ ਲੈਂਦੀ। ਜੇ ਕਿਸੇ ਫ਼ੈਕਟਰੀ ਨੂੰ ਹਰ ਵੇਲੇ 100 MW ਚਾਹੀਦੀ ਹੋਵੇ, ਤਾਂ ਉਸੇ ਘੰਟੇ ਕਿੰਨੀ ਮਿਲਦੀ, ਤੇ ਵਾਧੂ ਬਿਜਲੀ ਦਾ ਕੀ ਕਰੀਏ?",
            "100 MW ਨਾਲ ਲੋੜ ਦਾ {c1} % ਉਸੇ ਘੰਟੇ ਪੂਰਾ ਹੁੰਦਾ, 200 MW ਨਾਲ {c2} %। ਫਿਰ ਵਾਧੂ ਬਿਜਲੀ ਮੰਡੀ ’ਚ {mk} EUR/MWh ਦੀ ਵਿਕਦੀ, ਜਦਕਿ ਔਸਤ ਭਾਅ {mean} ਯੂਰੋ। ਸਸਤੇ ਘੰਟਿਆਂ ’ਚ ਬਿਜਲੀ ਵਾਲਾ ਬਾਇਲਰ ਉਹਤੋਂ ਭਾਫ਼ ਬਣਾਵੇ ਤਾਂ {ws} ਯੂਰੋ ਮਿਲਦੇ। ਜੇ ਬਾਇਲਰ ਦੀ ਬਿਜਲੀ ਉੱਤੇ 20 EUR/MWh ਕਿਰਾਇਆ ਲੱਗੇ ਤਾਂ ਬਾਇਲਰ ਮਸਾਂ ਹੀ ਪੁੱਗਦਾ।",
            "100 MW ਦੀ ਲੋੜ ਦਾ ਹਿੱਸਾ ਜਿਹੜਾ ਉਸੇ ਘੰਟੇ ਪੂਰਾ ਹੁੰਦਾ, ਖ਼ਰੀਦੀ ਬਿਜਲੀ ਮੁਤਾਬਕ",
            "ਸਮੁੰਦਰ ਦੀ ਹਵਾ ਦੇ ਅੰਕੜੇ ਮੇਰੇ ਕੋਲ ਨਹੀਂ ਸੀ। ਮਾਡਲ ’ਚ Papenburg ਦੀ 2025 ਦੀ ਹਵਾ {fac} ਗੁਣਾ ਤੇਜ਼ ਮੰਨੀ, ਤਾਂ ਜੋ ਸਾਲ ਦੇ {fh} ਭਰੇ ਘੰਟੇ ਬਣਨ। ਇਹ ਅੰਕੜਾ ਵੀ ਮੰਨਿਆ ਹੋਇਆ। ਨਾਲੇ: ਬਾਇਲਰ {bo} MW ਦਾ, 150 ਯੂਰੋ ਪ੍ਰਤੀ kW, ਗੈਸ 35 EUR/MWh ਤੇ CO₂ 80 ਯੂਰੋ ਟਨ। ਇਸ ਹਿਸਾਬ ਨਾਲ 1 MWh ਬਿਜਲੀ ਦੀ ਭਾਫ਼ {st} ਯੂਰੋ ਦੀ। 200 MW ਹਵਾ ਨਾਲ ਬਾਇਲਰ ਸਾਲ ਦੀ {sco} ਟਨ CO₂ ਬਚਾਉਂਦਾ। ਵਾਧੂ ਬਿਜਲੀ ਦਾ {free} % ਉਨ੍ਹਾਂ ਘੰਟਿਆਂ ’ਚ ਆਉਂਦਾ ਜਦੋਂ ਭਾਅ ਸਿਫ਼ਰ ਜਾਂ ਘੱਟ ਹੁੰਦਾ। Covestro ਦੀ ਅਸਲੀ ਲੋੜ ਤੇ ਭਾਅ ਛਪੇ ਨਹੀਂ।",
        ),
        "C19": (
            "ਸ਼ਹਿਰ ਦੀ ਗੈਸ ’ਚ ਧੁੱਪ ਵਾਲੀ ਹਾਈਡ੍ਰੋਜਨ",
            "ਇਟਲੀ ਦੇ ਟਾਪੂ ਸਾਰਡੀਨੀਆ ਦੇ ਕਸਬੇ Sestu ’ਚ Italgas ਕੰਪਨੀ ਧੁੱਪ ਤੋਂ ਹਾਈਡ੍ਰੋਜਨ ਬਣਾ ਕੇ ਘਰਾਂ ਦੀ ਗੈਸ ’ਚ ਰਲਾਉਂਦੀ। ਟੀਚਾ 20 % ਦਾ। ਧੁੱਪ ਗਰਮੀਆਂ ’ਚ ਤੇਜ਼, ਪਰ ਘਰਾਂ ਨੂੰ ਗੈਸ ਸਿਆਲ ’ਚ ਵੱਧ ਚਾਹੀਦੀ। ਸਾਰੀ ਹਾਈਡ੍ਰੋਜਨ ਵਰਤਣ ਲਈ ਕਿੰਨੇ ਘਰ ਚਾਹੀਦੇ?",
            "20 % ਨਾਲ ਲਗਭਗ {n20} ਘਰ। ਸਾਲ ਦੀ ਔਸਤ ਨਾਲ ਗਿਣੀਏ ਤਾਂ ਸਿਰਫ਼ {nm} ਲੱਗਦੇ। 550 ਕਿਲੋ ਵਾਲੀ ਟੈਂਕੀ ਤੋਂ ਬਿਨਾਂ {nt} ਘਰ, ਤੇ ਜੇ ਹੱਦ 5 % ਹੋਵੇ ਤਾਂ ਲਗਭਗ {n5} ਘਰ।",
            "ਸਾਰੀ ਹਾਈਡ੍ਰੋਜਨ ਵਰਤਣ ਲਈ ਕਿੰਨੇ ਘਰ ਚਾਹੀਦੇ, ਰਲਾਉਣ ਦੀ ਹੱਦ ਮੁਤਾਬਕ",
            "ਛਪੇ ਹੋਏ ਅੰਕੜੇ: 0.5 MW ਮਸ਼ੀਨਾਂ, 1 MW ਪੈਨਲ ਤੇ ਟੈਂਕੀ। ਮੌਸਮ Sestu ਦਾ, 2025 ਦਾ। ਮੰਨਿਆ ਹੋਇਆ: ਇੱਕ ਘਰ ਸਾਲ ਦੀ 250 m³ ਗੈਸ ਪਾਣੀ ਤੇ ਰਸੋਈ ਲਈ ਤੇ 450 m³ ਘਰ ਗਰਮ ਕਰਨ ਲਈ ਵਰਤਦਾ, ਦੁਕਾਨਾਂ ਨਹੀਂ ਗਿਣੀਆਂ, ਮਸ਼ੀਨਾਂ ਸਿਰਫ਼ ਧੁੱਪ ਨਾਲ ਚੱਲਦੀਆਂ। ਮਾਡਲ ’ਚ ਸਾਲ ਦੀ {kg} ਟਨ ਬਣਦੀ, Italgas ਲਗਭਗ 21 ਟਨ ਦੱਸਦੀ। ਗੈਸ ਦਾ 20 % ਹਿੱਸਾ ਪਰ ਊਰਜਾ ਦਾ ਸਿਰਫ਼ {en} %, ਤੇ ਸਾਲ ਦੀ {co} ਟਨ CO₂ ਬਚਦੀ। ਹਰ m³ ’ਚ {le} % ਘੱਟ ਊਰਜਾ ਹੁੰਦੀ, ਸੋ ਬਿੱਲ ’ਚ ਇਹ ਗਿਣਨਾ ਪੈਂਦਾ। ਅੱਧੇ ਘਰ ਹੋਣ ਤਾਂ {ha} % ਹਾਈਡ੍ਰੋਜਨ ਲਈ ਥਾਂ ਨਹੀਂ ਬਚਦੀ। ਸਾਲ ਦੀ 70 ਟਨ ਵਾਲੀ ਯੋਜਨਾ ਲਈ ਇਹ ਮਸ਼ੀਨਾਂ {ph} ਘੰਟੇ ਪੂਰੀਆਂ ਚੱਲਣ, ਧੁੱਪ ਏਨੇ ਨਹੀਂ ਦਿੰਦੀ।",
        ),
        "C20": (
            "ਹਾਈਡ੍ਰੋਜਨ ਵਾਲੀ ਗੈਸ ਟਰਬਾਈਨ",
            "ਇਟਲੀ ਦੇ ਸ਼ਹਿਰ Genoa ਦੀ Ansaldo Energia ਕੰਪਨੀ GT36 ਨਾਂ ਦੀ ਗੈਸ ਟਰਬਾਈਨ ਬਣਾਉਂਦੀ, ਜਿਹੜੀ ਹਾਈਡ੍ਰੋਜਨ ਰਲੀ ਗੈਸ ਵੀ ਬਾਲ ਸਕਦੀ। ਜਰਮਨੀ ਦੇ 2025 ਦੇ ਭਾਅ ਉੱਤੇ ਇਹੋ ਜਿਹਾ ਬਿਜਲੀ ਘਰ ਕਿੰਨੇ ਘੰਟੇ ਚੱਲਦਾ, ਤੇ ਹਾਈਡ੍ਰੋਜਨ ਨਾਲ ਕੀ ਬਦਲਦਾ?",
            "ਆਮ ਗੈਸ ਨਾਲ ਸਾਲ ’ਚ ਲਗਭਗ {g} ਘੰਟੇ। ਅੱਧੀ ਹਾਈਡ੍ਰੋਜਨ ਰਲੀ ਹੋਵੇ, 4 ਯੂਰੋ ਕਿਲੋ ਵਾਲੀ, ਤਾਂ ਸਿਰਫ਼ {h4} ਘੰਟੇ। ਅੱਧੀ ਗੈਸ ਊਰਜਾ ਦਾ ਸਿਰਫ਼ {sh} % ਬਣਦੀ, ਪਰ ਘੰਟੇ ਦੀ {th} ਟਨ ਹਾਈਡ੍ਰੋਜਨ ਲੱਗਦੀ। ਗੈਸ ਤੇ ਉਹਦੀ CO₂ ਦੇ ਖ਼ਰਚੇ ਦੇ ਬਰਾਬਰ ਹਾਈਡ੍ਰੋਜਨ {ev} ਯੂਰੋ ਕਿਲੋ ਉੱਤੇ ਹੀ ਆਉਂਦੀ।",
            "2025 ’ਚ ਚੱਲਣ ਦੇ ਘੰਟੇ, ਆਮ ਗੈਸ ਤੇ 50 % ਹਾਈਡ੍ਰੋਜਨ ਵਾਲੀ ਗੈਸ",
            "62.6 % ਦਾ ਅੰਕੜਾ ਛਪਿਆ ਹੋਇਆ, ਭਾਫ਼ ਵਾਲੀ ਟਰਬਾਈਨ ਸਮੇਤ। ਮੰਨਿਆ ਹੋਇਆ: 800 MW, ਘੱਟੋ-ਘੱਟ 30 % ਉੱਤੇ ਚੱਲਣਾ, ਹਰ ਵਾਰ ਚਾਲੂ ਕਰਨ ਦੇ 60 ਯੂਰੋ ਪ੍ਰਤੀ MW, ਸਾਂਭ-ਸੰਭਾਲ 3 EUR/MWh, ਗੈਸ 35 EUR/MWh ਤੇ CO₂ 80 ਯੂਰੋ ਟਨ। ਇੰਗਲੈਂਡ ਦੀ ਇੱਕ ਰਿਪੋਰਟ ਮੁਤਾਬਕ ਅੱਧਾ ਚਲਾਈਏ ਤਾਂ ਗੈਸ ਦਾ ਫ਼ਾਇਦਾ 10 % ਘੱਟ। ਮਾਡਲ ਨੂੰ ਸਾਰੇ ਭਾਅ ਪਹਿਲਾਂ ਪਤਾ ਤੇ ਆਮ ਗੈਸ ਨਾਲ {sg} ਵਾਰ ਚਾਲੂ ਹੁੰਦਾ। ਰਲੀ ਗੈਸ ਨਾਲ ਪੂਰਾ ਚਲਾਉਣ ਲਈ ਲਗਭਗ {el} MW ਦੀਆਂ ਹਾਈਡ੍ਰੋਜਨ ਬਣਾਉਣ ਵਾਲੀਆਂ ਮਸ਼ੀਨਾਂ ਚਾਹੀਦੀਆਂ। 4 ਯੂਰੋ ਕਿਲੋ ਉੱਤੇ ਇੱਕ ਟਨ CO₂ ਬਚਾਉਣ ਦਾ ਖ਼ਰਚਾ ਲਗਭਗ {ab} ਯੂਰੋ। ਗਰਮੀ ਦੀ ਕਮਾਈ ਨਹੀਂ ਗਿਣੀ।",
        ),
        "b16": ["{} ਦਿਨ", "{} ਦਿਨ", "230 GWh", "ਗੋਦਾਮ ਦਾ ਖ਼ਰਚਾ"],
        "b17": "{} ਘੰਟੇ",
        "b18": "{} MW",
        "b19": ["{} %", "20 %, ਟੈਂਕੀ ਬਿਨਾਂ"],
        "b20": ["ਆਮ ਗੈਸ", "{} ਯੂਰੋ ਕਿਲੋ"],
        "g": {
            "C16": ("2025 ’ਚ ਗੋਦਾਮ ਕਿੰਨਾ ਭਰਿਆ, % ’ਚ", ("3 ਦਿਨ", "230 GWh"), "ਮਹੀਨਾ", "ਛੋਟਾ ਗੋਦਾਮ ਝੱਟ ਭਰਦਾ ਤੇ ਝੱਟ ਖ਼ਾਲੀ ਹੁੰਦਾ। ਵੱਡਾ ਸਾਰਾ ਸਾਲ ਹੌਲੀ-ਹੌਲੀ ਬਦਲਦਾ।"),
            "C17": ("ਪਾਈਪਾਂ ਦਾ ਖਾਤਾ, ਅਰਬ ਯੂਰੋ ’ਚ", ("ਸਮੇਂ ਸਿਰ", "5 ਸਾਲ ਲੇਟ"), "ਸਾਲ", "ਖਾਤਾ 2040 ਦੇ ਨੇੜੇ ਤੱਕ ਘਟਦਾ। ਬੁਕਿੰਗ ਪੰਜ ਸਾਲ ਲੇਟ ਹੋਵੇ ਤਾਂ 2055 ਤੱਕ ਵੀ ਪੂਰਾ ਨਹੀਂ ਹੁੰਦਾ।"),
            "C20": ("2025 ’ਚ ਚੱਲਣ ਦੇ ਘੰਟੇ, ਹਾਈਡ੍ਰੋਜਨ ਦੇ ਭਾਅ ਮੁਤਾਬਕ, ਯੂਰੋ ਕਿਲੋ", ("30 % H₂", "50 % H₂", "70 % H₂"), "ਯੂਰੋ ਕਿਲੋ", "ਗੈਸ ’ਚ ਜਿੰਨੀ ਵੱਧ ਹਾਈਡ੍ਰੋਜਨ ਰਲੀ ਹੋਵੇ, ਭਾਅ ਵਧਣ ਨਾਲ ਘੰਟੇ ਓਨੇ ਹੀ ਛੇਤੀ ਘਟਦੇ।"),
        },
        "gn": "ਗ੍ਰਾਫ਼ ਦੇ ਅੰਕੜੇ",
        "mo": "ਜਨਵਰੀ ਫ਼ਰਵਰੀ ਮਾਰਚ ਅਪ੍ਰੈਲ ਮਈ ਜੂਨ ਜੁਲਾਈ ਅਗਸਤ ਸਤੰਬਰ ਅਕਤੂਬਰ ਨਵੰਬਰ ਦਸੰਬਰ",
        "open": "C16 ਤੋਂ C20 ਖੋਲ੍ਹੋ",
        "chkT": "{n} ਮੁਕਾਬਲੇ, {ok} ਠੀਕ, {bad} ਗ਼ਲਤ। ਮਾਡਲ GAMS ’ਚ, GNU Octave ’ਚ ਤੇ Python ਦੇ ਦੂਜੇ ਤਰੀਕੇ ਨਾਲ ਦੂਜੀ ਵਾਰ ਗਿਣੇ।",
        "licT": "ਮੇਰਾ ਕੋਡ ਤੇ ਲਿਖਤ: MIT ਲਾਇਸੰਸ। ਬਿਜਲੀ ਦੇ ਭਾਅ: Bundesnetzagentur, SMARD.de, CC BY 4.0। ਮੌਸਮ: Copernicus ਦਾ ERA5, Open-Meteo.com ਤੋਂ, CC BY 4.0। ਕੰਪਨੀਆਂ ਦੇ ਨਾਂ ਸਿਰਫ਼ ਇਹ ਦੱਸਦੇ ਕਿ ਸਵਾਲ ਕਿੱਥੋਂ ਆਇਆ। ਮੇਰਾ ਉਨ੍ਹਾਂ ਨਾਲ ਕੋਈ ਸੰਬੰਧ ਨਹੀਂ, ਕੋਈ ਲੋਗੋ ਨਹੀਂ ਤੇ ਛਪੀ ਜਾਣਕਾਰੀ ਤੋਂ ਬਿਨਾਂ ਕੋਈ ਅੰਕੜਾ ਨਹੀਂ।",
        "s": [
            "ਬਿਜਲੀ ਦੇ ਭਾਅ: Bundesnetzagentur, SMARD.de (ਅੰਗਰੇਜ਼ੀ)",
            "ਮੌਸਮ ਦੇ ਅੰਕੜੇ: ERA5, Open-Meteo.com (ਅੰਗਰੇਜ਼ੀ)",
            "Krummhörn: Uniper (ਅੰਗਰੇਜ਼ੀ)",
            "ਗੋਦਾਮ ਦਾ ਖ਼ਰਚਾ: Pacific Northwest National Laboratory (ਅੰਗਰੇਜ਼ੀ)",
            "400 ਕਿਲੋਮੀਟਰ ਪਾਈਪ: FNB Gas (ਅੰਗਰੇਜ਼ੀ)",
            "ਪਾਈਪਾਂ ਦਾ ਕਿਰਾਇਆ: Bundesnetzagentur (ਜਰਮਨ)",
            "ਪਾਈਪਾਂ ਦਾ ਖ਼ਰਚਾ: Bloomberg (ਅੰਗਰੇਜ਼ੀ)",
            "ਹਵਾ ਦੀ ਬਿਜਲੀ ਦਾ ਸੌਦਾ: Covestro (ਅੰਗਰੇਜ਼ੀ)",
            "ਹਵਾ ਦੀ ਬਿਜਲੀ ਦਾ ਸੌਦਾ: Ørsted (ਅੰਗਰੇਜ਼ੀ)",
            "Sestu: Italgas (ਅੰਗਰੇਜ਼ੀ)",
            "GT36 ਦੀ ਪਰਖ: Power Magazine (ਅੰਗਰੇਜ਼ੀ)",
            "GT36 ਦੀ ਸਮਰੱਥਾ: Turbomachinery International (ਅੰਗਰੇਜ਼ੀ)",
            "ਅੱਧਾ ਚਲਾਉਣ ਦਾ ਅਸਰ: UK Energy Research Centre (ਅੰਗਰੇਜ਼ੀ)",
        ],
    },
}
# badges and short labels are the same as for C01 to C05
SHARED = ("ev", "rel", "lim", "chk", "chkM", "cols", "lic", "src", "fig", "sources")
T = {code: {**{k: v for k, v in ONE[code].items() if k in SHARED}, **t} for code, t in T.items()}


def bars(i, code):
    """Label, value, decimals, unit of every bar. A fifth entry makes the bar grey."""
    t = T[code]
    if i == "C16":
        s = c16["store"]
        return [
            (t["b16"][0].format(1), s["1"]["left_kg"], 1, ""),
            *((t["b16"][1].format(k), s[k]["left_kg"], 1, "") for k in ("3", "7", "30")),
            (t["b16"][2], s["cavern"]["left_kg"], 1, ""),
            (t["b16"][3], c16["salt_kg"], 1, "", "grey"),
        ]
    if i == "C17":
        return [(t["b17"].format(num(int(k), code, 0)), v, 2, "") for k, v in c17["hours"].items()]
    if i == "C18":
        return [(t["b18"].format(k), v["cover"] * 100, 0, " %") for k, v in c18["contract"].items()]
    if i == "C19":
        return [
            *((t["b19"][0].format(k), c19["need"][v], 0, "") for k, v in ((20, "0.2"), (10, "0.1"), (5, "0.05"))),
            (t["b19"][1], c19["no_tank"], 0, "", "grey"),
        ]
    return [
        (t["b20"][0], c20["gas"]["on"], 0, "", "grey"),
        *((t["b20"][1].format(num(float(k), code, 1 if k == "5.5" else 0)), v["on"], 0, "") for k, v in c20["mix"].items()),
    ]


TEAL, AMBER, INK = "#0F766E", "#B45309", "#334155"
COLOURS = {"C16": (AMBER, TEAL), "C17": (TEAL, AMBER), "C20": ("#2A9D92", "#0F766E", "#134E4A")}
LEFT, RIGHT, TOP, BOTTOM = 50, 352, 12, 196


def series(i):
    """x values, lines, (lowest, highest, step) of the y axis, x ticks, decimals."""
    if i == "C16":
        days = range(len(CURVES["level"]["3"]))
        return list(days), [CURVES["level"]["3"], CURVES["level"]["cavern"]], (0, 100, 25), [0, 90, 181, 273], 0
    if i == "C17":
        m = CURVES["money"]
        return m["years"], [m["plan"], m["late"]], (-15, 0, 5), [2025, 2035, 2045, 2055], 1
    m = CURVES["turbine"]
    return m["prices"], [m["hours"][k] for k in ("0.3", "0.5", "0.7")], (0, 8000, 2000), [1, 2, 3, 4, 5, 6], 0


def months(values):
    """Mean of every month from 365 daily values."""
    out, day = [], 0
    for n in (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31):
        out.append(sum(values[day:day + n]) / n)
        day += n
    return out


def graph(i, code):
    """A graph with a legend, a sentence and the numbers as a table. No script needed."""
    if i not in COLOURS:
        return ""
    t = T[code]
    title, names, axis, sentence = t["g"][i]
    xs, lines, (low, high, step), ticks, places = series(i)
    month = t["mo"].split()

    def px(x):
        return round(LEFT + (x - xs[0]) / (xs[-1] - xs[0]) * (RIGHT - LEFT), 1)

    def py(y):
        return round(BOTTOM - (y - low) / (high - low) * (BOTTOM - TOP), 1)

    def head(x):
        return month[round(x / 30.4)] if i == "C16" else str(x) if i == "C17" else num(x, code, 0)

    grid = "".join(
        f'<path d="M{LEFT} {py(y)}H{RIGHT}" stroke="{"#64748B" if y == 0 else "#E2E8F0"}"/><text x="{LEFT - 6}" y="{py(y) + 4}" text-anchor="end">{num(y, code, 0)}</text>'
        for y in range(low, high + 1, step)
    )
    grid += "".join(f'<text x="{px(x)}" y="{BOTTOM + 18}" text-anchor="{"start" if x == ticks[0] else "end" if x == xs[-1] else "middle"}">{e(head(x))}</text>' for x in ticks)
    draw = "".join(f'<path d="M{"L".join(f"{px(x)} {py(y)}" for x, y in zip(xs, v))}" fill="none" stroke="{c}" stroke-width="2" stroke-linejoin="round"/>' for v, c in zip(lines, COLOURS[i]))
    if i == "C16":
        rows = [(m, *(num(x, code, 0) + " %" for x in v)) for m, *v in zip(month, *(months(v) for v in lines))]
    else:
        every = 5 if i == "C17" else 1
        rows = [(str(x) if i == "C17" else num(x, code, 1), *(num(y, code, places) for y in v)) for x, *v in list(zip(xs, *lines))[::every]]
        draw += "".join(
            f'<circle cx="{px(x)}" cy="{py(y)}" r="4" fill="{c}" stroke="#fff" stroke-width="2"><title>{e(n)}, {str(x) if i == "C17" else num(x, code, 1)}: {num(y, code, places)}</title></circle>'
            for v, c, n in zip(lines, COLOURS[i], names) for x, y in list(zip(xs, v))[::every]
        )
    legend = "".join(f'<li style="display:flex;align-items:center;gap:6px"><svg width="18" height="4" aria-hidden="true"><path d="M0 2H18" stroke="{c}" stroke-width="4"/></svg>{e(n)}</li>' for n, c in zip(names, COLOURS[i]))
    return (
        f'<figure class="gg" style="margin:16px 0"><figcaption class="gc">{e(title)}</figcaption><ul style="display:flex;flex-wrap:wrap;gap:4px 16px;margin:4px 0;font-size:14px">{legend}</ul>'
        f'<svg viewBox="0 0 360 222" role="img" aria-label="{e(title)}. {e(sentence)}" style="display:block;width:100%;height:auto" font-size="14" fill="{INK}">{grid}{draw}</svg>'
        f'<p>{e(sentence)}</p></figure>{fold(t["gn"], table((axis, *names), rows))}'
    )


companies4 = Studies(
    IDS,
    T,
    N,
    CHECKS,
    bars,
    EVIDENCE,
    "c16-c20",
    "company-questions-4",
    "companies-4",
    "company_batch4_gate.png",
    (1650, 1800),
    SOURCES,
    RELATED,
    graph,
)
