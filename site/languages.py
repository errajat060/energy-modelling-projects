"""Short German and Italian versions of the website. The English page is the original.

Each text stands next to its project key, so a test can compare the numbers with the English page.
"""
from icon import ICON
import html
import topics
import json
import re

from punjabi import PA

import batch
from germany import germany
from thermo import thermo
from companies import companies
from companies2 import companies2
from companies3 import companies3
URL = "https://errajat060.github.io/energy-modelling-projects/"
GIT = "https://github.com/errajat060/"

# Official sources behind the data: key, link. The words are in the language tables below.
OFFICIAL = [
    ("prices", "https://www.smard.de/en"),
    ("grid", "https://www.bundesnetzagentur.de/SharedDocs/Pressemitteilungen/EN/2024/20241022_H2.html"),
    ("fee", "https://www.bundesnetzagentur.de/1065986"),
    ("wind", "https://digitale-bibliothek.bsh.bund.de/viewer/fulltext/189920/9/"),
    ("puglia", "https://observatory.clean-hydrogen.europa.eu/hy2infra/ws1-large-scale-electrolysis/pghyv-srl-apulia-green-hydrogen-valley-project-it49"),
    ("voll", "https://www.acer.europa.eu/sites/default/files/documents/Publications/ACER-2026-Monitoring-Report-Security-of-EU-electricity-supply.pdf"),
    ("load", "https://www.entsoe.eu/data/power-stats/"),
    ("cost", "https://ens.dk/en/analyses-and-statistics/technology-catalogues"),
    ("rail", "https://www.mit.gov.it/comunicazione/news/trasporto-ferroviario-assegnati-300-milioni-per-realizzazione-impianti-per"),
    ("wear", "https://www.energy.gov/node/4827231"),
    ("co2", "https://www.ipcc-nggip.iges.or.jp/public/2006gl/pdf/2_Volume2/V2_2_Ch2_Stationary_Combustion.pdf"),
]
OFFICIAL_EN = {
    "prices": ("SMARD.de, Bundesnetzagentur", "All 8,760 German power prices of 2025"),
    "grid": ("Bundesnetzagentur", "Approval of the German hydrogen core grid"),
    "wind": ("BSH, German maritime agency", "Wind measured at FINO1 in the North Sea"),
    "puglia": ("European Hydrogen Observatory", "EU project page for Puglia"),
    "wear": ("US Department of Energy", "Targets for hot electrolyzer stacks"),
                 "fee": ("Bundesnetzagentur", "Fee for the hydrogen core grid: 25 EUR per kWh/h and year"),
                 "voll": ("ACER, EU energy regulators", "Cost of missing power in Germany: 12,240 EUR/MWh"),
                 "load": ("ENTSO-E, European grid operators", "Highest and lowest German power demand in 2023"),
                 "cost": ("Danish Energy Agency", "Wind, solar and battery costs, through the open PyPSA data set"),
                 "rail": ("Italian Ministry of Transport", "300 million EUR for hydrogen in rail, 2023"),
                 "co2": ("IPCC, United Nations", "CO₂ from coal and gas: 94.6 and 56.1 t/TJ"),
}

DE = {
    "code": "de", "locale": "de_DE", "name": "Deutsch",
    "title": "Rajat Kumar: Modelle für Wasserstoff und Stromsysteme",
    "desc": "62 Beiträge zu Wasserstoff und Strom: 14 offene Projekte, 15 Studien zu Fragen aus öffentlichen Projekten, 4 Studien zu Metallhydriden, 5 Studien zu Deutschland, 5 neue Standorte, 13 neue kleine Modelle und 6 Fallstudien zu echten Wasserstoffprojekten, kurz auf Deutsch. Mit Code, Quellen und amtlichen Daten.",
    "skip": "Direkt zum Inhalt", "langs": "Sprache", "signs": ["Handschlag, ein Zeichen für Zusammenhalt", "Handschlag", "Lachendes Gesicht, ein Zeichen für Menschlichkeit", "Menschlichkeit"],
    "h1": "Wasserstoff erzeugen, wenn Strom günstig ist",
    "slides": "Jede Zeile oben ist ein Ergebnis eines meiner offenen Modelle. Die Seite dazu zeigt Daten, Code und Grenzen.",
    "lead": "Wer teure Stunden meidet, senkt in meinem Modell die Kosten von 6,24 auf 5,84 EUR/kg. Alle deutschen Strompreise von 2025 sind dabei vorab bekannt.",
    "who": "Rajat Kumar, Masterstudium Power Engineering an der BTU Cottbus-Senftenberg. Offen für Promotionsstellen und Stellen im Energiebereich ab April 2027.",
    "full": "Ganze Website auf Englisch", "cv": "Lebenslauf",
    "map": "Karte aller 8.760 Stunden von 2025. Die Tage laufen von links nach rechts, die Stunden von oben nach unten. Farbige Stunden liegen unter der Preisgrenze.",
    "scroll": "Schnell durch die Seite",
    "scroll_up": "Eine Bildschirmhöhe nach oben",
    "scroll_down": "Eine Bildschirmhöhe nach unten",
    "ask": "Wann würden Sie die Anlage einschalten?", "limit": "Höchster Strompreis",
    "say": ["Die Anlage läuft", "von 8.760 Stunden. Der Strom für 1 kg Wasserstoff kostet", "Die Anlage läuft nie."],
    "maptext": "Jedes Feld ist eine Stunde von 2025. Grün: Die Anlage läuft. Orange: Der Preis liegt unter null. Nur Strom mit 53,6 kWh pro kg, ohne Anlage, Netzentgelte und Steuern.",
    "touch": "Tippen Sie auf die Karte oder nutzen Sie die Pfeiltasten, um eine Stunde zu prüfen.",
    "data": "Amtliche Daten", "datatext": "Elf amtliche oder öffentliche Quellen aus meinen Modellen, zum Öffnen und Vergleichen. Diese Stellen haben meine Arbeit nicht geprüft.",
    "official": {"prices": ("SMARD.de, Bundesnetzagentur", "Alle 8.760 deutschen Strompreise von 2025"), "grid": ("Bundesnetzagentur", "Genehmigung des Wasserstoff-Kernnetzes"),
                 "wind": ("BSH", "Wind, gemessen an FINO1 in der Nordsee"), "puglia": ("European Hydrogen Observatory", "EU-Projektseite zu Apulien"), "wear": ("US-Energieministerium", "Ziele für heiße Elektrolyse-Stacks"),
                 "fee": ("Bundesnetzagentur", "Entgelt für das Wasserstoff-Kernnetz: 25 EUR pro kWh/h und Jahr"),
                 "voll": ("ACER, EU-Energieregulierer", "Kosten fehlenden Stroms in Deutschland: 12.240 EUR/MWh"),
                 "load": ("ENTSO-E, europäische Netzbetreiber", "Höchster und niedrigster deutscher Strombedarf 2023"),
                 "cost": ("Dänische Energieagentur", "Kosten für Wind, Sonne und Batterien, über den offenen PyPSA-Datensatz"),
                 "rail": ("Italienisches Verkehrsministerium", "300 Mio. EUR für Wasserstoff auf der Schiene, 2023"),
                 "co2": ("IPCC, Vereinte Nationen", "CO₂ aus Kohle und Gas: 94,6 und 56,1 t/TJ")},
    "h14": "14 Fragen, 14 Modelle", "t14": "Elf Projektseiten gibt es auf Deutsch, die anderen drei auf Englisch.",
    "h5": "Dreizehn neue kleine Modelle", "t5": "Erste Abschätzungen mit wenigen Eingangsdaten, noch ohne Arbeitspapier.",
    "h6": "Sechs echte Projekte, nachgerechnet", "t6": "Diese Projekte gehören anderen Unternehmen. Ich bin nicht daran beteiligt. Die Rechnungen sind von mir, Stand 31. Dezember 2026.",
    "hc": "Prüfen Sie es selbst",
    "checks": ["Fünf Studien sind in Python, MATLAB und GAMS gelöst, und ich vergleiche die Antworten.", "Nach jeder Änderung prüfen automatische Tests auf GitHub den Code.", "Zu zehn Projekten gibt es ein kurzes Arbeitspapier. Ich habe sie eigenständig geschrieben, ohne Peer-Review.", "KI-Werkzeuge helfen mir bei Code und Text. Die Zahlen kommen aus dem gerechneten Code."],
    "report": "Prüfbericht", "contact": "Kontakt", "test": "Modell live testen",
    "note": "Mit KI-Hilfe aus dem Englischen übersetzt. Es gilt die englische Seite.", "prices": "Strompreise",
    "projects": {
        "electrolyzer-day-ahead-market-2025": ("Was ist ein flexibler Elektrolyseur am deutschen Strommarkt wert?", "Die Wasserstoffkosten sinken von 6,24 auf 5,84 EUR/kg, bei den Preisen von 2025."),
        "high-pressure-aem-stack-design": ("Macht hoher Druck im AEM-Stack den Wasserstoff billiger?", "In diesem Modell nicht: 6,40 EUR/kg bei 35 bar, 4,71 bei 1,5 bar."),
        "pem-electrolyzer-model": ("Wie verhält sich ein PEM-Elektrolyseur, von der Zelle bis zur Anlage?", "Zelle, Stack und Anlage über die Zeit in Python und MATLAB, Stunde für Stunde geplant."),
        "offshore-wind-hydrogen-water": ("Kann ein Offshore-Windpark Wasserstoff und das Wasser dafür selbst herstellen?", "Ja, 320 kg in vier Beispielstunden. Entscheidend ist die Größe der Entsalzung, kaum ihr Energiebedarf."),
        "hydrogen-pipeline-vs-onsite-germany": ("Wasserstoff per Pipeline oder vor Ort?", "5,49 gegen 9,40 EUR/kg, nur mit Wind- und Solarstrom."),
        "hydrogen-dri-steel-balance": ("Wie viel Strom steckt in Eisen, das mit Wasserstoff entsteht?", "Etwa 5 kWh pro kg Eisen, wenn 70 % des Wasserstoffs reagieren."),
        "italy-h2-valley-rail-refueling-opt": ("Was kostet Wasserstoff für Züge und Busse an einem Tag?", "771 EUR Betriebskosten für 349 kg, mit erfundenen Daten."),
        "electrolyzer-waste-heat-district-energy": ("Kann die Abwärme eines Elektrolyseurs Wohnungen heizen?", "Im Beispiel senkt eine Wärmepumpe die Betriebskosten um 21 %."),
        "metal-hydride-compressor-screening": ("Kann Abwärme Wasserstoff ohne bewegte Teile verdichten?", "Auf dem Papier von 10 auf 122 bar mit Wärme von 100 °C."),
        "alkaline-electrolysis-plant-balance": ("Bei welcher Last arbeitet eine alkalische Anlage am besten?", "Bei 53 % Last, mit 53,2 kWh/kg einschließlich Heizung."),
        "compressed-hydrogen-bunkering": ("Warum wird ein Wasserstoffbehälter beim Füllen heiß?", "Von 300 auf 385 K bei 350 bar, oder 396 K mit realen Gaseigenschaften."),
        "risk-averse-investment-planner-gams": ("Was kostet es, den schlimmsten Fall zu vermeiden?", "Im Schnitt 3,2 % mehr senkt die Kosten im schlimmsten Fall um 3,7 %."),
        "co2-price-investment-gams": ("Welche Kraftwerke werden gebaut, wenn CO₂ einen Preis bekommt?", "Von 0 auf 80 EUR/t verschwindet die Braunkohle, und die Emissionen sinken um 96 % (eigene Beispieldaten)."),
        "solar-hydrogen-microgrid-sizing": ("Wie groß muss ein Inselnetz mit Solarstrom und Wasserstoff sein?", "31 kW Solarmodule für eine Spitze von 6 kW."),
    },
    "studies": {
        "cavern": ("Salzkaverne für Wasserstoff", "Eine Kaverne für zwei Wochen Bedarf senkt die Stromkosten von 4,75 auf 2,94 EUR/kg, mit einem doppelt so großen Elektrolyseur."),
        "soec": ("Festoxid oder PEM", "Ab etwa 3.300 Stunden pro Jahr hat der heiße Festoxid-Typ die niedrigeren Energiekosten, bei 0,25 % Alterung pro 1000 Stunden."),
        "carrier": ("Wasserstoff in einem flüssigen Träger", "Ohne Abwärme spart er keine Energie: Das Freisetzen braucht 10,0 kWh/kg Wärme, mehr als der ganze Diesel für 300 km."),
        "methanol": ("Methanol aus Wasserstoff", "Ein Puffer für 12 Stunden senkt die Stromkosten von 897 auf 615 EUR pro t Methanol, bei einem Reaktor mit ständiger Volllast."),
        "wind": ("Windstrom ohne Kabel", "Ein Windpark mit 1000 MW und einem Kabel für 700 MW verliert etwa 777 GWh pro Jahr, 16 % seines Stroms."),
        "green-hydrogen-cost-sensitivity": ("Kosten für grünen Wasserstoff", "Im Beispiel kostet Wasserstoff 4,64 EUR/kg: 1,13 für die Anlage, 0,39 für den Betrieb und 3,12 für Strom."),
        "hydrogen-compression-staging": ("Wasserstoff in Stufen verdichten", "Von 30 auf 350 bar braucht die Rechnung 1,64 kWh/kg in einer Stufe und 1,27 in drei Stufen."),
        "battery-vs-hydrogen-storage": ("Batterie oder Wasserstoffspeicher", "Bei 2 Stunden kostet die Batterie 0,78 EUR/kWh und Wasserstoff 2,82. Bei 24 Stunden sind es 0,67 und 0,36."),
        "italy-solar": ("Solarwasserstoff in Mantova", "Im Beispiel sind höchstens 375 t Wasserstoff pro Jahr möglich. Die Betriebsannahmen sind frei gewählt."),
        "italy-rail": ("Wasserstoffzüge in Valcamonica", "Im Beispiel benötigen 14 Züge 304,9 t Wasserstoff pro Jahr. Die Annahmen sind frei gewählt."),
        "italy-bus": ("Wasserstoffbusse in Mantova", "Im Beispiel benötigen sechs Busse 120 kg Wasserstoff pro Tag. Die Annahmen sind frei gewählt."),
        "italy-vessel": ("Wasserstoffschiff als Beispiel", "Im Beispiel benötigt ein Schiff etwa 36,0 kg Wasserstoff pro Tag für den Antrieb."),
        "italy-water": ("Wasser für Elektrolyse in Apulien", "Im Beispiel benötigt die Elektrolyse etwa 147.692 m3 Prozesswasser pro Jahr."),
    },
    "cases": {
        "lingen": ("Lingen und GET H2", "300 MW geteilt durch 5,6 t/h sind etwa 54 kWh pro kg. Mein Modell einer kleinen alkalischen Anlage braucht 53,2."),
        "salcos": ("SALCOS in Salzgitter", "Eisenoxid braucht mindestens 54 kg Wasserstoff pro t Eisen. 9.000 t reichen für etwa 8 % von 2 Mio. t."),
        "core-grid": ("Deutsches Wasserstoff-Kernnetz", "18,9 Mrd. EUR für 9.040 km sind etwa 2,1 Mio. EUR pro km, alte und neue Leitungen zusammen."),
        "wilhelmshaven": ("Ammoniak für Wilhelmshaven", "2,6 Mio. t Ammoniak enthalten etwa 462.000 t Wasserstoff. Die geplanten 350.000 t sind 76 % davon."),
        "puglia": ("Wasserstofftal in Apulien", "250 Mio. m³ sind etwa 22.500 t. Das bedeutet etwa 7.500 Volllaststunden pro Jahr."),
        "lombardy": ("TH2ICINO und H2iseO", "500 t pro Jahr sind etwa 1.370 kg pro Tag. Das erfundene Tal in meinem Modell braucht 349 kg."),
    },
}

IT = {
    "code": "it", "locale": "it_IT", "name": "Italiano",
    "title": "Rajat Kumar: modelli per idrogeno e sistemi elettrici",
    "desc": "62 contenuti su idrogeno ed elettricità: 14 progetti aperti, 15 studi su domande da progetti pubblici, 4 studi sugli idruri metallici, 5 studi sulla Germania, 5 nuovi siti, 13 nuovi piccoli modelli e 6 casi di studio su progetti reali di idrogeno. In breve, con codice, fonti e dati ufficiali.",
    "skip": "Vai al contenuto", "langs": "Lingua", "signs": ["Stretta di mano, un segno di unione", "Stretta di mano", "Faccina felice, un segno di umanità", "Umanità"],
    "h1": "Produrre idrogeno quando l’elettricità costa poco",
    "slides": "Ogni frase qui sopra è un risultato di uno dei miei modelli aperti. La sua pagina mostra dati, codice e limiti.",
    "lead": "Evitando le ore più care, nel mio modello il costo scende da 6,24 a 5,84 EUR/kg. Tutti i prezzi tedeschi dell’elettricità del 2025 sono noti in anticipo.",
    "who": "Rajat Kumar, laurea magistrale in corso in Power Engineering alla BTU Cottbus-Senftenberg. Disponibile per dottorati e lavori nel settore dell’energia da aprile 2027.",
    "full": "Sito completo in inglese", "cv": "CV",
    "map": "Mappa di tutte le 8.760 ore del 2025. I giorni vanno da sinistra a destra, le ore dall’alto in basso. Le ore colorate sono sotto il limite di prezzo.",
    "scroll": "Scorrimento rapido della pagina",
    "scroll_up": "Scorri su di una schermata",
    "scroll_down": "Scorri giù di una schermata",
    "ask": "Voi quando accendereste l’impianto?", "limit": "Prezzo massimo dell’elettricità",
    "say": ["L’impianto funziona per", "ore su 8.760. L’elettricità per 1 kg di idrogeno costa", "L’impianto non funziona mai."],
    "maptext": "Ogni cella è un’ora del 2025. Verde: l’impianto funziona. Arancione: il prezzo è sotto zero. Solo elettricità, con 53,6 kWh per kg, senza impianto, oneri di rete e tasse.",
    "touch": "Tocca la mappa o usa le frecce per esplorare un’ora.",
    "data": "Dati ufficiali", "datatext": "Undici fonti ufficiali o pubbliche usate nei miei modelli, da aprire e confrontare. Questi enti non hanno verificato il mio lavoro.",
    "official": {"prices": ("SMARD.de, Bundesnetzagentur", "Tutti gli 8.760 prezzi tedeschi dell’elettricità del 2025"), "grid": ("Bundesnetzagentur", "Approvazione della rete tedesca dell’idrogeno"),
                 "wind": ("BSH, ente marittimo tedesco", "Vento misurato a FINO1 nel Mare del Nord"), "puglia": ("European Hydrogen Observatory", "Pagina UE sul progetto in Puglia"), "wear": ("Dipartimento dell’Energia USA", "Obiettivi per stack di elettrolisi ad alta temperatura"),
                 "fee": ("Bundesnetzagentur", "Tariffa della rete tedesca dell’idrogeno: 25 EUR per kWh/h all’anno"),
                 "voll": ("ACER, regolatori europei dell’energia", "Costo dell’elettricità mancante in Germania: 12.240 EUR/MWh"),
                 "load": ("ENTSO-E, gestori di rete europei", "Domanda elettrica tedesca massima e minima nel 2023"),
                 "cost": ("Agenzia danese per l’energia", "Costi di eolico, solare e batterie, tramite il dataset aperto PyPSA"),
                 "rail": ("Ministero delle Infrastrutture e dei Trasporti", "300 milioni di EUR per l’idrogeno ferroviario, 2023"),
                 "co2": ("IPCC, Nazioni Unite", "CO₂ da carbone e gas: 94,6 e 56,1 t/TJ")},
    "h14": "14 domande, 14 modelli", "t14": "Undici pagine dei progetti sono in italiano, le altre tre in inglese.",
    "h5": "Tredici nuovi piccoli modelli", "t5": "Prime stime con pochi dati, per ora senza articolo.",
    "h6": "Sei progetti reali, con i miei calcoli", "t6": "Sono progetti di altre aziende, a cui non partecipo. Miei sono solo i calcoli, aggiornati al 31 dicembre 2026.",
    "hc": "Verificate voi stessi",
    "checks": ["Cinque studi sono risolti in Python, MATLAB e GAMS, e confronto i risultati.", "Dopo ogni modifica partono test automatici su GitHub.", "Per dieci progetti c’è un breve articolo di lavoro, scritto in autonomia, senza revisione paritaria.", "Strumenti di IA mi aiutano con codice e testi. I numeri vengono dal codice eseguito."],
    "report": "Rapporto di verifica", "contact": "Contatti", "test": "Provate il modello dal vivo",
    "note": "Tradotto dall’inglese con l’aiuto dell’IA. Fa fede la pagina inglese.", "prices": "Prezzi dell’elettricità",
    "projects": {
        "electrolyzer-day-ahead-market-2025": ("Quanto vale un elettrolizzatore flessibile sul mercato elettrico tedesco?", "Il costo dell’idrogeno scende da 6,24 a 5,84 EUR/kg con i prezzi del 2025."),
        "high-pressure-aem-stack-design": ("L’alta pressione in uno stack AEM rende l’idrogeno più economico?", "Non in questo modello: 6,40 EUR/kg a 35 bar, 4,71 a 1,5 bar."),
        "pem-electrolyzer-model": ("Come si comporta un elettrolizzatore PEM, dalla cella all’impianto?", "Cella, stack e impianto nel tempo in Python e MATLAB, pianificati ora per ora."),
        "offshore-wind-hydrogen-water": ("Un parco eolico in mare può produrre idrogeno e l’acqua necessaria?", "Sì, 320 kg in quattro ore di esempio. Conta quanto è grande il dissalatore, molto meno l’energia che consuma."),
        "hydrogen-pipeline-vs-onsite-germany": ("Idrogeno via gasdotto o prodotto sul posto in Germania?", "5,49 contro 9,40 EUR/kg, solo con elettricità eolica e solare."),
        "hydrogen-dri-steel-balance": ("Quanta elettricità serve per produrre ferro con l’idrogeno?", "Circa 5 kWh per kg di ferro, se reagisce il 70 % dell’idrogeno."),
        "italy-h2-valley-rail-refueling-opt": ("Quanto costa un giorno di idrogeno per treni e autobus?", "771 EUR di costi operativi per 349 kg, con dati inventati."),
        "electrolyzer-waste-heat-district-energy": ("Il calore di scarto di un elettrolizzatore può scaldare le case?", "Nell’esempio una pompa di calore riduce i costi operativi del 21 %."),
        "metal-hydride-compressor-screening": ("Il calore di scarto può comprimere idrogeno senza parti in movimento?", "Sulla carta da 10 a 122 bar con calore a 100 °C."),
        "alkaline-electrolysis-plant-balance": ("A quale carico lavora meglio un impianto alcalino?", "Al 53 % del carico, con 53,2 kWh/kg incluso il riscaldatore."),
        "compressed-hydrogen-bunkering": ("Perché un serbatoio di idrogeno si scalda durante il riempimento?", "Da 300 a 385 K a 350 bar, oppure 396 K con le proprietà del gas reale."),
        "risk-averse-investment-planner-gams": ("Quanto costa evitare il caso peggiore?", "Il 3,2 % in più in media riduce il costo del caso peggiore del 3,7 %."),
        "co2-price-investment-gams": ("Quali centrali si costruiscono quando la CO₂ ha un prezzo?", "Da 0 a 80 EUR/t la lignite scompare e le emissioni calano del 96 % (dati di esempio miei)."),
        "solar-hydrogen-microgrid-sizing": ("Quanto deve essere grande una rete isolata con sole e idrogeno?", "31 kW di pannelli solari per un picco di 6 kW."),
    },
    "studies": {
        "cavern": ("Caverna salina per idrogeno", "Una caverna per due settimane di consumo riduce il costo dell’elettricità da 4,75 a 2,94 EUR/kg, con un elettrolizzatore grande il doppio."),
        "soec": ("Ossidi solidi o PEM", "Da circa 3.300 ore all’anno il tipo caldo a ossidi solidi ha costi energetici più bassi, con lo 0,25 % di usura ogni 1000 ore."),
        "carrier": ("Idrogeno in un vettore liquido", "Senza calore di scarto non fa risparmiare energia: liberare l’idrogeno richiede 10,0 kWh/kg di calore, più di tutto il gasolio per 300 km."),
        "methanol": ("Metanolo da idrogeno", "Un accumulo di 12 ore riduce il costo dell’elettricità da 897 a 615 EUR per t di metanolo, con un reattore sempre a pieno carico."),
        "wind": ("Energia eolica senza cavo", "Un parco eolico da 1000 MW con un cavo da 700 MW perde circa 777 GWh all’anno, il 16 % della sua energia."),
        "green-hydrogen-cost-sensitivity": ("Costo dell’idrogeno verde", "Nell’esempio il costo è 4,64 EUR/kg: 1,13 per l’impianto, 0,39 per l’esercizio e 3,12 per l’elettricità."),
        "hydrogen-compression-staging": ("Compressione dell’idrogeno a stadi", "Da 30 a 350 bar servono 1,64 kWh/kg con uno stadio e 1,27 con tre."),
        "battery-vs-hydrogen-storage": ("Batteria o accumulo a idrogeno", "A 2 ore la batteria costa 0,78 EUR/kWh e l’idrogeno 2,82. A 24 ore i valori sono 0,67 e 0,36."),
        "italy-solar": ("Idrogeno solare a Mantova", "Nell’esempio sono possibili al massimo 375 t di idrogeno all’anno. Le ipotesi operative sono illustrative."),
        "italy-rail": ("Treni a idrogeno in Valcamonica", "Nell’esempio 14 treni richiedono 304,9 t di idrogeno all’anno. Le ipotesi sono illustrative."),
        "italy-bus": ("Autobus a idrogeno a Mantova", "Nell’esempio sei autobus richiedono 120 kg di idrogeno al giorno. Le ipotesi sono illustrative."),
        "italy-vessel": ("Esempio di nave a idrogeno", "Nell’esempio una nave richiede circa 36,0 kg di idrogeno al giorno per la propulsione."),
        "italy-water": ("Acqua per l’elettrolisi in Puglia", "Nell’esempio l’elettrolisi richiede circa 147.692 m3 di acqua di processo all’anno."),
    },
    "cases": {
        "lingen": ("Lingen e GET H2", "300 MW divisi per 5,6 t/h sono circa 54 kWh per kg. Il mio modello di un piccolo impianto alcalino richiede 53,2."),
        "salcos": ("SALCOS a Salzgitter", "L’ossido di ferro richiede almeno 54 kg di idrogeno per t di ferro. 9.000 t bastano per circa l’8 % di 2 milioni di t."),
        "core-grid": ("Rete tedesca dell’idrogeno", "18,9 miliardi di EUR per 9.040 km sono circa 2,1 milioni di EUR per km, tra condotte vecchie e nuove."),
        "wilhelmshaven": ("Ammoniaca per Wilhelmshaven", "2,6 milioni di t di ammoniaca contengono circa 462.000 t di idrogeno. Le 350.000 t previste sono il 76 %."),
        "puglia": ("Puglia Green Hydrogen Valley", "250 milioni di m³ sono circa 22.500 t. Significa circa 7.500 ore a pieno carico all’anno."),
        "lombardy": ("TH2ICINO e H2iseO", "500 t all’anno sono circa 1.370 kg al giorno. La valle inventata nel mio modello ne usa 349."),
    },
}
LANGUAGES = [DE, IT, PA]
SIGN_WORDS = ["Handshake, a sign for unity and strength", "Handshake", "Happy face, a sign for humanity", "Humanity"]


def alternates():
    """Tells search engines which page is which language."""
    return "".join(f'<link rel="alternate" hreflang="{c}" href="{URL}{p}">' for c, p in (("en", ""), ("de", "de/"), ("it", "it/"), ("pa", "pa/"), ("x-default", "")))


def signs(page, words=None):
    """The two signs next to the name, taken from the main page so that they are drawn only once."""
    drawing = page[page.index('<svg class="unity"'):page.index('</svg>', page.index('<svg class="ring"')) + 6]
    for old, new in zip(SIGN_WORDS, words or SIGN_WORDS):
        drawing = drawing.replace(f'"{old}"', f'"{new}"').replace(f"<title>{old}</title>", f"<title>{new}</title>")
    return drawing


EXTRA = {
    "en": ("Hydrogen: see the projects", "Power: see the skills"),
    "de": ("Wasserstoff: zu den Projekten", "Strom: zu den Fähigkeiten"),
    "it": ("Idrogeno: vai ai progetti", "Elettricità: vai alle competenze"),
    "pa": ("ਹਾਈਡ੍ਰੋਜਨ: ਪ੍ਰੋਜੈਕਟ ਵੇਖੋ", "ਬਿਜਲੀ: ਹੁਨਰ ਵੇਖੋ"),
}
DROP = "M12 3c3.5 4.6 6 7.4 6 10.5a6 6 0 0 1-12 0C6 10.4 8.5 7.6 12 3z"
BOLT = "M13 2 5 13.5h6L10 22l9-12h-6z"


HOME = {"en": "Home", "de": "Start", "it": "Home", "pa": "ਮੁੱਖ ਪੰਨਾ"}
HOUSE = "M4 11.5 12 4.500l8 7M6 10v9.500h4.500V14h3v5.500H18V10"


def extra_signs(code, base):
    """A link to the home page in the same language and two signs, a drop for hydrogen and a bolt for power, to the projects and the skills."""
    out = (f'<a class="hm" href="{base}{"" if code == "en" else code + "/"}"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" '
           f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{HOUSE}"/></svg>{HOME[code]}</a>')
    for (label, path), to, cls in zip(zip(EXTRA[code], (DROP, BOLT)), ("#work", "#skills"), ("hyd", "pwr")):
        out += (f'<a class="sgn {cls}" href="{base}{to}" aria-label="{html.escape(label)}" title="{html.escape(label)}"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" '
                f'stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{path}"/></svg></a>')
    return out


FLAGS = {
    "en": '<path fill="#012169" d="M0 0h60v40H0z"/><path stroke="#fff" stroke-width="8" d="m0 0 60 40M60 0 0 40"/><path stroke="#C8102E" stroke-width="3.5" d="m0 0 60 40M60 0 0 40"/><path stroke="#fff" stroke-width="13" d="M30 0v40M0 20h60"/><path stroke="#C8102E" stroke-width="8" d="M30 0v40M0 20h60"/>',
    "de": '<path d="M0 0h60v14H0z"/><path fill="#D00" d="M0 13.300h60v13.400H0z"/><path fill="#FFCE00" d="M0 26.700h60V40H0z"/>',
    "it": '<path fill="#009246" d="M0 0h20v40H0z"/><path fill="#fff" d="M20 0h20v40H20z"/><path fill="#CE2B37" d="M40 0h20v40H40z"/>',
    "pa": '<path fill="#FF9933" d="M0 0h60v13.400H0z"/><path fill="#fff" d="M0 13.300h60v13.400H0z"/><path fill="#138808" d="M0 26.700h60V40H0z"/><circle cx="30" cy="20" r="5" fill="none" stroke="#000080" stroke-width="1.400"/><path stroke="#000080" stroke-width=".8" d="M30 15v10M25 20h10m-8.500-3.500 7 7m0-7-7 7"/>',
}
FLAG_CSS = "<style>.fl{flex:none;display:inline-block;width:21px;height:14px;border-radius:2.5px;box-shadow:0 0 0 1px rgba(15,23,42,.22);vertical-align:-2px}[hreflang]>.fl{margin-right:7px}.drop.langs .fl,.bar .fl{margin:0}@media(max-width:720px){.bar nav a{gap:5px!important;padding:0 2px!important;font-size:14px!important}.bar nav .fl{width:18px;height:12px}}header.w strong{white-space:nowrap}@media(max-width:600px){header.w .sgn{display:none}header.w .lang a{padding:0 5px!important;font-size:14.5px!important}header.w .lang .fl{width:18px;height:12px;margin-right:5px}}@media(max-width:374px){header.w strong .unity,header.w strong .ring{display:none}}</style>"


def flag(code):
    """A small drawn flag. Flag emojis do not show on Windows. The name of the language stands next to it, so it is hidden from screen readers."""
    return f'<svg class="fl" viewBox="0 0 60 40" preserveAspectRatio="none" aria-hidden="true" focusable="false">{FLAGS[code]}</svg>'


def flags(page):
    """Puts a flag before the name in every link that changes the language."""
    page = re.sub(r'(<a [^>]*hreflang="(en|de|it|pa)"[^>]*>)(?=(?:English|Deutsch|Italiano|ਪੰਜਾਬੀ)</a>)', lambda m: m[1] + flag(m[2]), page)
    return page.replace("</head>", FLAG_CSS + "</head>", 1) if 'class="fl"' in page else page


def switch(current, base=""):
    items = (("en", "English", base or "./"), ("de", "Deutsch", base + "de/"), ("it", "Italiano", base + "it/"), ("pa", "ਪੰਜਾਬੀ", base + "pa/"))
    return "".join(f'<a href="{url}" lang="{c}" hreflang="{c}"{" aria-current=page" if c == current else ""}>{name}</a>' for c, name, url in items)


def official_links(words):
    return "".join(f'<li><a href="{url}"><b>{html.escape(words[k][0])}</b><span>{html.escape(words[k][1])}</span></a></li>' for k, url in OFFICIAL)


def short_page(t, shell, main, projects, prices, contacts, entries):
    esc = html.escape
    def row(url, a, b):
        words = f"<b>{esc(a)}</b><span>{esc(b)}</span>"
        # the Punjabi page links only to pages that are also in Punjabi
        if t["code"] == "pa" and not url.endswith("/pa/"):
            return f"<li>{words}</li>"
        test = f'<a class="tm" href="{url}#{"dispatch" if "italy-h2" in url else "try"}">{esc(t["test"])}</a>' if url.endswith(f"/{t['code']}/") and url.startswith("https") else ""
        return f'<li><a href="{url}">{words}</a>{test}</li>'
    fill = {
        "CODE": t["code"], "LOCALE": t["locale"], "ALT": alternates(), "SWITCH": switch(t["code"], "../"), "OFFICIAL": official_links(t["official"]),
        "TOPICS": topics.counters(entries, t["code"]), "TOPICSUM": topics.total(entries, t["code"]), "TOPICLISTS": topic_lists(entries, t["code"]), "T_TOPIC": topics.W[t["code"]]["topic"],
        "P14": "".join(row(f"{URL.rsplit('/', 2)[0]}/{p[3]}/{t['code']}/" if p[4] else GIT + p[3], *t["projects"][p[3]]) for p in projects),
        "S5": "".join(row(f"../#study-{k}", *v) for k, v in t["studies"].items()), "C6": "".join(row(f"../#case-{k}", *v) for k, v in t["cases"].items()),
        "CHECKS": "".join(f"<li>{esc(x)}</li>" for x in t["checks"]), "CONTACTS": "".join(f'<a href="{url}">{name}</a>' for name, url in contacts),
        "PRICES": json.dumps(prices, separators=(",", ":")), "SAY": json.dumps(t["say"], ensure_ascii=False), "GIT": GIT, "URL": URL, "SIGNS": signs(main, t["signs"]) + extra_signs(t["code"], "../"), "ICON": ICON,
        "BATCH": companies.overview(t["code"], "../") + companies2.overview(t["code"], "../") + companies3.overview(t["code"], "../") + thermo.overview(t["code"], "../") + germany.overview(t["code"], "../") + batch.overview(t["code"], "../"), "STEPS": "".join(f"<li><b>{esc(a)}</b>{esc(b)}</li>" for a, b in t.get("steps", [])),
    }
    for k, v in t.items():
        if isinstance(v, str):
            fill.setdefault("T_" + k.upper(), esc(v))
    for k in sorted(fill, key=len, reverse=True):
        shell = shell.replace("@" + k + "@", fill[k])
    return shell.replace(" %", "\u00a0%")


def topic_lists(entries, code):
    """One folded list per topic. The counters above open them."""
    return "".join(f'<details class="tl" id="topic-{key}"><summary><b>{n}</b><span>{html.escape(name)}<small>{html.escape(text)}</small></span></summary><ul>{items}</ul></details>' for key, name, text, items, n in topics.groups(entries, code))


def readme(t, projects, entries):
    """The same short version for GitHub."""
    n, words = topics.count(entries), topics.W[t["code"]]
    by_topic = f"**{words['topic']}:** " + " · ".join(f"[{words[k][0]} {n[k]}]({URL}{t['code']}/#topic-{k})" for k in (*topics.ORDER, "italy")) + f"<br>\n{topics.total(entries, t['code'])}\n\n"
    link = lambda p: f"{URL.rsplit('/', 2)[0]}/{p[3]}/{t['code']}/" if p[4] else GIT + p[3]
    part = lambda a, b, rows: f"## {a}\n\n{b}\n\n" + "\n".join(rows) + "\n\n"
    return (f"# {t['title']}\n\n[English](README.md) · [Deutsch](README.de.md) · [Italiano](README.it.md) · [ਪੰਜਾਬੀ](README.pa.md)\n\n{t['who']}\n\n**{t['lead']}**\n\n[Website]({URL}{t['code']}/) · [{t['full']}]({URL}) · [{t['cv']}]({URL}cv/{t['code']}/)\n\n" + by_topic
            + part(t["data"], t["datatext"], [f"- [{t['official'][k][0]}]({u}): {t['official'][k][1]}" for k, u in OFFICIAL])
            + part(t["h14"], t["t14"], [f"- [{t['projects'][p[3]][0]}]({link(p)}) {t['projects'][p[3]][1]}" for p in projects])
            + part(t["h5"], t["t5"], [f"- [{a}]({URL}#study-{k}): {b}" for k, (a, b) in t["studies"].items()])
            + part(t["h6"], t["t6"], [f"- [{a}]({URL}#case-{k}): {b}" for k, (a, b) in t["cases"].items()])
            + companies.readme_section(t["code"]) + companies2.readme_section(t["code"]) + companies3.readme_section(t["code"]) + thermo.readme_section(t["code"]) + germany.readme_section(t["code"]) + batch.readme_section(t["code"])
            + f"## {t['hc']}\n\n" + "\n".join(f"- {x}" for x in t["checks"]) + f"\n- [{t['report']}](CHECKS.md)\n\n{t['note']}\n\n{t['prices']}: Bundesnetzagentur, SMARD.de, CC BY 4.0. Code: MIT.\n")
