"""The short version for a reader with 30 seconds: three results, what was measured, how it was checked, and the links.
It also holds the two labels that separate the core projects from the smaller work."""
GIT, WEB = "https://github.com/errajat060/", "https://errajat060.github.io/"
CHECKS = GIT + "energy-modelling-projects/blob/main/CHECKS.md"
SMARD, CC = "https://www.smard.de", "https://creativecommons.org/licenses/by/4.0/"
REPOS = [("electrolyzer-day-ahead-market-2025", 6.24, 5.84), ("high-pressure-aem-stack-design", 4.71, 6.40), ("hydrogen-pipeline-vs-onsite-germany", 5.49, 9.40)]
T = {
    "en": {"h": "Three ways to make hydrogen cheaper", "p": "For professors and recruiters. Each result has a paper, open code and a check with several programs. The bars show the cost in EUR per kg of hydrogen.",
           "m": "Input data", "c": "Checked", "paper": "Paper", "code": "Code", "live": "Try it", "proof": "Check report",
           "foot": f'Working papers by a master’s student, not peer reviewed. Code under the <a href="{GIT}energy-modelling-projects/blob/main/LICENSE">MIT licence</a>, power data from <a href="{SMARD}">SMARD.de</a> under <a href="{CC}">CC BY 4.0</a>. Independent work, without any company behind it. No ads.',
           "r": [("Follow the power price", "always on", "flexible", "An electrolyzer that follows the German power prices of 2025 makes hydrogen 6 % cheaper.", "All 8,760 power prices are measured. Plant costs are sourced or marked as assumed.", "Python, MATLAB and GAMS. Six solvers gave the same lowest cost."),
                 ("Keep the stack pressure low", "at 1.5 bar", "at 35 bar", "High pressure in an AEM stack does not pay off. The thick membrane wastes more power than the compressor needs.", "Fitted to two published points. At a third, the model gives 0.19 % hydrogen in oxygen and 0.2 % was measured. Costs are assumed.", "Python, MATLAB and GAMS, in the safety limit and in the cost."),
                 ("Send hydrogen by pipeline", "by pipeline", "made on site", "With wind and solar power only, hydrogen from the north-east beats making it in the south-west. Storage decides.", "Wind and solar output of 2025 is measured. Plant costs are sourced or marked as assumed.", "Python, MATLAB and GAMS. Six solvers gave the same lowest cost.")]},
    "de": {"h": "Drei Wege zu günstigerem Wasserstoff", "p": "Für Lehrstühle und Personalabteilungen. Zu jedem Ergebnis gibt es ein Paper, offenen Code und eine Prüfung mit mehreren Programmen. Die Balken zeigen die Kosten in EUR pro kg Wasserstoff.",
           "m": "Eingangsdaten", "c": "Geprüft", "paper": "Paper", "code": "Code", "live": "Ausprobieren", "proof": "Prüfbericht",
           "foot": f'Arbeitspapiere eines Masterstudenten, nicht begutachtet. Code unter <a href="{GIT}energy-modelling-projects/blob/main/LICENSE">MIT-Lizenz</a>, Stromdaten von <a href="{SMARD}">SMARD.de</a> unter <a href="{CC}">CC BY 4.0</a>. Unabhängige Arbeit, kein Unternehmen steht dahinter. Keine Werbung.',
           "r": [("Dem Strompreis folgen", "immer an", "flexibel", "Ein Elektrolyseur, der den deutschen Strompreisen von 2025 folgt, macht Wasserstoff 6 % günstiger.", "Alle 8.760 Strompreise sind gemessen. Anlagenkosten haben eine Quelle oder sind als Annahme markiert.", "Python, MATLAB und GAMS. Sechs Solver fanden dieselben niedrigsten Kosten."),
                 ("Den Druck im Stack niedrig halten", "bei 1,5 bar", "bei 35 bar", "Hoher Druck im AEM-Stack lohnt sich nicht. Die dicke Membran verschwendet mehr Strom, als der Verdichter braucht.", "Angepasst an zwei veröffentlichte Punkte. An einem dritten ergibt das Modell 0,19 % Wasserstoff im Sauerstoff, gemessen wurden 0,2 %. Kosten sind angenommen.", "Python, MATLAB und GAMS, bei der Sicherheitsgrenze und bei den Kosten."),
                 ("Wasserstoff per Pipeline liefern", "per Pipeline", "vor Ort", "Nur mit Wind- und Solarstrom ist Wasserstoff aus dem Nordosten günstiger als die Herstellung im Südwesten. Der Speicher entscheidet.", "Wind- und Solarerzeugung von 2025 ist gemessen. Anlagenkosten haben eine Quelle oder sind als Annahme markiert.", "Python, MATLAB und GAMS. Sechs Solver fanden dieselben niedrigsten Kosten.")]},
    "it": {"h": "Tre modi per ridurre il costo dell’idrogeno", "p": "Per docenti e selezionatori. Ogni risultato ha un paper, codice aperto e una verifica con più programmi. Le barre mostrano il costo in EUR per kg di idrogeno.",
           "m": "Dati di partenza", "c": "Verificato", "paper": "Paper", "code": "Codice", "live": "Provare", "proof": "Rapporto di verifica",
           "foot": f'Documenti di lavoro di uno studente magistrale, senza revisione tra pari. Codice con <a href="{GIT}energy-modelling-projects/blob/main/LICENSE">licenza MIT</a>, dati elettrici di <a href="{SMARD}">SMARD.de</a> con <a href="{CC}">CC BY 4.0</a>. Lavoro indipendente, senza aziende alle spalle. Nessuna pubblicità.',
           "r": [("Seguire il prezzo dell’energia", "sempre acceso", "flessibile", "Un elettrolizzatore che segue i prezzi tedeschi del 2025 produce idrogeno a un costo inferiore del 6 %.", "Tutti gli 8.760 prezzi sono misurati. I costi dell’impianto hanno una fonte o sono indicati come ipotesi.", "Python, MATLAB e GAMS. Sei solutori hanno trovato lo stesso costo minimo."),
                 ("Tenere bassa la pressione nello stack", "a 1,5 bar", "a 35 bar", "L’alta pressione in uno stack AEM non conviene. La membrana spessa spreca più energia di quanta ne serva al compressore.", "Adattato a due punti pubblicati. In un terzo il modello dà 0,19 % di idrogeno nell’ossigeno, il valore misurato è 0,2 %. I costi sono ipotesi.", "Python, MATLAB e GAMS, per il limite di sicurezza e per il costo."),
                 ("Portare l’idrogeno con il gasdotto", "con il gasdotto", "sul posto", "Solo con eolico e solare, l’idrogeno del nord-est costa meno di quello prodotto nel sud-ovest. Decide lo stoccaggio.", "La produzione eolica e solare del 2025 è misurata. I costi degli impianti hanno una fonte o sono indicati come ipotesi.", "Python, MATLAB e GAMS. Sei solutori hanno trovato lo stesso costo minimo.")]},
}
STYLE = """<style>.st3{margin-top:clamp(34px,5vh,56px);padding:clamp(20px,2.6vw,34px);border-radius:28px;background:rgba(255,255,255,.06);border:1px solid rgba(203,213,225,.28);color:#F8FAFC}.st3 h2{margin:0;font-size:clamp(25px,2.7vw,38px);line-height:1.12;letter-spacing:-.03em;color:#F8FAFC;max-width:none}.st3>p{margin:10px 0 0;color:#CBD5E1;max-width:44em}
.st3 ol{list-style:none;margin:clamp(18px,2.6vw,30px) 0 0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:26px clamp(22px,2.6vw,40px)}.st3 li{display:flex;flex-direction:column;min-width:0}.st3 h3{margin:0;font-size:20px;line-height:1.25;letter-spacing:-.015em;color:#F8FAFC}
.st3 .vs2{display:grid;gap:6px;margin:14px 0 0}.st3 .vs2 span{display:flex;align-items:baseline;justify-content:space-between;gap:8px;width:max(var(--w),62%);padding:9px 12px;border-radius:6px;background:#475569;color:#fff;font-size:15px;white-space:nowrap}.st3 .vs2 .best{background:#5EEAD4;color:#06201D}.st3 .vs2 b{font-size:22px;font-weight:700;letter-spacing:-.02em;font-variant-numeric:tabular-nums}
.st3 li>p{margin:14px 0 0;line-height:1.5}.st3 dl{display:block;margin:12px 0 0;font-size:15px;line-height:1.45;color:#CBD5E1}.st3 dl div{display:block;padding:0;border:0;margin:0 0 8px}.st3 dt,.st3 dd{display:inline;margin:0;font-size:15px;color:#CBD5E1}.st3 dt{font-weight:650;color:#5EEAD4}.st3 dt:after{content:": "}
.st3 .go3{display:flex;flex-wrap:wrap;gap:8px;margin-top:auto;padding-top:12px}.st3 .go3 a{display:flex;align-items:center;min-height:44px;padding:0 15px;border-radius:22px;border:1px solid rgba(203,213,225,.45);color:#F8FAFC;text-decoration:none;font-weight:600;font-size:15px}.st3 .go3 a:first-child{background:#F8FAFC;border-color:#F8FAFC;color:#0F172A}.st3 .go3 a:hover{border-color:#5EEAD4;text-decoration:underline}.st3 a:focus-visible{outline:3px solid #67E8F9;outline-offset:3px}
.st3 .ft3{margin-top:20px;padding-top:14px;border-top:1px solid rgba(203,213,225,.28);font-size:14.5px;line-height:1.55;max-width:none}.st3 .ft3 a{color:#99F6E4}@media(max-width:860px){.st3 ol{grid-template-columns:minmax(0,1fr)}.st3 li+li{border-top:1px solid rgba(203,213,225,.28);padding-top:22px}}@media(max-width:560px){.st3{margin-inline:-8px;padding:20px 16px}}</style>"""


def start(code):
    t, items = T[code], []
    dec = lambda x: f"{x:.2f}" if code == "en" else f"{x:.2f}".replace(".", ",")
    for (repo, a, b), (head, left, right, text, data, check) in zip(REPOS, t["r"]):
        top = max(a, b)
        bars = "".join(f'<span class="{"best" if v == min(a, b) else ""}" style="--w:{v / top * 100:.1f}%">{name}<b>{dec(v)}</b></span>' for v, name in ((a, left), (b, right)))
        page = WEB + repo + "/" + ("" if code == "en" else code + "/")
        links = "".join(f'<a href="{u}" aria-label="{t[k]}: {head}">{t[k]}</a>' for k, u in (("paper", f"{GIT}{repo}/blob/HEAD/paper/paper.pdf"), ("code", GIT + repo), ("live", page), ("proof", CHECKS)))
        items.append(f'<li><h3>{head}</h3><p class="vs2" aria-label="EUR/kg: {left} {dec(a)}, {right} {dec(b)}" role="img">{bars}</p><p>{text}</p>'
                     f'<dl><div><dt>{t["m"]}</dt><dd>{data}</dd></div><div><dt>{t["c"]}</dt><dd>{check}</dd></div></dl><div class="go3">{links}</div></li>')
    return f'{STYLE}<section class="st3" id="results" aria-labelledby="st3h"><h2 id="st3h">{t["h"]}</h2><p>{t["p"]}</p><ol>{"".join(items)}</ol><p class="ft3">{t["foot"]}</p></section>'


CORE = '<p class="tier core">Core projects</p>'
LAB = '<p class="tier lab">Labs and extras</p>'
TIERS = ('<div class="tiers"><div><p class="tier core">Core projects</p><p><b>{core} projects.</b> Each has its own repository and tested code. {papers} have a working paper and a page to try. Start here.</p></div>'
         '<div><p class="tier lab">Labs and extras</p><p><b>{lab} smaller studies.</b> First estimates, questions behind public projects and case studies. Their inputs are marked as measured, sourced or assumed.</p></div></div>')
