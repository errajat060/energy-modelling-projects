"""Why one question is solved in several programs. Only programs and solvers are named that ran, see CHECKS.md and results/checks.json in the repositories."""

import html

e = html.escape
GIT = "https://github.com/errajat060/"
CHECKS = GIT + "energy-modelling-projects/blob/main/CHECKS.md"
# name, solvers, example
ROWS = [
    ("Python", "SciPy, HiGHS", GIT + "electrolyzer-day-ahead-market-2025"),
    ("GAMS", "CPLEX, HiGHS, CBC, SoPlex, CONOPT, IPOPT, SCIP", GIT + "hydrogen-pipeline-vs-onsite-germany"),
    ("MATLAB", "linprog, ode45, ode15s, fzero", GIT + "town-heat-from-cheap-power"),
    ("Simulink", "ode15s, ode23t", GIT + "alkaline-electrolysis-plant-balance/tree/HEAD/simscape"),
    ("Simscape", "ode15s, ode23t", GIT + "pem-electrolyzer-model/tree/HEAD/simscape"),
]
T = {
    "en": {
        "h": "Why I solve one question in several programs",
        "p": "A mistake in one program shows up when another one gives a different number. Each program also has a job that it does best.",
        "rows": ["Reads the data, draws the charts and solves the model with free solvers. Anybody can run it again.",
                 "Writes large cost problems almost like on paper. The same model goes to another solver by changing one word.",
                 "Strong with matrices and with equations that change over time, such as heating up or filling a tank.",
                 "Shows how a controller reacts: signals, limits and delays, drawn as blocks.",
                 "Connects real parts, such as pipes, heat and cables. The program sets up the equations between them."],
        "s": "Solvers that ran", "ex": "Example", "more": "See every comparison",
        "n": "Agreement checks the calculation. It does not prove that a real plant behaves like the model.",
    },
    "de": {
        "h": "Warum ich eine Frage in mehreren Programmen löse",
        "p": "Ein Fehler in einem Programm fällt auf, wenn ein anderes eine andere Zahl liefert. Außerdem hat jedes Programm eine Aufgabe, die es am besten kann.",
        "rows": ["Liest die Daten, zeichnet die Diagramme und löst das Modell mit freien Solvern. Jeder kann es nachrechnen.",
                 "Schreibt große Kostenprobleme fast wie auf Papier. Für einen anderen Solver genügt ein geändertes Wort.",
                 "Stark bei Matrizen und bei Gleichungen, die sich mit der Zeit ändern, etwa beim Aufheizen oder beim Füllen eines Tanks.",
                 "Zeigt, wie ein Regler reagiert: Signale, Grenzen und Verzögerungen als Blöcke.",
                 "Verbindet echte Teile wie Rohre, Wärme und Kabel. Die Gleichungen dazwischen stellt das Programm auf."],
        "s": "Genutzte Solver", "ex": "Beispiel", "more": "Alle Vergleiche ansehen",
        "n": "Gleiche Ergebnisse prüfen die Rechnung. Sie beweisen nicht, dass sich eine echte Anlage wie das Modell verhält.",
    },
    "it": {
        "h": "Perché risolvo una domanda con più programmi",
        "p": "Un errore in un programma si nota quando un altro dà un numero diverso. Inoltre ogni programma ha un compito in cui riesce meglio.",
        "rows": ["Legge i dati, disegna i grafici e risolve il modello con solver liberi. Chiunque può rifare il calcolo.",
                 "Scrive grandi problemi di costo quasi come sulla carta. Per passare a un altro solver basta cambiare una parola.",
                 "Forte con le matrici e con le equazioni che cambiano nel tempo, come il riscaldamento o il riempimento di un serbatoio.",
                 "Mostra come reagisce un regolatore: segnali, limiti e ritardi, disegnati a blocchi.",
                 "Collega parti reali, come tubi, calore e cavi. Le equazioni tra le parti le prepara il programma."],
        "s": "Solver usati", "ex": "Esempio", "more": "Vedi tutti i confronti",
        "n": "Se i risultati coincidono, il calcolo è verificato. Non è la prova che un impianto reale si comporti come il modello.",
    },
    "pa": {
        "h": "ਇੱਕੋ ਸਵਾਲ ਕਈ ਪ੍ਰੋਗਰਾਮਾਂ ’ਚ ਕਿਉਂ?",
        "p": "ਇੱਕ ਪ੍ਰੋਗਰਾਮ ’ਚ ਗ਼ਲਤੀ ਹੋਵੇ ਤਾਂ ਦੂਜਾ ਵੱਖਰਾ ਨੰਬਰ ਦਿੰਦਾ, ਤੇ ਗ਼ਲਤੀ ਫੜੀ ਜਾਂਦੀ। ਨਾਲੇ ਹਰ ਪ੍ਰੋਗਰਾਮ ਦਾ ਆਪਣਾ ਕੰਮ ਆ।",
        "rows": ["ਅੰਕੜੇ ਪੜ੍ਹਦਾ, ਗ੍ਰਾਫ਼ ਬਣਾਉਂਦਾ ਤੇ ਮੁਫ਼ਤ ਹਿਸਾਬ ਲਾਉਂਦਾ। ਕੋਈ ਵੀ ਦੁਬਾਰਾ ਚਲਾ ਕੇ ਦੇਖ ਸਕਦਾ।",
                 "ਖ਼ਰਚਾ ਘਟਾਉਣ ਦੇ ਵੱਡੇ ਹਿਸਾਬ ਕਾਗ਼ਜ਼ ਵਾਂਗ ਲਿਖੇ ਜਾਂਦੇ। ਇੱਕ ਸ਼ਬਦ ਬਦਲੋ ਤਾਂ ਦੂਜਾ ਤਰੀਕਾ ਉਹੀ ਹਿਸਾਬ ਲਾ ਦਿੰਦਾ।",
                 "ਸਮੇਂ ਨਾਲ ਬਦਲਦੀਆਂ ਚੀਜ਼ਾਂ ਲਈ ਚੰਗਾ, ਜਿਵੇਂ ਗਰਮ ਹੋਣਾ ਜਾਂ ਟੈਂਕੀ ਭਰਨੀ।",
                 "ਦੱਸਦਾ ਕਿ ਮਸ਼ੀਨ ਨੂੰ ਕਾਬੂ ’ਚ ਰੱਖਣ ਵਾਲਾ ਯੰਤਰ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ।",
                 "ਅਸਲੀ ਪੁਰਜ਼ੇ ਜੋੜਦਾ: ਪਾਈਪਾਂ, ਗਰਮੀ, ਤਾਰਾਂ। ਵਿਚਕਾਰਲਾ ਹਿਸਾਬ ਪ੍ਰੋਗਰਾਮ ਆਪ ਬਣਾਉਂਦਾ।"],
        "s": "ਕਿਹੜੇ ਤਰੀਕੇ ਚੱਲੇ", "ex": "ਮਿਸਾਲ", "more": "ਸਾਰੀਆਂ ਪਰਖਾਂ ਦੇਖੋ",
        "n": "ਨੰਬਰ ਮਿਲਣ ਦਾ ਮਤਲਬ ਹਿਸਾਬ ਠੀਕ ਆ। ਇਹ ਸਬੂਤ ਨਹੀਂ ਕਿ ਅਸਲੀ ਮਸ਼ੀਨ ਵੀ ਬਿਲਕੁਲ ਏਦਾਂ ਹੀ ਚੱਲੂ।",
    },
}
CSS = """<style>.wy{margin:24px 0 0;border-top:1px solid #CBD5E1}.wy>div{display:grid;grid-template-columns:150px minmax(0,1fr) minmax(0,300px);gap:4px 32px;padding:16px 0;border-bottom:1px solid #CBD5E1;align-items:baseline}.wy dt{font-size:22px;font-weight:680;letter-spacing:-.02em}.wy dd{margin:0}.wy .sv{font-size:15px;color:#475569}.wy .sv b{display:block;color:#0F172A;font-weight:600}.wy a{display:inline-flex;align-items:center;min-height:44px;font-weight:600}.wyn{margin-top:14px;max-width:46em}.wyn a{display:inline-flex;align-items:center;min-height:44px;font-weight:600}@media(max-width:820px){.wy>div{grid-template-columns:minmax(0,1fr)}}</style>"""


def section(code):
    t = T[code]
    rows = "".join(f'<div><dt>{name}</dt><dd>{e(text)}<br><a href="{link}">{e(t["ex"])}<span style="position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)">, {name}</span></a></dd><dd class="sv"><b>{e(t["s"])}</b>{solvers}</dd></div>'
                   for (name, solvers, link), text in zip(ROWS, t["rows"], strict=True))
    return f'<section{" class=wrap" if code == "en" else ""} id="programs">{CSS}<h2>{e(t["h"])}</h2><p>{e(t["p"])}</p><dl class="wy">{rows}</dl><p class="wyn">{e(t["n"])} <a href="{CHECKS}">{e(t["more"])}</a></p></section>'


def readme():
    t = T["en"]
    rows = "\n".join(f"| [{n}]({link}) | {text} | {s} |" for (n, s, link), text in zip(ROWS, t["rows"], strict=True))
    return f"## {t['h']}\n\n{t['p']}\n\n| Program | What it is good for | {t['s']} |\n|---|---|---|\n{rows}\n\n{t['n']}"
