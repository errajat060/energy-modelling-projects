"""The CV page in English, German and Italian. The English text is in cv.html; here are the other languages,
the buttons, and the map that shows which of the 14 projects uses which tool (counted in the files of each project)."""
import html
import json
import re

from reader import button, reader

NAMES = {"en": "English", "de": "Deutsch", "it": "Italiano", "pa": "ਪੰਜਾਬੀ"}

WORDS = {
    "en": dict(back="All projects", langs="Language", pdf="Download PDF", file="Rajat_Kumar_CV.pdf", copy="Copy link", copied="Copied",
               map="Which project uses which tool", hint="Each dot is one of my 14 projects. Tap a tool to see its projects and open the code.",
               none="Choose a tool", count="{n} of 14 projects use {t}", proof="Check it yourself",
               proofs=[("Test runs", "GitHub tests all 14 projects after every change"), ("Solver comparison", "Eight models solved again, same lowest cost"),
                       ("Official data", "Eleven official or public sources, linked"), ("ORCID record", "My researcher ID")]),
    "de": dict(back="Alle Projekte", langs="Sprache", pdf="PDF herunterladen", file="Rajat_Kumar_Lebenslauf.pdf", copy="Link kopieren", copied="Kopiert",
               map="Welches Projekt nutzt welches Werkzeug", hint="Jeder Punkt ist eines meiner 14 Projekte. Tippen Sie auf ein Werkzeug, um die Projekte und den Code zu sehen.",
               none="Werkzeug wählen", count="{n} von 14 Projekten nutzen {t}", proof="Prüfen Sie es selbst",
               proofs=[("Testläufe", "GitHub testet alle 14 Projekte nach jeder Änderung"), ("Solver im Vergleich", "Acht Modelle neu gelöst, gleiche niedrigste Kosten"),
                       ("Amtliche Daten", "Elf amtliche oder öffentliche Quellen mit Link"), ("ORCID-Eintrag", "Meine Forscherkennung")]),
    "it": dict(back="Tutti i progetti", langs="Lingua", pdf="Scarica il PDF", file="Rajat_Kumar_CV_Italiano.pdf", copy="Copia il link", copied="Copiato",
               map="Quale progetto usa quale strumento", hint="Ogni punto è uno dei miei 14 progetti. Toccate uno strumento per vedere i progetti e aprire il codice.",
               none="Scegliete uno strumento", count="{n} progetti su 14 usano {t}", proof="Verificate voi stessi",
               proofs=[("Test automatici", "GitHub prova tutti i 14 progetti dopo ogni modifica"), ("Confronto tra solver", "Otto modelli risolti di nuovo, stesso costo minimo"),
                       ("Dati ufficiali", "Undici fonti ufficiali o pubbliche, con link"), ("Profilo ORCID", "Il mio codice di ricercatore")]),
}
WORDS["pa"] = dict(back="ਮੁੱਖ ਸਫ਼ਾ", langs="ਬੋਲੀ", pdf="PDF ਲਓ", file="Rajat_Kumar_CV_Punjabi.pdf", copy="ਲਿੰਕ ਕਾਪੀ ਕਰੋ", copied="ਹੋ ਗਿਆ")
GIT = "https://github.com/errajat060/"
PROOF_LINKS = [GIT + "energy-modelling-projects/actions", GIT + "energy-modelling-projects/blob/main/CHECKS.md", "@OFFICIAL", "https://orcid.org/0009-0009-8115-8099"]

REPOS = ["risk-averse-investment-planner-gams", "co2-price-investment-gams", "alkaline-electrolysis-plant-balance", "high-pressure-aem-stack-design",
         "metal-hydride-compressor-screening", "hydrogen-pipeline-vs-onsite-germany", "electrolyzer-day-ahead-market-2025", "compressed-hydrogen-bunkering",
         "offshore-wind-hydrogen-water", "hydrogen-dri-steel-balance", "solar-hydrogen-microgrid-sizing", "electrolyzer-waste-heat-district-energy",
         "pem-electrolyzer-model", "italy-h2-valley-rail-refueling-opt"]
ALL = list(range(14))
# counted in the tracked files of the repositories: file types, imports and solver names
TOOLS = [("Python", ALL), ("GAMS", [0, 1, 2, 3, 4, 5, 6, 10, 11, 12, 13]), ("MATLAB", [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]), ("Simulink", [2, 7, 10, 11, 12]), ("Simscape", [2, 7, 10, 11, 12]), ("NumPy", [1, 2, 3, 4, 5, 6, 8, 10, 11, 12, 13]),
         ("SciPy", [1, 3, 5, 6, 7, 8, 10, 11, 12, 13]), ("pandas", [2, 3, 4, 5, 6, 12, 13]), ("HiGHS", [1, 5, 6, 8, 10, 11, 12, 13]), ("Plotly", [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13]),
         ("JavaScript", [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13]), ("Jupyter", [2, 3, 4, 5, 6, 12, 13]), ("Excel", [0, 2, 3, 4, 5, 6]), ("LaTeX", [2, 3, 4, 5, 6, 7, 8, 9, 10, 11]), ("GitHub Actions", ALL)]

# English text, German, Italian. Every line must be found in the English page.
TEXT = """
M.Sc. student in Power Engineering, BTU Cottbus-Senftenberg¦Masterstudium Power Engineering, BTU Cottbus-Senftenberg¦Laurea magistrale in corso in Power Engineering, BTU Cottbus-Senftenberg
>Profile<¦>Profil<¦>Profilo<
I build optimization and process models of hydrogen plants and power systems, and I test how far the answers can be trusted. All 14 projects are open, with code, tests and stated limits. Thirteen smaller models, 54 more studies and six case studies go with them. The case studies compare my models with real hydrogen projects.¦Ich entwickle Optimierungs- und Prozessmodelle für Wasserstoffanlagen und Stromsysteme und prüfe, wie weit man den Ergebnissen trauen kann. Alle 14 Projekte sind offen, mit Code, Tests und klar benannten Grenzen. Dazu kommen 13 kleinere Modelle, 54 weitere Studien und sechs Fallstudien, die meine Modelle mit echten Wasserstoffprojekten vergleichen.¦Sviluppo modelli di ottimizzazione e di processo per impianti a idrogeno e sistemi elettrici, e verifico fino a che punto ci si può fidare dei risultati. Tutti i 14 progetti sono aperti, con codice, test e limiti dichiarati. Si aggiungono 13 modelli più piccoli, altri 54 studi e sei casi di studio che confrontano i miei modelli con progetti reali di idrogeno.
>Work experience<¦>Berufserfahrung<¦>Esperienza lavorativa<
Working student, Buchpark GmbH, Vetschau¦Werkstudententätigkeit, Buchpark GmbH, Vetschau¦Lavoro durante gli studi, Buchpark GmbH, Vetschau, Germania
since 11/2026¦seit 11/2026¦da 11/2026
Quality inspection of items and records in the inventory system.¦Qualitätskontrolle von Artikeln und Datensätzen im Warenwirtschaftssystem.¦Controllo qualità degli articoli e dei dati nel sistema di magazzino.
Team leader, before that student assistant, S.I.T. UG &amp; Co. Betriebs KG, Doberlug-Kirchhain¦Teamleitung, davor studentische Aushilfe, S.I.T. UG &amp; Co. Betriebs KG, Doberlug-Kirchhain¦Responsabile di squadra, prima assistente durante gli studi, S.I.T. UG &amp; Co. Betriebs KG, Doberlug-Kirchhain, Germania
05/2021 to 07/2026¦05/2021 bis 07/2026¦da 05/2021 a 07/2026
Led a team of usually 5 to 10 people, organised the daily work and was the contact for customers.¦Leitung eines Teams von meist 5 bis 10 Personen, Organisation der täglichen Arbeit und Ansprechperson für Kunden.¦Guida di una squadra di solito da 5 a 10 persone, organizzazione del lavoro quotidiano e contatto con i clienti.
Quality supervisor, International Engineers, Hoshiarpur, India¦Qualitätsaufsicht, International Engineers, Hoshiarpur, Indien¦Supervisione della qualità, International Engineers, Hoshiarpur, India
10/2016 to 10/2018¦10/2016 bis 10/2018¦da 10/2016 a 10/2018
Checked steel parts against drawings, inspected welds and traced defects to their cause.¦Prüfung von Stahlteilen nach Zeichnung, Kontrolle von Schweißnähten und Ursachensuche bei Fehlern.¦Controllo di pezzi in acciaio secondo i disegni, ispezione delle saldature e ricerca delle cause dei difetti.
Industrial trainee, International Tractors Ltd. (Sonalika), Hoshiarpur, India¦Industriepraktikum, International Tractors Ltd. (Sonalika), Hoshiarpur, Indien¦Tirocinio industriale, International Tractors Ltd. (Sonalika), Hoshiarpur, India
01/2016 to 06/2016¦01/2016 bis 06/2016¦da 01/2016 a 06/2016
Hardness tests and heat-treatment checks.¦Härteprüfungen und Kontrolle der Wärmebehandlung.¦Prove di durezza e controlli dei trattamenti termici.
>Selected projects<¦>Ausgewählte Projekte<¦>Progetti scelti<
Flexible electrolyzer on the German power market 2025¦Flexibler Elektrolyseur am deutschen Strommarkt 2025¦Elettrolizzatore flessibile sul mercato elettrico tedesco 2025
Sized a plant and tank on 8760 hourly prices. Flexible operation lowers the hydrogen cost from 6.24 to 5.84 EUR/kg.¦Anlage und Speicher mit 8760 Stundenpreisen ausgelegt. Flexibler Betrieb senkt die Wasserstoffkosten von 6,24 auf 5,84 EUR/kg.¦Impianto e serbatoio dimensionati su 8760 prezzi orari. L’esercizio flessibile riduce il costo dell’idrogeno da 6,24 a 5,84 EUR/kg.
Hydrogen by pipeline or made on site¦Wasserstoff per Pipeline oder vor Ort erzeugt¦Idrogeno via gasdotto o prodotto sul posto
Investment model for a large consumer in south-west Germany: 5.49 EUR/kg by pipeline, 9.40 on site, with wind and solar power only.¦Investitionsmodell für einen Großverbraucher in Südwestdeutschland: 5,49 EUR/kg per Pipeline, 9,40 vor Ort, nur mit Wind- und Solarstrom.¦Modello di investimento per un grande consumatore nel sud-ovest della Germania: 5,49 EUR/kg via gasdotto, 9,40 sul posto, solo con elettricità eolica e solare.
High-pressure AEM electrolysis stack¦AEM-Elektrolyse-Stack für hohen Druck¦Stack di elettrolisi AEM ad alta pressione
Design model with a limit for hydrogen crossover. In this model, pressure in the stack does not lower the cost of hydrogen at 350 bar.¦Auslegungsmodell mit Grenzwert für den Wasserstoffübertritt. In diesem Modell senkt Druck im Stack die Kosten von Wasserstoff bei 350 bar nicht.¦Modello di progetto con un limite al passaggio di idrogeno. In questo modello la pressione nello stack non riduce il costo dell’idrogeno a 350 bar.
>Alkaline electrolysis plant<¦>Alkalische Elektrolyseanlage<¦>Impianto di elettrolisi alcalina<
Mass and energy balance of the complete plant. With the heater included, it works best at 53 % load.¦Massen- und Energiebilanz der ganzen Anlage. Mit Heizung arbeitet sie bei 53 % Last am besten.¦Bilancio di massa e di energia dell’intero impianto. Con il riscaldatore incluso lavora al meglio al 53 % del carico.
Risk-averse power plant investment (course project)¦Risikoscheue Kraftwerksinvestition (Kursprojekt)¦Investimento in centrali con avversione al rischio (progetto di corso)
Two-stage stochastic model with CVaR: 3.2 % higher expected cost, 3.7 % lower worst case.¦Zweistufiges stochastisches Modell mit CVaR: 3,2 % höhere erwartete Kosten, 3,7 % niedrigere Kosten im schlimmsten Fall.¦Modello stocastico a due stadi con CVaR: costo atteso più alto del 3,2 %, caso peggiore più basso del 3,7 %.
>PEM electrolyzer plant<¦>PEM-Elektrolyseanlage<¦>Impianto di elettrolisi PEM<
Cell, stack and plant with three PI controllers, and hourly dispatch at least cost.¦Zelle, Stack und Anlage mit drei PI-Reglern und stündliche Einsatzplanung zu geringsten Kosten.¦Cella, stack e impianto con tre regolatori PI, e pianificazione oraria al costo minimo.
>Education<¦>Ausbildung<¦>Formazione<
10/2020 to 03/2027 (expected)¦10/2020 bis 03/2027 (voraussichtlich)¦da 10/2020 a 03/2027 (previsto)
Research-oriented programme, alongside part-time work. Modules: energy systems modelling, energy storage, power system economics, solar and wind power, decarbonisation of industry.¦Forschungsorientierter Studiengang, parallel zur Teilzeitarbeit. Module: Modellierung von Energiesystemen, Energiespeicher, Ökonomie von Stromsystemen, Solar- und Windenergie, Dekarbonisierung der Industrie.¦Corso orientato alla ricerca, insieme a un lavoro part-time. Moduli: modellazione dei sistemi energetici, accumulo di energia, economia dei sistemi elettrici, energia solare ed eolica, decarbonizzazione dell’industria.
08/2013 to 05/2016¦08/2013 bis 05/2016¦da 08/2013 a 05/2016
First Division with Distinction. Thermodynamics, heat transfer, fluid mechanics, machine design.¦First Division with Distinction. Thermodynamik, Wärmeübertragung, Strömungsmechanik, Maschinenkonstruktion.¦First Division with Distinction. Termodinamica, trasmissione del calore, meccanica dei fluidi, progettazione di macchine.
Diploma in Mechanical Engineering, ¦Diploma in Mechanical Engineering (Maschinenbau), ¦Diploma in Mechanical Engineering (ingegneria meccanica), 
2010 to 05/2013¦2010 bis 05/2013¦da 2010 a 05/2013
First Division with Honours.¦First Division with Honours.¦First Division with Honours.
>Skills<¦>Kenntnisse<¦>Competenze<
>Programming<¦>Programmierung<¦>Programmazione<
>Optimization<¦>Optimierung<¦>Ottimizzazione<
Linear, mixed-integer, nonlinear and stochastic models; HiGHS, CPLEX, CONOPT¦Lineare, gemischt-ganzzahlige, nichtlineare und stochastische Modelle; HiGHS, CPLEX, CONOPT¦Modelli lineari, misti interi, non lineari e stocastici; HiGHS, CPLEX, CONOPT
>Energy systems<¦>Energiesysteme<¦>Sistemi energetici<
Electrolysis, hydrogen storage and transport, power markets, heat and mass balances¦Elektrolyse, Speicherung und Transport von Wasserstoff, Strommärkte, Wärme- und Massenbilanzen¦Elettrolisi, accumulo e trasporto di idrogeno, mercati elettrici, bilanci di calore e di massa
>Working method<¦>Arbeitsweise<¦>Metodo di lavoro<
Git, automated tests, GitHub Actions, Jupyter, Excel, LaTeX¦Git, automatische Tests, GitHub Actions, Jupyter, Excel, LaTeX¦Git, test automatici, GitHub Actions, Jupyter, Excel, LaTeX
>Languages<¦>Sprachen<¦>Lingue<
English (fluent, language of my degree), German (A2, still learning), Punjabi and Hindi (native)¦Englisch (fließend, Sprache meines Studiums), Deutsch (A2, ich lerne weiter), Punjabi und Hindi (Muttersprachen)¦Inglese (fluente, lingua dei miei studi), tedesco (A2, in corso di studio), punjabi e hindi (lingue madri)
>Writing<¦>Veröffentlichte Texte<¦>Testi pubblicati<
Ten short technical papers, published with the projects. Independent work, not peer reviewed. AI tools helped with code and text.¦Zehn kurze Fachtexte, zusammen mit den Projekten veröffentlicht. Eigenständige Arbeit ohne Peer-Review. KI-Werkzeuge halfen bei Code und Text.¦Dieci brevi testi tecnici, pubblicati insieme ai progetti. Lavoro indipendente, senza revisione paritaria. Strumenti di IA hanno aiutato con codice e testi.
One-page CV of Rajat Kumar, M.Sc. student in Power Engineering at BTU Cottbus-Senftenberg: energy system models in Python, GAMS and MATLAB.¦Lebenslauf von Rajat Kumar auf einer Seite: Masterstudium Power Engineering an der BTU Cottbus-Senftenberg, Energiemodelle in Python, GAMS und MATLAB.¦CV di una pagina di Rajat Kumar: laurea magistrale in corso in Power Engineering alla BTU Cottbus-Senftenberg, modelli energetici in Python, GAMS e MATLAB.
""".strip("\n").split("\n")

STYLE = """[hidden]{display:none!important}
.bar{position:sticky;top:0;z-index:20;max-width:none;margin:-24px -16px 22px;padding:10px max(16px,calc(50% - 470px));background:rgba(248,250,252,.94);border-bottom:1px solid #E2E8F0;flex-wrap:wrap;justify-content:flex-start;gap:8px}
.bar a,.bar button{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:44px;padding:0 15px;border-radius:12px;border:1px solid #CBD5E1;background:#fff;color:#0F172A;font:600 15px Inter,"Noto Sans Gurmukhi",sans-serif;text-decoration:none;transition:background .16s,border-color .16s,transform .12s;cursor:pointer}
.bar a:hover,.bar button:hover{border-color:#0F766E;background:#F0FDFA}.bar a:active,.bar button:active{transform:scale(.97)}
.bar .main{margin-left:auto;background:#0F766E;border-color:#0F766E;color:#fff}.bar .main:hover{background:#115E59}
.bar nav{display:flex;gap:2px;padding:3px;border-radius:14px;background:#E2E8F0}.bar nav a{border:0;background:none;padding:0 12px;border-radius:11px}.bar nav a[aria-current]{background:#fff;box-shadow:0 1px 3px rgba(15,23,42,.16)}
.contact a,h3 a{transition:color .16s}.job{scroll-margin-top:90px}
.map{margin-top:8px}.map p{color:#475569}.map ul{list-style:none;padding:0;margin-top:12px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:2px 28px}
.map li button{width:100%;display:grid;grid-template-columns:112px 1fr;align-items:center;gap:10px;background:none;color:#0F172A;padding:0 8px;border-radius:10px;text-align:left;font-weight:600}.map li button:hover{background:#F0FDFA}.map li button[aria-pressed=true]{background:#CCFBF1}
.dots{display:grid;grid-template-columns:repeat(14,1fr);gap:3px}.dots i{aspect-ratio:1;max-width:12px;border-radius:50%;background:#E2E8F0}.dots i.y{background:#0F766E}
.map.go .dots i.y{animation:dot .34s both cubic-bezier(.2,.8,.3,1.2);animation-delay:calc(var(--k)*34ms)}@keyframes dot{from{transform:scale(0)}}
.ans{margin-top:14px;padding:14px 16px;border-radius:12px;background:#F1F5F9;min-height:84px}.ans b{display:block}.ans div{display:flex;flex-wrap:wrap;gap:2px 16px}.ans a{display:inline-flex;align-items:center;min-height:32px;font-size:14px}
.proof{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}.proof a{display:block;padding:14px 44px 14px 16px;border:1px solid #CBD5E1;border-radius:12px;text-decoration:none;color:#475569;position:relative;transition:border-color .16s,background .16s}.proof a:hover{border-color:#0F766E;background:#F0FDFA}.proof b{display:block;color:#0F172A}.proof a:after{content:"";position:absolute;right:18px;top:22px;width:9px;height:9px;border:solid #0F766E;border-width:2.5px 2.5px 0 0}
@media(max-width:720px){.map ul,.proof{grid-template-columns:minmax(0,1fr)}.bar{position:static;margin-bottom:14px}.bar nav{order:-1;width:100%}.bar nav a{flex:1;padding:0 4px;font-size:14.5px}.bar .main{margin-left:0;flex:1 1 auto}.bar>a,.bar>button{flex:1 1 40%;padding:0 10px}}
@media(max-width:359px){.bar nav{display:grid;grid-template-columns:1fr 1fr}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
@media print{.screen,.rd-bar{display:none!important}}</style>"""

SCRIPT = """<script>(()=>{const W=@W,m=document.querySelector('.map'),a=document.querySelector('.ans');
m.querySelectorAll('li button').forEach(b=>b.onclick=()=>{m.querySelectorAll('li button').forEach(x=>x.setAttribute('aria-pressed',x===b));const t=b.dataset.t,r=W.tools[t];
const h=document.createElement('b');h.textContent=W.count.replace('{n}',r.length).replace('{t}',t);const d=document.createElement('div');r.forEach(i=>{const l=document.createElement('a');l.href=W.git+W.repos[i][0];l.textContent=W.repos[i][1];d.append(l)});a.replaceChildren(h,d)});
if('IntersectionObserver'in window)new IntersectionObserver((e,o)=>{if(e[0].isIntersecting){m.classList.add('go');o.disconnect()}},{threshold:.25}).observe(m);
const c=document.getElementById('cp');if(navigator.clipboard)c.onclick=()=>navigator.clipboard.writeText(location.href.split('#')[0]).then(()=>{const s=c.lastElementChild,t=s.textContent;s.textContent=W.copied;setTimeout(()=>s.textContent=t,1600)}).catch(()=>{});else c.hidden=true})()</script>"""

COPY_SCRIPT = "<script>(()=>{const W=@W;" + SCRIPT[SCRIPT.index("const c=document"):]


def icon(path):
    return f'<svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{path}"/></svg>'


def toolbar(code):
    """Back, language, listen, copy and download: the same buttons on all four CV pages."""
    w, up = WORDS[code], "" if code == "en" else "../"
    links = "".join(f'<a href="{up + ("" if c == "en" else c + "/") or "./"}" lang="{c}" hreflang="{c}"{" aria-current=page" if c == code else ""}>{n}</a>' for c, n in NAMES.items())
    return (f'<div class="bar"><a href="{up}../{"" if code == "en" else code + "/"}">{icon("M15 5l-7 7 7 7")}{w["back"]}</a><nav aria-label="{w["langs"]}">{links}</nav>{button(code)}'
           f'<button type="button" id="cp">{icon("M9 15l6-6M10 6l2-2a4.2 4.2 0 0 1 6 6l-2 2M14 18l-2 2a4.2 4.2 0 0 1-6-6l2-2")}<span>{w["copy"]}</span></button>'
           f'<a class="main" href="{w["file"]}" download>{icon("M12 4v11M7 11l5 5 5-5M5 20h14")}{w["pdf"]}</a></div>')


def cv_page(page, code, titles):
    """page is the filled English CV, titles has the short name of every project in this language."""
    up = "" if code == "en" else "../"
    w = WORDS[code]
    for line in TEXT if code != "en" else ():
        parts = line.split("¦")
        old, new = parts[0], parts[("en", "de", "it").index(code)]
        if old not in page:
            raise ValueError("not in cv.html: " + old)
        page = page.replace(old, new)
    page = re.sub(r'<div class="bar">.*?</div>', lambda _: toolbar(code), page, count=1, flags=re.S)
    rows = "".join(f'<li><button type="button" data-t="{t}" aria-pressed="false">{t}<span class="dots" role="img" aria-label="{w["count"].format(n=len(on), t=t)}">' + "".join(f'<i{" class=y" if i in on else ""} style="--k:{i}"></i>' for i in ALL) + "</span></button></li>" for t, on in TOOLS)
    extra = (f'<div class="map screen"><p><b>{w["map"]}.</b> {w["hint"]}</p><ul>{rows}</ul><div class="ans" role="status"><b>{w["none"]}</b></div></div>')
    page = page.replace("</dl>", "</dl>" + extra, 1)
    official = f"{up}../{'' if code == 'en' else code + '/'}#official"
    proof = "".join(f'<a href="{official if url == "@OFFICIAL" else url}"><b>{a}</b>{b}</a>' for url, (a, b) in zip(PROOF_LINKS, w["proofs"]))
    page = page.replace("</main>", f'<h2 class="screen">{w["proof"]}</h2><div class="proof screen">{proof}</div></main>')
    data = json.dumps({"tools": dict(TOOLS), "repos": [[r, titles[r]] for r in REPOS], "git": GIT, "count": w["count"], "copied": w["copied"]}, ensure_ascii=False, separators=(",", ":"))
    page = page.replace("</style>", STYLE, 1).replace("</body>", SCRIPT.replace("@W", data) + reader(code, "main>h1,main>p,main>h2:not(.screen),main h3,.job p:not(.tools),main dt,main dd") + "</body>")
    if code != "en":
        page = page.replace("@media print{.screen", "@media print{body{font-size:8pt!important;line-height:1.27!important}h1{font-size:30pt!important}.screen")
        page = page.replace('<html lang="en">', f'<html lang="{code}">').replace("url(../fonts", "url(../../fonts").replace('energy-modelling-projects/cv/"', f'energy-modelling-projects/cv/{code}/"')
        page = page.replace("Rajat Kumar: CV", "Rajat Kumar: Lebenslauf" if code == "de" else "Rajat Kumar: CV").replace("Energy system models in Python, GAMS and MATLAB.", "Energiemodelle in Python, GAMS und MATLAB." if code == "de" else "Modelli energetici in Python, GAMS e MATLAB.")
    return page
