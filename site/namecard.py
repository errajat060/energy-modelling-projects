"""The identity card behind the name in the top bar, in four languages.
The English home page has the same card in template.html, with one more button that compares the page with the code on GitHub."""

import re

GIT = "https://github.com/errajat060/energy-modelling-projects/"
CSS = (
    ".idc{position:fixed;margin:76px auto auto;width:min(560px,calc(100% - 24px));max-height:calc(100dvh - 92px);overflow:auto;padding:26px;border:0;border-radius:26px;background:var(--solid,#fff);color:var(--ink);font-size:16px;line-height:1.5;text-align:left}.idc *{box-sizing:border-box}"
    ".idc[open]{animation:idup .3s cubic-bezier(.2,.8,.3,1)}@keyframes idup{from{transform:translateY(26px) scale(.97);opacity:0}}.idc p{margin:0;max-width:none;color:var(--ink);font-size:16px}.idc h2,.idc h3{margin:0;color:var(--ink);letter-spacing:-.012em;line-height:1.3}.idc h2{font-size:25px}.idc h3{font-size:20px;margin:22px 0 4px}"
    "#idx{position:absolute;right:16px;top:16px;display:grid;place-items:center;width:44px;height:44px;padding:0;border:0;border-radius:12px;background:none;color:var(--ink);cursor:pointer}#idx:hover{background:color-mix(in srgb,var(--ink) 9%,transparent)}"
    ".idt{display:flex;align-items:center;gap:18px;padding-right:44px;margin-bottom:16px}.idt .h2s{flex:none;width:84px;height:60px}.idc .sym{list-style:none;margin:14px 0 0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:16px 18px}.sym li{display:flex;gap:12px;align-items:flex-start;margin:0;color:var(--acc)}.sym svg{flex:none;width:28px;height:28px;margin:0}.sym .unity,.sym .care{color:var(--amb)}.sym b{display:block;color:var(--ink);line-height:1.3}.sym span{display:block;color:var(--mute);font-size:15px;line-height:1.4}"
    ".idl{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px!important}.idc .idl a{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 14px;border-radius:22px;border:1px solid var(--line);background:none;color:var(--ink);text-decoration:none;font-weight:600;font-size:15px}.idc .idl a:hover{background:color-mix(in srgb,var(--ink) 9%,transparent)}.idl svg{flex:none;color:var(--acc)}.idc a:focus-visible,.idc button:focus-visible{outline:3px solid var(--acc);outline-offset:2px}.idc p b{overflow-wrap:anywhere}"
    "@media(max-width:480px){.idc{padding:20px}.idc .sym{gap:14px 12px}}@media(max-width:380px){.idc .sym{grid-template-columns:1fr}}@media(prefers-reduced-motion:reduce){.idc[open]{animation:none}}"
)

WORDS = {
    "en": dict(
        close="Close",
        role="Hydrogen and power system models",
        stands="What this website stands for:",
        sym=[
            ("Unity", "Good work needs other people."),
            ("Humanity", "Energy should serve everyone."),
            ("Solidarity", "We build better systems when people work together."),
            ("Care", "Energy choices should protect people and their homes."),
            ("Clean hydrogen", "The question behind most projects."),
            ("Climate", "Less CO<sub>2</sub> in steel, heat and power."),
            ("Open science", "Code, data and limits are public."),
            ("Checked numbers", "Solved again with other programs."),
        ],
        real="My real profiles",
        copied="A name can be copied. These four profiles and this address are mine:",
        proof="More proof",
        links=["Check report", "Automatic tests", "Source code", "One-page CV"],
        parents="Behind this work: my parents",
        thanks="I study in Germany, far from home. My courage comes from my mother and father. This work is dedicated to them.",
        page="Their page in Punjabi",
    ),
    "de": dict(
        close="Schließen",
        role="Modelle für Wasserstoff und Stromsysteme",
        stands="Wofür diese Website steht:",
        sym=[
            ("Zusammenhalt", "Gute Arbeit braucht andere Menschen."),
            ("Menschlichkeit", "Energie soll allen dienen."),
            ("Solidarität", "Gemeinsam bauen wir bessere Systeme."),
            ("Fürsorge", "Energie soll Menschen und ihr Zuhause schützen."),
            ("Sauberer Wasserstoff", "Die Frage hinter den meisten Projekten."),
            ("Klima", "Weniger CO<sub>2</sub> bei Stahl, Wärme und Strom."),
            ("Offene Wissenschaft", "Code, Daten und Grenzen sind öffentlich."),
            ("Geprüfte Zahlen", "Mit anderen Programmen erneut gelöst."),
        ],
        real="Meine echten Profile",
        copied="Einen Namen kann man kopieren. Diese vier Profile und diese Adresse gehören mir:",
        proof="Weitere Belege",
        links=[
            "Prüfbericht (Englisch)",
            "Automatische Tests",
            "Quellcode",
            "Lebenslauf",
        ],
        parents="Hinter dieser Arbeit: meine Eltern",
        thanks="Ich studiere in Deutschland, weit weg von zu Hause. Meinen Mut habe ich von meiner Mutter und meinem Vater. Diese Arbeit ist ihnen gewidmet.",
        page="Ihre Seite auf Punjabi",
    ),
    "it": dict(
        close="Chiudi",
        role="Modelli per idrogeno e sistemi elettrici",
        stands="I valori di questo sito:",
        sym=[
            ("Unione", "Un buon lavoro ha bisogno degli altri."),
            ("Umanità", "L’energia deve servire a tutti."),
            ("Solidarietà", "Insieme costruiamo sistemi migliori."),
            ("Cura", "L’energia deve proteggere le persone e le loro case."),
            ("Idrogeno pulito", "La domanda dietro la maggior parte dei progetti."),
            ("Clima", "Meno CO<sub>2</sub> in acciaio, calore ed elettricità."),
            ("Scienza aperta", "Codice, dati e limiti sono pubblici."),
            ("Numeri verificati", "Risolti di nuovo con altri programmi."),
        ],
        real="I miei veri profili",
        copied="Un nome si può copiare. Questi quattro profili e questo indirizzo sono miei:",
        proof="Altre prove",
        links=[
            "Rapporto di verifica (inglese)",
            "Test automatici",
            "Codice sorgente",
            "CV",
        ],
        parents="Dietro questo lavoro: i miei genitori",
        thanks="Studio in Germania, lontano da casa. Il mio coraggio viene da mia madre e da mio padre. Questo lavoro è dedicato a loro.",
        page="La loro pagina in punjabi",
    ),
    "pa": dict(
        close="ਬੰਦ ਕਰੋ",
        role="ਹਾਈਡ੍ਰੋਜਨ ਤੇ ਬਿਜਲੀ ਦੇ ਮਾਡਲ",
        stands="ਇਹ ਵੈੱਬਸਾਈਟ ਕਿਨ੍ਹਾਂ ਗੱਲਾਂ ਲਈ ਹੈ:",
        sym=[
            ("ਏਕਤਾ", "ਚੰਗੇ ਕੰਮ ਲਈ ਹੋਰ ਲੋਕਾਂ ਦਾ ਸਾਥ ਚਾਹੀਦਾ ਹੈ।"),
            ("ਇਨਸਾਨੀਅਤ", "ਊਰਜਾ ਸਾਰਿਆਂ ਦੇ ਕੰਮ ਆਵੇ।"),
            ("ਸਾਂਝ", "ਰਲ ਕੇ ਅਸੀਂ ਵਧੀਆ ਸਿਸਟਮ ਬਣਾਉਂਦੇ ਹਾਂ।"),
            ("ਪਰਵਾਹ", "ਊਰਜਾ ਲੋਕਾਂ ਤੇ ਉਨ੍ਹਾਂ ਦੇ ਘਰਾਂ ਦੀ ਰਾਖੀ ਕਰੇ।"),
            ("ਸਾਫ਼ ਹਾਈਡ੍ਰੋਜਨ", "ਬਹੁਤੇ ਪ੍ਰੋਜੈਕਟਾਂ ਪਿੱਛੇ ਇਹੀ ਸਵਾਲ ਹੈ।"),
            ("ਜਲਵਾਯੂ", "ਸਟੀਲ, ਗਰਮੀ ਤੇ ਬਿਜਲੀ ਵਿੱਚ ਘੱਟ CO<sub>2</sub>।"),
            ("ਖੁੱਲ੍ਹਾ ਵਿਗਿਆਨ", "ਕੋਡ, ਡਾਟਾ ਤੇ ਹੱਦਾਂ ਸਭ ਦੇ ਸਾਹਮਣੇ ਹਨ।"),
            ("ਪਰਖੇ ਹੋਏ ਅੰਕੜੇ", "ਹੋਰ ਪ੍ਰੋਗਰਾਮਾਂ ਨਾਲ ਦੁਬਾਰਾ ਹੱਲ ਕੀਤੇ।"),
        ],
        real="ਮੇਰੇ ਅਸਲੀ ਪ੍ਰੋਫ਼ਾਈਲ",
        copied="ਨਾਂ ਦੀ ਨਕਲ ਹੋ ਸਕਦੀ ਹੈ। ਇਹ ਚਾਰ ਪ੍ਰੋਫ਼ਾਈਲ ਤੇ ਇਹ ਪਤਾ ਮੇਰੇ ਹਨ:",
        proof="ਹੋਰ ਸਬੂਤ",
        links=["ਪਰਖ ਦੀ ਰਿਪੋਰਟ (ਅੰਗਰੇਜ਼ੀ)", "ਆਪਣੇ-ਆਪ ਚੱਲਦੇ ਟੈਸਟ", "ਕੋਡ", "ਸੀਵੀ"],
        parents="ਇਸ ਕੰਮ ਪਿੱਛੇ: ਮੇਰੇ ਮਾਤਾ ਜੀ ਤੇ ਪਿਤਾ ਜੀ",
        thanks="ਮੈਂ ਘਰ ਤੋਂ ਦੂਰ ਜਰਮਨੀ ਵਿੱਚ ਪੜ੍ਹਦਾ ਹਾਂ। ਮੇਰਾ ਹੌਸਲਾ ਮੇਰੇ ਮਾਤਾ ਜੀ ਤੇ ਪਿਤਾ ਜੀ ਤੋਂ ਆਉਂਦਾ ਹੈ। ਇਹ ਕੰਮ ਉਨ੍ਹਾਂ ਦੇ ਨਾਂ ਹੈ।",
        page="ਉਨ੍ਹਾਂ ਦਾ ਪੰਨਾ",
    ),
}


def card(code, base, sign, pictures, contacts, home, label):
    """pictures: the eight drawings of the list. home and label: the link to the homepage."""
    t = WORDS[code]
    rows = "".join(
        f"<li>{drawing}<div><b>{name}</b><span>{text}</span></div></li>"
        for drawing, (name, text) in zip(pictures, t["sym"], strict=True)
    )
    places = [
        GIT + "blob/main/CHECKS.md",
        GIT + "actions",
        GIT,
        f"{base}cv/" + ("" if code == "en" else code + "/"),
    ]
    proof = "".join(
        f'<a href="{to}">{name}</a>'
        for to, name in zip(places, t["links"], strict=True)
    )
    return (
        f'<dialog class="idc" id="idc" aria-labelledby="idn"><button type="button" id="idx" aria-label="{t["close"]}"><svg width="19" height="19" viewBox="0 0 18 18" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="m3 3 12 12M15 3 3 15"/></svg></button>'
        f'<div class="idt">{sign}<div><h2 id="idn" lang="en">Rajat Kumar</h2><p>{t["role"]}</p></div></div><p>{t["stands"]}</p><ul class="sym">{rows}</ul>'
        f'<h3>{t["real"]}</h3><p>{t["copied"]} <b>errajat060.github.io/energy-modelling-projects</b></p><p class="idl">{contacts}</p>'
        f'<h3>{t["proof"]}</h3><p class="idl">{proof}</p><h3>{t["parents"]}</h3><p>{t["thanks"]}</p>'
        f'<p class="idl"><a href="{base}pa/">{t["page"]}</a><a class="idh" href="{home}">{label}</a></p></dialog>'
    )


def pictures(page, four, plain):
    """The eight drawings: the four symbols of the top bar and the other four of the English card."""
    more = re.findall(
        r"<svg.*?</svg>",
        page.split('<ul class="sym">', 1)[1].split("</ul>", 1)[0],
        re.S,
    )[-4:]
    return [plain(x) for x in re.findall(r"<svg.*?</svg>", four, re.S)] + more
