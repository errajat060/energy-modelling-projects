"""TC-01 to TC-04: four studies on metal hydrides, in English, German, Italian and Punjabi.

Every calculated number on the page is read from studies/tc01-tc04/data/results.json and checks.json.
The two measured values of TC-04 come from the papers in the list of sources.
"""
import json
from pathlib import Path

from studyset import Studies

DATA = Path(__file__).parent.parent / "studies" / "tc01-tc04" / "data"
R = json.loads((DATA / "results.json").read_text(encoding="utf-8"))
CHECKS = json.loads((DATA / "checks.json").read_text(encoding="utf-8"))
IDS = ["TC-01", "TC-02", "TC-03", "TC-04"]
MEASURED = {"Park 2002": 1.8, "Jana 2024": 0.95}   # cooling per electricity, doi:10.1016/S0360-3199(01)00187-2 and doi:10.1016/j.ijhydene.2023.07.007
SOURCES = tuple("https://doi.org/" + d for d in ("10.3389/fenrg.2021.616115", "10.3389/fmech.2026.1961950", "10.3390/ma19071308", "10.1016/j.icheatmasstransfer.2025.109972", "10.1016/S0360-3199(02)00057-5",
                                                  "10.1016/j.jallcom.2015.05.253", "10.1016/S0360-3199(01)00187-2", "10.1016/j.ijhydene.2023.07.007"))
EVIDENCE = {"TC-01": "law", "TC-02": "law", "TC-03": "law", "TC-04": "ldaw"}
mix, slow, c100, tank, cool = R["TC-01"]["mix"], R["TC-01"]["slow"], R["TC-02"]["hot100"], R["TC-03"]["tank"], R["TC-04"]
N = {
    "r10": (mix["0.5|10"]["recovery"] * 100, 0), "r20": (mix["0.5|20"]["recovery"] * 100, 0), "r80": (mix["0.8|20"]["recovery"] * 100, 0), "raw": (mix["0.5|20"]["purity_raw"] * 100, 1), "pure": (99.97, 2),
    "s1": (slow["1"]["t"] / 60, 0), "s2": (slow["0.1"]["t"] / 60, 0),
    "c12": (c100["12"]["cycle"] / 60, 0), "c18": (c100["18"]["cycle"] / 60, 0), "q": (c100["16"]["heat"], 1), "m12": (c100["12"]["rate"], 1), "m18": (c100["18"]["rate"], 1),
    "ch": (tank["plain|10"]["charge"] / 60, 0), "re": (tank["plain|10"]["release"] / 60, 0), "gr": (tank["graphite|10"]["release"] / 60, 0), "air": (tank["air|10"]["release"] / 3600, 0), "hot": (R["TC-03"]["stop_charge"], 0), "cold": (R["TC-03"]["stop_release"], 0),
    "k35": (cool["15|35"]["TiFe"]["cop"], 1), "k45": (cool["15|45"]["TiFe"]["cop"], 1), "mp": (MEASURED["Park 2002"], 1), "mj": (MEASURED["Jana 2024"], 2),
}

T = {
    "en": {
        "h": "Four studies on metal hydrides", "title": "TC-01 to TC-04: four studies on metal hydrides",
        "intro": "Some metals soak up hydrogen when they are cold and give it back when they are warm. Four small models show what that can do: clean hydrogen, compress it, store it and make cold.",
        "desc": "Four small models of metal hydride systems: hydrogen purification, compression with heat, a tank at ambient temperature and cooling with a hydrogen compressor.",
        "ev": {"l": "Material values from papers", "d": "Compared with published measurements", "a": "Assumptions stated", "w": "Working paper, not peer reviewed"},
        "TC-01": ("Cleaning hydrogen from N₂ and CO₂", "The metal takes up hydrogen and leaves the other gas outside. How much hydrogen can be recovered at {pure} % purity?",
                  "From a gas that is half hydrogen, the bed recovers {r10} % at 10 bar and {r20} % at 20 bar. Without flushing, the gas left in the pores limits the purity to {raw} %.", "Hydrogen recovered from a 50/50 mixture, by feed pressure",
                  "Nitrogen is treated as inert. CO₂ is not: it can slow the uptake and lower the capacity of the metal. If the reaction were ten times slower, charging would take {s2} instead of {s1} minutes. The factor of ten is assumed. The model leaves out gas that blocks the way inside the bed, and damage over many cycles."),
        "TC-02": ("Compressing hydrogen with heat", "LaNi₅ is filled with cold hydrogen at 5 bar and heated to 100 °C. How long does one cycle take?",
                  "Delivering at 12 bar takes {c12} minutes per cycle, at 18 bar {c18} minutes. Each kilogram needs about {q} kWh of heat in both cases.", "Minutes per cycle by delivery pressure",
                  "A layer of 10 mm, cooled and heated by water, filled between 10 and 90 %. At 12 bar, 100 kg of alloy deliver {m12} kg per hour, at 18 bar {m18} kg. Tubes and vessel are left out, so a real machine needs more heat and time."),
        "TC-03": ("A tank that works at room temperature", "The tank is charged at 10 bar and emptied at 1 bar, both at 20 °C. Is a heater needed?",
                  "No heater is needed, but emptying is slow. With water, a 10 mm layer charges in {ch} minutes and empties in {re}. Pressed with graphite it empties in {gr} minutes, and with plain air it takes about {air} hours.", "Minutes to fill or empty 90 % of a 10 mm layer with water",
                  "When charging, the metal can warm up to {hot} °C, far above the water. When emptying, it can only cool to {cold} °C, so just 8 degrees drive the heat in. Assumed heat transfer: 1,000 W/m²K for water and 20 W/m²K for air. The tank is a flat layer without fins."),
        "TC-04": ("Making cold with a hydrogen compressor", "Hydrogen leaves one bed, which gets cold. A compressor pushes it into a second bed outside. How much cooling does one kWh of electricity give?",
                  "On paper about {k35} kWh of cooling at 35 °C outside and {k45} kWh at 45 °C. Published experiments reached {mp} and {mj}, so real systems still lose much on the way.", "Cooling per electricity (COP)",
                  "Alloy TiFe, room at 15 °C, 5 degrees difference at each bed, compressor efficiency 55 %. Fans, pumps and pressure losses are left out. The measured systems had other alloys and conditions. I did not build or test a system."),
        "b3": ["charge", "empty", "empty, graphite"], "b4": ["calculated, 35 °C", "calculated, 45 °C", "measured, Park 2002", "measured, Jana 2024"],
        "lim": "What is assumed", "chk": "How it was checked", "chkT": "{n} comparisons, {ok} passed, {bad} failed. The models were written a second time for GNU Octave and GAMS, the gas values were compared with CoolProp, and the energy balance was checked. COMSOL has not been run: the input values and steps for it are in the repository, and it is not counted as passed. There are no own lab measurements.",
        "cols": ["Program", "Comparisons", "Passed"], "lic": "Licence and data", "licT": "My code and text: MIT licence. The material values belong to the cited papers. I have no link to their authors.",
        "src": "Code and data on GitHub", "open": "Open the four studies", "fig": "All four results in one picture", "sources": "Sources",
        "s": ["Alloy data: Modi and Aguey-Zinsou (2021)", "Reaction speed: Ranjith and Satheesh (2026)", "Density and heat capacity: Wu et al. (2026)", "Heat conduction and porosity: Wang et al. (2026)", "Graphite compacts: Rodriguez Sanchez et al. (2003)", "Effect of CO₂: Hanada et al. (2015)", "Measured cooling: Park et al. (2002)", "Measured cooling: Jana and Muthukumar (2024)"],
    },
    "de": {
        "h": "Vier Studien zu Metallhydriden", "title": "TC-01 bis TC-04: vier Studien zu Metallhydriden",
        "intro": "Manche Metalle nehmen kalt Wasserstoff auf und geben ihn warm wieder ab. Vier kleine Modelle zeigen, was damit möglich ist: Wasserstoff reinigen, verdichten, speichern und Kälte erzeugen.",
        "desc": "Vier kleine Modelle zu Metallhydriden: Reinigung von Wasserstoff, Verdichtung mit Wärme, ein Tank bei Umgebungstemperatur und Kühlung mit einem Wasserstoffverdichter.",
        "ev": {"l": "Stoffwerte aus Fachartikeln", "d": "Mit veröffentlichten Messungen verglichen", "a": "Annahmen genannt", "w": "Arbeitspapier, nicht begutachtet"},
        "TC-01": ("Wasserstoff von N₂ und CO₂ trennen", "Das Metall nimmt den Wasserstoff auf, das andere Gas bleibt draußen. Wie viel Wasserstoff lässt sich mit {pure} % Reinheit gewinnen?",
                  "Aus einem Gas, das zur Hälfte aus Wasserstoff besteht, gewinnt das Bett bei 10 bar {r10} % und bei 20 bar {r20} % des Wasserstoffs. Ohne Spülen begrenzt das Restgas in den Poren die Reinheit auf {raw} %.", "Gewonnener Wasserstoff aus einer 50/50-Mischung nach Eingangsdruck",
                  "Stickstoff gilt im Modell als träge. CO₂ ist es nicht: Es kann die Aufnahme bremsen und die Kapazität des Metalls senken. Wäre die Reaktion zehnmal langsamer, würde das Beladen {s2} statt {s1} Minuten dauern. Der Faktor zehn ist angenommen. Nicht enthalten sind Fremdgas, das im Bett den Weg versperrt, und Schäden über viele Zyklen."),
        "TC-02": ("Wasserstoff mit Wärme verdichten", "LaNi₅ wird kalt mit Wasserstoff bei 5 bar gefüllt und dann auf 100 °C erwärmt. Wie lange dauert ein Zyklus?",
                  "Bei 12 bar Lieferdruck dauert ein Zyklus {c12} Minuten, bei 18 bar {c18} Minuten. Jedes Kilogramm braucht in beiden Fällen etwa {q} kWh Wärme.", "Minuten pro Zyklus nach Lieferdruck",
                  "Eine Schicht von 10 mm, mit Wasser gekühlt und beheizt, gefüllt zwischen 10 und 90 %. Bei 12 bar liefern 100 kg Legierung {m12} kg pro Stunde, bei 18 bar {m18} kg. Rohre und Behälter fehlen, eine echte Maschine braucht also mehr Wärme und Zeit."),
        "TC-03": ("Ein Tank für Raumtemperatur", "Der Tank wird bei 10 bar gefüllt und bei 1 bar geleert, beides bei 20 °C. Braucht er eine Heizung?",
                  "Eine Heizung ist nicht nötig, aber das Leeren dauert. Mit Wasser ist eine 10 mm dicke Schicht in {ch} Minuten voll und in {re} Minuten leer. Mit Graphit verpresst ist sie in {gr} Minuten leer, mit bloßer Luft dauert es etwa {air} Stunden.", "Minuten, um 90 % einer 10-mm-Schicht mit Wasser zu füllen oder zu leeren",
                  "Beim Füllen kann das Metall bis {hot} °C warm werden, also viel wärmer als das Wasser. Beim Leeren kühlt es höchstens auf {cold} °C ab, deshalb treiben nur 8 Grad die Wärme hinein. Angenommener Wärmeübergang: 1.000 W/m²K für Wasser und 20 W/m²K für Luft. Der Tank ist eine ebene Schicht ohne Rippen."),
        "TC-04": ("Kälte mit einem Wasserstoffverdichter", "Wasserstoff verlässt ein Bett, das dabei kalt wird. Ein Verdichter drückt ihn in ein zweites Bett im Freien. Wie viel Kälte bringt eine kWh Strom?",
                  "Rechnerisch etwa {k35} kWh Kälte bei 35 °C Außentemperatur und {k45} kWh bei 45 °C. Veröffentlichte Versuche erreichten {mp} und {mj}. Echte Anlagen verlieren unterwegs also noch viel.", "Kälte pro Strom (COP)",
                  "Legierung TiFe, Raum mit 15 °C, 5 Grad Unterschied an jedem Bett, Wirkungsgrad des Verdichters 55 %. Ventilatoren, Pumpen und Druckverluste fehlen. Die gemessenen Anlagen hatten andere Legierungen und Bedingungen. Ich habe keine Anlage gebaut oder getestet."),
        "b3": ["füllen", "leeren", "leeren, Graphit"], "b4": ["berechnet, 35 °C", "berechnet, 45 °C", "gemessen, Park 2002", "gemessen, Jana 2024"],
        "lim": "Was angenommen ist", "chk": "Wie geprüft wurde", "chkT": "{n} Vergleiche, {ok} bestanden, {bad} nicht bestanden. Die Modelle wurden für GNU Octave und GAMS ein zweites Mal geschrieben, die Gaswerte mit CoolProp verglichen und die Energiebilanz geprüft. COMSOL ist noch nicht gelaufen: Eingabewerte und Schritte dafür liegen im Repository, als bestanden zählt es nicht. Eigene Labormessungen gibt es nicht.",
        "cols": ["Programm", "Vergleiche", "Bestanden"], "lic": "Lizenz und Daten", "licT": "Mein Code und Text: MIT-Lizenz. Die Stoffwerte stammen aus den genannten Artikeln. Ich stehe mit den Autoren in keiner Verbindung.",
        "src": "Code und Daten auf GitHub", "open": "Die vier Studien öffnen", "fig": "Alle vier Ergebnisse in einem Bild (Englisch)", "sources": "Quellen",
        "s": ["Legierungsdaten: Modi und Aguey-Zinsou (2021)", "Reaktionsgeschwindigkeit: Ranjith und Satheesh (2026)", "Dichte und Wärmekapazität: Wu et al. (2026)", "Wärmeleitung und Porosität: Wang et al. (2026)", "Presslinge mit Graphit: Rodriguez Sanchez et al. (2003)", "Wirkung von CO₂: Hanada et al. (2015)", "Gemessene Kühlung: Park et al. (2002)", "Gemessene Kühlung: Jana und Muthukumar (2024)"],
    },
    "it": {
        "h": "Quattro studi sugli idruri metallici", "title": "Da TC-01 a TC-04: quattro studi sugli idruri metallici",
        "intro": "Alcuni metalli assorbono idrogeno da freddi e lo restituiscono da caldi. Quattro piccoli modelli mostrano a che cosa serve: purificare l'idrogeno, comprimerlo, accumularlo e produrre freddo.",
        "desc": "Quattro piccoli modelli di sistemi a idruri metallici: purificazione dell'idrogeno, compressione con il calore, un serbatoio a temperatura ambiente e raffrescamento con un compressore a idrogeno.",
        "ev": {"l": "Valori dei materiali da articoli", "d": "Confronto con misure pubblicate", "a": "Ipotesi dichiarate", "w": "Articolo di lavoro, non sottoposto a revisione"},
        "TC-01": ("Separare l'idrogeno da N₂ e CO₂", "Il metallo assorbe l'idrogeno e lascia fuori l'altro gas. Quanto idrogeno si recupera con una purezza del {pure} %?",
                  "Da un gas composto per metà da idrogeno, il letto recupera il {r10} % a 10 bar e il {r20} % a 20 bar. Senza lavaggio, il gas rimasto nei pori limita la purezza al {raw} %.", "Idrogeno recuperato da una miscela 50/50, per pressione di ingresso",
                  "L'azoto è considerato inerte. La CO₂ no: può rallentare l'assorbimento e ridurre la capacità del metallo. Se la reazione fosse dieci volte più lenta, il caricamento durerebbe {s2} minuti invece di {s1}. Il fattore dieci è un'ipotesi. Il modello non considera il gas estraneo che ostacola il passaggio nel letto né i danni dopo molti cicli."),
        "TC-02": ("Comprimere l'idrogeno con il calore", "Il LaNi₅ viene riempito a freddo con idrogeno a 5 bar e poi scaldato a 100 °C. Quanto dura un ciclo?",
                  "Con una consegna a 12 bar un ciclo dura {c12} minuti, a 18 bar {c18} minuti. In entrambi i casi ogni chilogrammo richiede circa {q} kWh di calore.", "Minuti per ciclo, per pressione di consegna",
                  "Uno strato di 10 mm, raffreddato e scaldato con acqua, riempito tra il 10 e il 90 %. A 12 bar 100 kg di lega forniscono {m12} kg all'ora, a 18 bar {m18} kg. Tubi e recipiente non sono inclusi, quindi una macchina reale richiede più calore e più tempo."),
        "TC-03": ("Un serbatoio a temperatura ambiente", "Il serbatoio si carica a 10 bar e si svuota a 1 bar, sempre a 20 °C. Serve un riscaldatore?",
                  "Il riscaldatore non serve, ma lo svuotamento è lento. Con l'acqua, uno strato di 10 mm si riempie in {ch} minuti e si svuota in {re}. Pressato con grafite si svuota in {gr} minuti, con la sola aria servono circa {air} ore.", "Minuti per riempire o svuotare il 90 % di uno strato di 10 mm con acqua",
                  "Durante il riempimento il metallo può arrivare a {hot} °C, molto più dell'acqua. Durante lo svuotamento scende al massimo a {cold} °C, quindi solo 8 gradi spingono il calore all'interno. Scambio termico ipotizzato: 1.000 W/m²K per l'acqua e 20 W/m²K per l'aria. Il serbatoio è uno strato piano senza alette."),
        "TC-04": ("Produrre freddo con un compressore a idrogeno", "L'idrogeno lascia un letto, che si raffredda. Un compressore lo spinge in un secondo letto all'esterno. Quanto freddo dà un kWh di elettricità?",
                  "Sulla carta circa {k35} kWh di freddo con 35 °C all'esterno e {k45} kWh con 45 °C. Gli esperimenti pubblicati hanno raggiunto {mp} e {mj}: i sistemi reali perdono ancora molto.", "Freddo per elettricità (COP)",
                  "Lega TiFe, locale a 15 °C, 5 gradi di differenza su ogni letto, rendimento del compressore 55 %. Ventilatori, pompe e perdite di pressione non sono inclusi. I sistemi misurati avevano altre leghe e condizioni. Non ho costruito né provato un impianto."),
        "b3": ["riempire", "svuotare", "svuotare, grafite"], "b4": ["calcolato, 35 °C", "calcolato, 45 °C", "misurato, Park 2002", "misurato, Jana 2024"],
        "lim": "Che cosa è ipotizzato", "chk": "Come è stato verificato", "chkT": "{n} confronti, {ok} superati, {bad} non superati. I modelli sono stati scritti una seconda volta per GNU Octave e GAMS, i valori dei gas sono stati confrontati con CoolProp e il bilancio energetico è stato verificato. COMSOL non è stato eseguito: i dati di ingresso e i passaggi sono nel repository e non conta come superato. Non ci sono misure di laboratorio proprie.",
        "cols": ["Programma", "Confronti", "Superati"], "lic": "Licenza e dati", "licT": "Il mio codice e il mio testo: licenza MIT. I valori dei materiali provengono dagli articoli citati. Non ho legami con gli autori.",
        "src": "Codice e dati su GitHub", "open": "Apri i quattro studi", "fig": "Tutti e quattro i risultati in un'immagine (in inglese)", "sources": "Fonti",
        "s": ["Dati delle leghe: Modi e Aguey-Zinsou (2021)", "Velocità di reazione: Ranjith e Satheesh (2026)", "Densità e capacità termica: Wu et al. (2026)", "Conduzione termica e porosità: Wang et al. (2026)", "Compatti con grafite: Rodriguez Sanchez et al. (2003)", "Effetto della CO₂: Hanada et al. (2015)", "Raffrescamento misurato: Park et al. (2002)", "Raffrescamento misurato: Jana e Muthukumar (2024)"],
    },
    "pa": {
        "h": "ਹਾਈਡ੍ਰੋਜਨ ਪੀਣ ਵਾਲੀਆਂ ਧਾਤਾਂ ਬਾਰੇ ਚਾਰ ਅਧਿਐਨ", "title": "TC-01 ਤੋਂ TC-04: ਹਾਈਡ੍ਰੋਜਨ ਪੀਣ ਵਾਲੀਆਂ ਧਾਤਾਂ ਬਾਰੇ ਚਾਰ ਅਧਿਐਨ",
        "intro": "ਕੁਝ ਧਾਤਾਂ ਠੰਢੀਆਂ ਹੋਣ ਤਾਂ ਹਾਈਡ੍ਰੋਜਨ ਪੀ ਲੈਂਦੀਆਂ ਤੇ ਗਰਮ ਹੋਣ ਤਾਂ ਮੋੜ ਦਿੰਦੀਆਂ। ਚਾਰ ਛੋਟੇ ਮਾਡਲ ਦੱਸਦੇ ਆ ਕਿ ਇਹਦੇ ਨਾਲ ਕੀ ਹੋ ਸਕਦਾ: ਹਾਈਡ੍ਰੋਜਨ ਸਾਫ਼ ਕਰਨੀ, ਦਬਾਉਣੀ, ਸਾਂਭਣੀ ਤੇ ਠੰਢਕ ਬਣਾਉਣੀ।",
        "desc": "ਹਾਈਡ੍ਰੋਜਨ ਪੀਣ ਵਾਲੀਆਂ ਧਾਤਾਂ ਬਾਰੇ ਚਾਰ ਛੋਟੇ ਮਾਡਲ: ਸਫ਼ਾਈ, ਗਰਮੀ ਨਾਲ ਦਬਾਅ, ਆਮ ਤਾਪਮਾਨ ਵਾਲੀ ਟੈਂਕੀ ਤੇ ਠੰਢਕ।",
        "ev": {"l": "ਧਾਤਾਂ ਦੇ ਅੰਕੜੇ ਪੇਪਰਾਂ ’ਚੋਂ", "d": "ਛਪੇ ਹੋਏ ਮਾਪਾਂ ਨਾਲ ਤੁਲਨਾ", "a": "ਅੰਦਾਜ਼ੇ ਦੱਸੇ ਹੋਏ", "w": "ਕੰਮ-ਪੇਪਰ, ਹੋਰ ਮਾਹਰਾਂ ਨੇ ਨਹੀਂ ਪਰਖਿਆ"},
        "TC-01": ("ਹਾਈਡ੍ਰੋਜਨ ਨੂੰ N₂ ਤੇ CO₂ ਤੋਂ ਵੱਖ ਕਰਨਾ", "ਧਾਤ ਹਾਈਡ੍ਰੋਜਨ ਪੀ ਲੈਂਦੀ ਤੇ ਦੂਜੀ ਗੈਸ ਬਾਹਰ ਰਹਿ ਜਾਂਦੀ। {pure} % ਸਾਫ਼ ਹਾਈਡ੍ਰੋਜਨ ਕਿੰਨੀ ਬਚਾਈ ਜਾ ਸਕਦੀ?",
                  "ਜਿਸ ਗੈਸ ’ਚ ਅੱਧੀ ਹਾਈਡ੍ਰੋਜਨ ਹੋਵੇ, ਉਹਦੇ ’ਚੋਂ 10 bar ਉੱਤੇ {r10} % ਤੇ 20 bar ਉੱਤੇ {r20} % ਹਾਈਡ੍ਰੋਜਨ ਮਿਲ ਜਾਂਦੀ। ਅੰਦਰ ਬਚੀ ਗੈਸ ਬਾਹਰ ਨਾ ਕੱਢੀਏ ਤਾਂ ਸਫ਼ਾਈ {raw} % ਤੱਕ ਹੀ ਰਹਿੰਦੀ ਆ।", "50/50 ਗੈਸ ’ਚੋਂ ਮਿਲੀ ਹਾਈਡ੍ਰੋਜਨ, ਦਬਾਅ ਮੁਤਾਬਕ",
                  "ਮਾਡਲ ’ਚ ਨਾਈਟ੍ਰੋਜਨ ਧਾਤ ਨੂੰ ਕੁਝ ਨਹੀਂ ਕਰਦੀ। CO₂ ਕਰਦੀ ਆ: ਇਹਦੇ ਨਾਲ ਧਾਤ ਹੌਲੀ ਤੇ ਘੱਟ ਹਾਈਡ੍ਰੋਜਨ ਪੀ ਸਕਦੀ ਆ। ਜੇ ਇਹ ਦਸ ਗੁਣਾ ਹੌਲੀ ਹੋਵੇ ਤਾਂ ਭਰਨ ਨੂੰ {s1} ਦੀ ਥਾਂ {s2} ਮਿੰਟ ਲੱਗਣ। ਦਸ ਗੁਣਾ ਮੇਰਾ ਅੰਦਾਜ਼ਾ ਆ। ਦੂਜੀ ਗੈਸ ਦੀ ਰੁਕਾਵਟ ਤੇ ਸਮੇਂ ਨਾਲ ਹੋਣ ਵਾਲਾ ਨੁਕਸਾਨ ਵਿੱਚ ਨਹੀਂ।"),
        "TC-02": ("ਗਰਮੀ ਨਾਲ ਹਾਈਡ੍ਰੋਜਨ ਦਬਾਉਣੀ", "LaNi₅ ਧਾਤ ’ਚ 5 bar ਉੱਤੇ ਠੰਢੀ ਹਾਈਡ੍ਰੋਜਨ ਭਰੀ ਜਾਂਦੀ ਤੇ ਫਿਰ 100 °C ਤੱਕ ਗਰਮ ਕੀਤੀ ਜਾਂਦੀ। ਇੱਕ ਚੱਕਰ ਨੂੰ ਕਿੰਨਾ ਚਿਰ ਲੱਗਦਾ?",
                  "12 bar ਉੱਤੇ ਦੇਣੀ ਹੋਵੇ ਤਾਂ ਇੱਕ ਚੱਕਰ {c12} ਮਿੰਟ ਦਾ, 18 bar ਉੱਤੇ {c18} ਮਿੰਟ ਦਾ। ਦੋਵਾਂ ’ਚ ਹਰ ਕਿਲੋ ਲਈ ਲਗਭਗ {q} kWh ਗਰਮੀ ਚਾਹੀਦੀ ਆ।", "ਇੱਕ ਚੱਕਰ ਦੇ ਮਿੰਟ, ਦਬਾਅ ਮੁਤਾਬਕ",
                  "10 mm ਦੀ ਤਹਿ, ਪਾਣੀ ਨਾਲ ਠੰਢੀ ਤੇ ਗਰਮ ਹੁੰਦੀ, 10 ਤੋਂ 90 % ਤੱਕ ਭਰਦੀ। 100 kg ਧਾਤ 12 bar ਉੱਤੇ ਘੰਟੇ ’ਚ {m12} kg ਦਿੰਦੀ ਤੇ 18 bar ਉੱਤੇ {m18} kg। ਪਾਈਪਾਂ ਤੇ ਭਾਂਡਾ ਵਿੱਚ ਨਹੀਂ, ਸੋ ਅਸਲੀ ਮਸ਼ੀਨ ਨੂੰ ਵੱਧ ਗਰਮੀ ਤੇ ਵੱਧ ਸਮਾਂ ਚਾਹੀਦਾ।"),
        "TC-03": ("ਆਮ ਤਾਪਮਾਨ ਉੱਤੇ ਚੱਲਣ ਵਾਲੀ ਟੈਂਕੀ", "ਟੈਂਕੀ 10 bar ਉੱਤੇ ਭਰੀ ਜਾਂਦੀ ਤੇ 1 bar ਉੱਤੇ ਖ਼ਾਲੀ ਹੁੰਦੀ, ਦੋਵੇਂ ਵਾਰ 20 °C ਉੱਤੇ। ਕੀ ਹੀਟਰ ਚਾਹੀਦਾ?",
                  "ਹੀਟਰ ਦੀ ਲੋੜ ਨਹੀਂ, ਪਰ ਖ਼ਾਲੀ ਹੌਲੀ ਹੁੰਦੀ ਆ। ਪਾਣੀ ਨਾਲ 10 mm ਦੀ ਤਹਿ {ch} ਮਿੰਟ ’ਚ ਭਰਦੀ ਤੇ {re} ਮਿੰਟ ’ਚ ਖ਼ਾਲੀ ਹੁੰਦੀ। ਗ੍ਰੇਫ਼ਾਈਟ ਰਲਾ ਕੇ {gr} ਮਿੰਟ, ਤੇ ਸਿਰਫ਼ ਹਵਾ ਨਾਲ ਲਗਭਗ {air} ਘੰਟੇ ਲੱਗਦੇ ਆ।", "ਪਾਣੀ ਨਾਲ 10 mm ਦੀ ਤਹਿ 90 % ਭਰਨ ਜਾਂ ਖ਼ਾਲੀ ਕਰਨ ਦੇ ਮਿੰਟ",
                  "ਭਰਨ ਵੇਲੇ ਧਾਤ {hot} °C ਤੱਕ ਗਰਮ ਹੋ ਸਕਦੀ, ਪਾਣੀ ਨਾਲੋਂ ਬਹੁਤ ਵੱਧ। ਖ਼ਾਲੀ ਹੋਣ ਵੇਲੇ {cold} °C ਤੱਕ ਹੀ ਠੰਢੀ ਹੁੰਦੀ, ਸੋ ਸਿਰਫ਼ 8 ਡਿਗਰੀ ਦਾ ਫ਼ਰਕ ਗਰਮੀ ਅੰਦਰ ਭੇਜਦਾ। ਮੰਨਿਆ ਹੋਇਆ: ਪਾਣੀ 1,000 W/m²K ਤੇ ਹਵਾ 20 W/m²K। ਟੈਂਕੀ ਇੱਕ ਸਿੱਧੀ ਤਹਿ ਆ।"),
        "TC-04": ("ਹਾਈਡ੍ਰੋਜਨ ਕੰਪ੍ਰੈਸਰ ਨਾਲ ਠੰਢਕ", "ਹਾਈਡ੍ਰੋਜਨ ਇੱਕ ਪਾਸੇ ਦੀ ਧਾਤ ’ਚੋਂ ਨਿਕਲਦੀ ਤੇ ਉਹ ਠੰਢੀ ਹੋ ਜਾਂਦੀ। ਕੰਪ੍ਰੈਸਰ ਇਹਨੂੰ ਬਾਹਰਲੀ ਧਾਤ ’ਚ ਧੱਕਦਾ। ਇੱਕ kWh ਬਿਜਲੀ ਨਾਲ ਕਿੰਨੀ ਠੰਢਕ ਮਿਲਦੀ?",
                  "ਹਿਸਾਬ ਮੁਤਾਬਕ ਬਾਹਰ 35 °C ਹੋਵੇ ਤਾਂ ਲਗਭਗ {k35} kWh ਤੇ 45 °C ਹੋਵੇ ਤਾਂ {k45} kWh ਠੰਢਕ। ਛਪੇ ਹੋਏ ਤਜਰਬਿਆਂ ’ਚ {mp} ਤੇ {mj} ਮਿਲੀ, ਸੋ ਅਸਲੀ ਮਸ਼ੀਨਾਂ ’ਚ ਹਾਲੇ ਬਹੁਤ ਕੁਝ ਜ਼ਾਇਆ ਹੁੰਦਾ।", "ਬਿਜਲੀ ਪਿੱਛੇ ਠੰਢਕ (COP)",
                  "ਧਾਤ TiFe, ਕਮਰਾ 15 °C, ਹਰ ਪਾਸੇ 5 ਡਿਗਰੀ ਦਾ ਫ਼ਰਕ, ਕੰਪ੍ਰੈਸਰ ਦੀ ਕੁਸ਼ਲਤਾ 55 %। ਪੱਖੇ ਤੇ ਪੰਪ ਵਿੱਚ ਨਹੀਂ। ਮਾਪੀਆਂ ਹੋਈਆਂ ਮਸ਼ੀਨਾਂ ਦੀਆਂ ਧਾਤਾਂ ਤੇ ਹਾਲਾਤ ਹੋਰ ਸੀ। ਮੈਂ ਆਪ ਕੋਈ ਮਸ਼ੀਨ ਨਹੀਂ ਬਣਾਈ ਜਾਂ ਪਰਖੀ।"),
        "b3": ["ਭਰਨਾ", "ਖ਼ਾਲੀ", "ਖ਼ਾਲੀ, ਗ੍ਰੇਫ਼ਾਈਟ"], "b4": ["ਹਿਸਾਬ, 35 °C", "ਹਿਸਾਬ, 45 °C", "ਮਾਪ, Park 2002", "ਮਾਪ, Jana 2024"],
        "lim": "ਕੀ ਮੰਨਿਆ ਗਿਆ", "chk": "ਜਾਂਚ ਕਿਵੇਂ ਹੋਈ", "chkT": "{n} ਮੁਕਾਬਲੇ, {ok} ਠੀਕ, {bad} ਗ਼ਲਤ। ਮਾਡਲ GNU Octave ਤੇ GAMS ’ਚ ਦੂਜੀ ਵਾਰ ਲਿਖੇ, ਗੈਸ ਦੇ ਅੰਕੜੇ CoolProp ਨਾਲ ਮਿਲਾਏ ਤੇ ਊਰਜਾ ਦਾ ਹਿਸਾਬ ਜਾਂਚਿਆ। COMSOL ਹਾਲੇ ਨਹੀਂ ਚਲਾਇਆ, ਇਸ ਕਰਕੇ ਉਹਨੂੰ ਠੀਕ ਨਹੀਂ ਗਿਣਿਆ। ਲੈਬ ਦੇ ਆਪਣੇ ਮਾਪ ਕੋਈ ਨਹੀਂ।",
        "cols": ["ਪ੍ਰੋਗਰਾਮ", "ਮੁਕਾਬਲੇ", "ਠੀਕ"], "lic": "ਲਾਇਸੰਸ ਤੇ ਡੇਟਾ", "licT": "ਮੇਰਾ ਕੋਡ ਤੇ ਲਿਖਤ: MIT ਲਾਇਸੰਸ। ਧਾਤਾਂ ਦੇ ਅੰਕੜੇ ਹੇਠਾਂ ਦੱਸੇ ਪੇਪਰਾਂ ਦੇ ਆ। ਮੇਰਾ ਉਨ੍ਹਾਂ ਦੇ ਲੇਖਕਾਂ ਨਾਲ ਕੋਈ ਸੰਬੰਧ ਨਹੀਂ।",
        "src": "GitHub ਉੱਤੇ ਕੋਡ ਤੇ ਡੇਟਾ", "open": "ਚਾਰੇ ਅਧਿਐਨ ਖੋਲ੍ਹੋ", "fig": "ਚਾਰੇ ਨਤੀਜੇ ਇੱਕ ਤਸਵੀਰ ’ਚ (ਅੰਗਰੇਜ਼ੀ)", "sources": "ਸਰੋਤ",
        "s": ["ਧਾਤਾਂ ਦੇ ਅੰਕੜੇ: Modi, Aguey-Zinsou (2021)", "ਪ੍ਰਤੀਕਿਰਿਆ ਦੀ ਰਫ਼ਤਾਰ: Ranjith, Satheesh (2026)", "ਘਣਤਾ ਤੇ ਤਾਪ ਸਮਰੱਥਾ: Wu et al. (2026)", "ਗਰਮੀ ਦਾ ਵਹਾਅ: Wang et al. (2026)", "ਗ੍ਰੇਫ਼ਾਈਟ: Rodriguez Sanchez et al. (2003)", "CO₂ ਦਾ ਅਸਰ: Hanada et al. (2015)", "ਮਾਪੀ ਠੰਢਕ: Park et al. (2002)", "ਮਾਪੀ ਠੰਢਕ: Jana, Muthukumar (2024)"],
    },
}


def bars(i, code):
    """Label, value, decimals, unit of every bar. A fifth entry makes the bar grey."""
    t = T[code]
    if i == "TC-01":
        return [(f"{p} bar", mix[f"0.5|{p}"]["recovery"] * 100, 0, " %") for p in (10, 20, 30)]
    if i == "TC-02":
        return [(f"{p} bar", v["cycle"] / 60, 0, "") for p, v in c100.items()]
    if i == "TC-03":
        return [(n, tank[k][w] / 60, 0, "") for n, k, w in zip(t["b3"], ("plain|10", "plain|10", "graphite|10"), ("charge", "release", "release"))]
    return [(n, v, d, "", *g) for n, v, d, g in zip(t["b4"], (cool["15|35"]["TiFe"]["cop"], cool["15|45"]["TiFe"]["cop"], *MEASURED.values()), (1, 1, 1, 2), ((), (), ("grey",), ("grey",)))]


thermo = Studies(IDS, T, N, CHECKS, bars, EVIDENCE, "tc01-tc04", "metal-hydrides", "hydrides", "thermochemical_h2_gate.png", (1650, 1260), SOURCES)
