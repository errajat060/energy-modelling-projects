"""The toolbar of the hub, the same as on the home page, and the bar that answers questions or passes them to Google."""
import re
from pathlib import Path

import namecard

LINE = '<svg width="{0}" height="{0}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{1}"/></svg>'
MENU, GLASS = "M4 7h16M4 12h16M4 17h16", "M10.2 4a6.200 6.200 0 1 0 0 12.400 6.200 6.200 0 0 0 0-12.400M15 15l5 5"
SUN = "M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8M12 2.500v2M12 19.500v2M2.500 12h2M19.500 12h2M5.300 5.300l1.400 1.400M17.300 17.300l1.400 1.400M18.700 5.300l-1.400 1.400M6.700 17.300l-1.400 1.400"
MIC = "M12 3a3 3 0 0 0-3 3v5a3 3 0 0 0 6 0V6a3 3 0 0 0-3-3M5.500 11a6.500 6.500 0 0 0 13 0M12 17.500V21"
OUT, DOWN = "M14 4h6v6M20 4l-9 9M18 14v6H4V6h6", "m6 9 6 6 6-6"
# the GitHub mark, only as a link to my own profile
MARK = '<svg width="23" height="23" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">' + re.search(r"<path[^>]*/>", (Path(__file__).parent / "icons/github.svg").read_text())[0] + "</svg>"
GITHUB = {"en": "My GitHub profile", "de": "Mein GitHub-Profil", "it": "Il mio profilo GitHub", "pa": "ਮੇਰੀ GitHub ਪ੍ਰੋਫ਼ਾਈਲ"}


def github(code, name="ico"):
    """The button with the GitHub mark in the top bar. It opens my profile."""
    return f'<a class="{name} gh" href="https://github.com/errajat060" aria-label="{GITHUB[code]}" title="{GITHUB[code]}">{MARK}</a>'


# the name in the top bar: a click slides the four symbols out to its right, inside the bar, and opens the identity card. When the card closes, they slide back.
WHO = (".nav .who{position:relative;flex:none;margin:0 auto 0 0}.nav .who>summary{justify-content:flex-start;min-height:44px;margin:0 0 0 -6px;padding:0 6px;border-radius:10px;cursor:pointer;list-style:none}.nav .who>summary::-webkit-details-marker{display:none}.nav .who>summary:hover{background:color-mix(in srgb,var(--ink) 8%,transparent)}"
       ".nav .who>.brand{display:flex;align-items:center;gap:8px;margin-right:0;font-size:19px;font-weight:700}@media(max-width:760px){.nav .who>.brand{gap:6px;font-size:16px}}"
       ".four,.four .brand-symbols{display:flex;align-items:center;gap:10px}.four{position:absolute;left:100%;top:50%;transform:translateY(-50%);padding-left:10px;color:var(--amb,#B45309)}.nav .four svg{flex:none;width:26px;height:26px;margin:0}.four .unity,.four .care{color:var(--amb,#B45309)}.four .solidarity{color:var(--acc,#0F766E)}"
       ".who[open]>.four{animation:out .5s cubic-bezier(.2,.8,.2,1)}.who.bye>.four{animation:back .32s ease-in both}@keyframes out{from{clip-path:inset(-20px 100% -20px 0);transform:translate(-26px,-50%)}to{clip-path:inset(-20px 0 -20px 0);transform:translateY(-50%)}}@keyframes back{from{clip-path:inset(-20px 0 -20px 0);transform:translateY(-50%)}to{clip-path:inset(-20px 100% -20px 0);transform:translate(-26px,-50%)}}"
       # the symbols need the place of the sections, and on a phone the place of the buttons
       ".nav .dock,.nav .w>*,.nav .wrap>*{transition:opacity .2s}.nav:has(.who[open]:not(.bye)) .dock{opacity:0}@media(max-width:520px){.nav:has(.who[open]:not(.bye)) :is(.w,.wrap)>:not(.who){opacity:0}}"
       # the bar stays bright behind the open card
       "#idc::backdrop{background:linear-gradient(transparent 65px,rgba(2,6,23,.5) 65px)}@media(prefers-reduced-motion:reduce){.who>.four{animation:none!important}.nav .dock,.nav .w>*,.nav .wrap>*{transition:none}}")

BAR = """
.nav{position:sticky;top:0;z-index:20;padding:0;border-bottom:1px solid var(--line);background:color-mix(in srgb,var(--bg) 88%,transparent);backdrop-filter:blur(16px) saturate(170%);-webkit-backdrop-filter:blur(16px) saturate(170%)}.nav .w{display:flex;flex-wrap:nowrap;align-items:center;gap:6px;min-height:64px}
.brand{margin-right:0;min-height:44px;font-size:19px;letter-spacing:-.02em;white-space:nowrap}.brand .h2s{width:32px;height:auto}
.dock{display:flex}.dock a,.drop summary,.ico{display:flex;align-items:center;gap:6px;min-height:44px;padding:0 10px;border:0;border-radius:10px;background:none;color:var(--ink);font-size:15px;font-weight:550;text-decoration:none;white-space:nowrap}.dock a:hover,.drop summary:hover,.drop[open] summary,.ico:hover{background:color-mix(in srgb,var(--ink) 9%,transparent)!important;box-shadow:none!important}.dock svg{width:16px;height:16px;color:var(--acc)}.ico{min-width:44px;justify-content:center;padding:0}
.cv{display:inline-flex;align-items:center;min-height:44px;padding:0 15px;border-radius:21px;background:#115E59;color:#fff;font-weight:650;text-decoration:none;box-shadow:inset 0 1px 1px rgba(255,255,255,.5)}.cv:hover{background:#0B4F4A}
.drop{position:relative}.drop summary{list-style:none;cursor:pointer;min-width:44px;justify-content:center}.drop summary::-webkit-details-marker{display:none}.drop nav{position:absolute;right:0;top:54px;width:min(264px,82vw);max-height:calc(100dvh - 90px);overflow:auto;padding:8px;border-radius:16px;background:var(--solid);border:1px solid var(--line);box-shadow:0 24px 50px -18px rgba(0,0,0,.55)}.drop nav a{display:flex;align-items:center;gap:13px;min-height:46px;padding:0 13px;border-radius:10px;color:var(--ink);text-decoration:none;font-weight:550}.drop nav a:hover,.drop nav a[aria-current]{background:color-mix(in srgb,var(--acc) 15%,transparent)}.drop nav svg{flex:none}.drop nav svg:not(.fl){color:var(--acc)}.drop hr{border:0;border-top:1px solid var(--line);margin:7px 12px}.fl{width:26px;height:18px;flex:none;border-radius:3px}.mcv{display:none!important}
.tabs{display:none}@media(max-width:1180px){.dock{display:none}}@media(max-width:760px){.langs .ln{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}.nav .cv{display:none}.mcv{display:flex!important}.nav .w{gap:0;padding:0 8px 0 12px}.brand{font-size:16px;gap:6px}.brand .h2s{width:26px}.drop summary{padding:0 6px;gap:3px}
.tabs{position:fixed;z-index:20;left:12px;right:12px;bottom:calc(10px + env(safe-area-inset-bottom));display:grid;grid-template-columns:repeat(5,1fr);padding:5px 6px;border-radius:30px;border:1px solid var(--line);background:color-mix(in srgb,var(--solid) 94%,transparent);backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px)}.tabs a{display:grid;justify-items:center;align-content:center;gap:3px;min-height:56px;border-radius:24px;color:var(--ink);text-decoration:none;font-size:12px;font-weight:600;line-height:1}.tabs a:active{background:color-mix(in srgb,var(--ink) 10%,transparent)}body{padding-bottom:96px}.drop nav{max-height:calc(100dvh - 172px)}}
@media(max-width:379px){.ico.gh:has(~#th){display:none}}@media(max-width:350px){.brand{font-size:15px}.ico,.drop summary{min-width:40px;padding:0 2px}}
"""
CSS = BAR + namecard.CSS + """.askbox{position:relative;z-index:6;border-radius:26px;padding:22px}.askbox h1{font-size:clamp(28px,4vw,42px)}.askbox>p{margin-top:8px;max-width:76ch}.askbox form{display:flex;gap:8px;max-width:none;margin-top:16px;padding:6px;border:1px solid var(--line);border-radius:30px;background:var(--solid);flex-wrap:nowrap}.askbox form:focus-within{border-color:var(--acc);box-shadow:0 0 0 1px var(--acc)}.askbox form>svg{align-self:center;margin-left:12px;color:var(--acc);flex:none}#q{border:0;background:none;outline:0;min-height:48px;padding:0 8px;font-size:17px;-webkit-appearance:none;appearance:none}#q::placeholder{color:var(--mute);opacity:1}#q::-webkit-search-cancel-button{display:none}
.pill{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:48px;padding:0 20px;border-radius:24px;font-weight:650;text-decoration:none;white-space:nowrap}#goo{border:1px solid var(--line);color:var(--ink)}#goo:hover{border-color:var(--mute);background:color-mix(in srgb,var(--ink) 9%,transparent)}#mic{position:relative;flex:none;width:48px;height:48px;padding:0;border:0;border-radius:50%;display:grid;place-items:center;color:#fff;background:#0B1222;isolation:isolate}#mic::before{content:"";position:absolute;inset:0;z-index:-2;border-radius:50%;background:conic-gradient(#22D3EE,#34D399,#FBBF24,#FB7185,#818CF8,#22D3EE)}#mic::after{content:"";position:absolute;inset:3px;z-index:-1;border-radius:50%;background:#0B1222}#mic:hover::before,#mic:focus-visible::before,#mic[aria-pressed=true]::before{animation:turn 1.6s linear infinite;box-shadow:0 0 18px #22D3EE88}@keyframes turn{to{transform:rotate(1turn)}}
#sug{position:absolute;z-index:12;left:22px;right:22px;margin-top:8px;padding:8px;border-radius:22px;max-height:min(420px,56dvh);overflow:auto;background:var(--solid);border:1px solid var(--line);box-shadow:0 24px 50px -18px rgba(0,0,0,.6)}#sug button{display:block;width:100%;min-height:52px;padding:9px 13px;border:0;border-radius:14px;background:none;text-align:left;font-weight:600;line-height:1.35}#sug button span{display:block;color:var(--mute);font-weight:400;font-size:14px}#sug button:hover,#sug button:focus-visible{background:color-mix(in srgb,var(--acc) 15%,transparent)!important;box-shadow:none!important;outline-offset:-2px}#sug p{padding:8px 13px;color:var(--mute);font-size:14px}
#say:empty{min-height:0;margin:0!important}.jump{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}.jump a{display:inline-flex;align-items:center;min-height:44px;padding:0 15px;border:1px solid var(--line);border-radius:22px;color:var(--ink);text-decoration:none;font-size:15px;font-weight:550}.jump a:hover{border-color:var(--acc)}
@media(max-width:620px){.askbox{padding:18px 14px}.askbox form{flex-wrap:wrap;border-radius:26px}#q{flex:1 1 calc(100% - 130px);min-width:0}.pill{flex:1}#sug{left:14px;right:14px}}
#voice{position:fixed;z-index:30;left:50%;bottom:calc(22px + env(safe-area-inset-bottom));transform:translateX(-50%);width:min(560px,calc(100% - 24px));padding:14px 16px 16px;border-radius:30px;background:#0B1222;color:#F1F5F9;border:1px solid #94A3B855;box-shadow:0 0 0 1px #22D3EE33,0 24px 70px -12px #000,0 0 60px -10px #22D3EE66;animation:rise .35s cubic-bezier(.2,1.3,.4,1)}@keyframes rise{from{opacity:0;transform:translateX(-50%) translateY(30px) scale(.94)}}#wave{display:block;width:100%;height:96px}#voice div{display:flex;align-items:center;gap:12px}#voice p{flex:1;min-width:0;font-size:16px;line-height:1.4;max-height:4.3em;overflow:auto;overflow-wrap:anywhere}#voice small{display:block;color:#A9B6C8;font-size:13px}#hush{flex:none;background:#B91C1C;color:#fff;border:0;border-radius:24px;min-height:48px;padding:0 20px;font-weight:650}#hush:hover{background:#991B1B!important}@media(max-width:760px){#voice{bottom:calc(92px + env(safe-area-inset-bottom))}}
.home2{display:flex;align-items:center;justify-content:center;gap:12px;flex-wrap:wrap;padding:20px;border-radius:22px;color:var(--ink);font-weight:650;font-size:18px;text-decoration:none}.home2 svg{width:46px;height:46px;color:var(--amb)}.home2:hover{border-color:var(--acc)}
article p.mv-name{color:var(--acc);-webkit-text-stroke:0;background:none;font-size:22px}
.more summary::-webkit-details-marker{display:none}.more summary::after{content:"";flex:none;width:7px;height:7px;margin-left:9px;border:solid currentColor;border-width:0 2px 2px 0;transform:translateY(-2px) rotate(45deg)}.more[open] summary::after{transform:translateY(2px) rotate(225deg)}.more summary{list-style:none;display:flex;align-items:center;min-height:44px;color:var(--acc);font-weight:600;font-size:15px;cursor:pointer}.more ul,.more .calc{margin-bottom:10px}article .more{margin:0 0 10px}.src li a{display:inline-flex;align-items:center;min-height:40px;padding:0!important}
@media(max-width:760px){.grid{display:flex;overflow-x:auto;scroll-snap-type:x proximity;overscroll-behavior-x:contain;gap:12px;margin-inline:-16px;padding:2px 16px 14px;scrollbar-width:thin}.grid article{flex:0 0 min(84vw,350px);scroll-snap-align:center}}
@media(forced-colors:active){#mic{border:1px solid ButtonText}}
"""


def line(path, size=22):
    return LINE.format(size, path)


def up(links):
    """Links of the home page, seen from the folder of the hub."""
    return re.sub(r'href="(?!https?:|\.\./)(?:\./)?([^"]*)"', r'href="../\1"', links)


def plain(drawing):
    """A drawing without its own name, for a link that already has one."""
    return re.sub(r"<title>.*?</title>", "", re.sub(r' role="img" aria-label="[^"]*"', ' aria-hidden="true"', drawing))


def who(sign, four):
    """The name and the four symbols that it shows."""
    return f'<details class="who"><summary class="brand">{sign}<span lang="en">Rajat Kumar</span></summary><div class="four">{plain(four)}</div></details>'


def toolbar(sign, big, hand, ring, four, page, dock, tabs, tools, contacts, switch, flag, icon, pictures):
    """Header and bottom bar. The name shows the four symbols and the identity card."""
    top = "".join(f'<a href="../#{to}">{name}</a>' for _, name, to in dock)
    menu = "".join(f'<a href="../#{to}">{icon(pictures[k], 20)}{name}</a>' for k, name, to in dock) + "<hr>" + "".join(
        f'<a href="./" aria-current="page">{icon(pictures[k], 20)}{name}</a>' if k == "hub" else f'<a href="../{to}">{icon(pictures[k], 20)}{name}</a>' for k, name, to in tools) + "<hr>" + contacts
    head = (f'<header class="nav"><div class="w">{who(sign, four)}'
            f'<nav class="dock" aria-label="Sections of the homepage">{top}</nav><a class="cv" href="../cv/">CV</a>'
            f'<details class="drop langs"><summary title="Change language">{flag}<span class="ln">English</span>{line(DOWN, 14)}</summary><nav aria-label="Language">{up(switch)}</nav></details>'
            f'{github("en")}<button id="th" class="ico" type="button" aria-label="Light colours">{line(SUN)}</button><button id="find" class="ico" type="button" aria-label="Search or ask">{line(GLASS)}</button>'
            f'<details class="drop"><summary aria-label="Menu with sections and profiles">{line(MENU)}</summary><nav aria-label="All links"><a class="mcv" href="../cv/">{line("M6 3h8l5 5v13H6zM9 12h7M9 16h7", 20)}CV on one page</a>{menu}</nav></details></div></header>')
    foot = '<nav class="tabs" aria-label="Sections, bottom bar">' + "".join(f'<a href="../#{to}">{icon(pictures[k], 23)}<span>{name}</span></a>' for k, name, to in tabs) + "</nav>" + namecard.card("en", "../", big, namecard.pictures(page, four, plain), contacts, "../", "Homepage")
    back = f'<a class="home2 glass" href="../">{plain(hand)}<span>Back to the homepage</span>{plain(ring)}</a>'
    return head, foot, back


ASK = (f'<form role="search">{line(GLASS)}<input id="q" type="search" aria-label="Search this website or ask anything" placeholder="Search or ask anything" autocomplete="off" maxlength="200" enterkeyhint="search">'
       f'<button id="mic" type="button" aria-label="Speak your question" aria-pressed="false" hidden>{line(MIC)}</button>'
       f'<button class="go pill">Ask</button><a id="goo" class="pill" href="https://www.google.com/" target="_blank" rel="noopener noreferrer" aria-label="Ask Google, opens a new tab">Google{line(OUT, 17)}</a></form>'
       '<div id="sug" hidden></div>')
VOICE = ('<div id="voice" role="group" aria-label="Voice" hidden><canvas id="wave" aria-hidden="true"></canvas><div><p><small id="mode"></small><span id="heard" aria-live="polite"></span></p>'
         '<button id="hush" type="button">Stop</button></div></div>')


# the same bar on the German, Italian and Punjabi pages and on the English study pages
WORDS = {
    "en": dict(dock=["Home", "Prices", "Projects", "Industry", "Skills", "Checks", "Contact"], cv="CV", page="CV on one page", lang="Change language", menu="Menu with sections and profiles", links="All links", find="Search or ask", parts="Sections", low="Sections, bottom bar", home="Homepage", name="English", tools=["Interactive hub", "Calculate your plant", "Choose your hours", "Follow the hydrogen"]),
    "de": dict(dock=["Start", "Preise", "Projekte", "Industrie", "Können", "Prüfung", "Kontakt"], cv="Lebenslauf", page="Lebenslauf auf einer Seite", lang="Sprache wechseln", menu="Menü mit Abschnitten und Profilen", links="Alle Links", find="Suchen, fragen oder sprechen", parts="Abschnitte", low="Abschnitte, untere Leiste", home="Startseite", name="Deutsch", tools=["Fragen und ausprobieren", "Anlage berechnen", "", "Dem Wasserstoff folgen (Englisch)"]),
    "it": dict(dock=["Inizio", "Prezzi", "Progetti", "Industria", "Competenze", "Verifiche", "Contatto"], cv="CV", page="CV in una pagina", lang="Cambia lingua", menu="Menu con sezioni e profili", links="Tutti i link", find="Cerca, chiedi o parla", parts="Sezioni", low="Sezioni, barra in basso", home="Pagina iniziale", name="Italiano", tools=["Chiedi e prova", "Calcola il tuo impianto", "", "Segui l’idrogeno (in inglese)"]),
    "pa": dict(dock=["ਸ਼ੁਰੂ", "ਭਾਅ", "ਪ੍ਰੋਜੈਕਟ", "ਕੰਪਨੀਆਂ", "ਹੁਨਰ", "ਪਰਖ", "ਸੰਪਰਕ"], cv="ਸੀਵੀ", page="ਇੱਕ ਸਫ਼ੇ ਦੀ ਸੀਵੀ", lang="ਭਾਸ਼ਾ ਬਦਲੋ", menu="ਮੀਨੂ", links="ਸਾਰੇ ਲਿੰਕ", find="ਲੱਭੋ, ਪੁੱਛੋ ਜਾਂ ਬੋਲੋ", parts="ਹਿੱਸੇ", low="ਹੇਠਲੀ ਪੱਟੀ", home="ਮੁੱਖ ਪੰਨਾ", name="ਪੰਜਾਬੀ", tools=["ਬੋਲ ਕੇ ਪੁੱਛੋ", "ਮਸ਼ੀਨ ਦਾ ਹਿਸਾਬ"]),
}
KEYS = ["home", "prices", "projects", "industry", "skills", "checks", "contact"]
LIGHT = ":root{--acc:#0F766E;--amb:#B45309;--solid:#fff;--mute:#475569}" + BAR + namecard.CSS + "header.nav{display:block;padding-block:0}.brand{display:flex;align-items:center;gap:8px;color:var(--ink);font-weight:700;text-decoration:none}.nav a:focus-visible,.nav summary:focus-visible,.tabs a:focus-visible{outline:3px solid #0369A1;outline-offset:2px}html{scroll-padding-top:84px}.nav .w{max-width:1280px;padding-inline:20px}@media(max-width:760px){.nav .w{padding:0 8px 0 12px}.reading .tabs{display:none}}:lang(pa) .tabs a{font-size:14px;line-height:1.2}:lang(pa) .dock a{font-size:16px}"


def page_bar(code, base, own, sign, big, four, page, contacts, flag, icon, pictures):
    """Header and bottom bar. own: this page is the start page of its language, so the links stay on the page."""
    t, home = WORDS[code], base if code == "en" else f"{base}{code}/"
    places = (["top", "year", "work", "companies", "skills", "how", "write"] if code == "en" else ["main", "prices", "projects", "companies", "", "checks", "contact"])
    at = lambda i: f"{base}cv/{code}/" if not places[i] else ("" if own else home) + "#" + places[i]
    cv = f"{base}cv/" + ("" if code == "en" else code + "/")
    hub = f"{base}hub/" + ("" if code == "en" else f"#lang={code}")
    dock = "".join(f'<a href="{at(i)}">{name}</a>' for i, name in enumerate(t["dock"]))
    links = [("hub", hub, 0), ("plant", f"{base}plant/" + ("" if code == "en" else code + "/"), 0), ("months", base + "#mine", 1), ("guess", base + "#guess", 1)]
    tools = "".join(f'<a href="{to}"{" hreflang=en" if english and code != "en" else ""}>{icon(pictures[k], 20)}{name}</a>' for (k, to, english), name in zip(links, t["tools"]) if name)
    menu = "".join(f'<a href="{at(i)}">{icon(pictures[k], 20)}{t["dock"][i]}</a>' for i, k in enumerate(KEYS)) + "<hr>" + tools + "<hr>" + contacts
    go = base if own else home  # a link in the identity card leads to the homepage of the language, and from there to the English one
    head = (f'<header class="nav"><div class="w">{who(sign, four)}'
            f'<nav class="dock" aria-label="{t["parts"]}">{dock}</nav><a class="cv" href="{cv}">{t["cv"]}</a>'
            f'<details class="drop langs"><summary aria-label="{t["lang"]}" title="{t["lang"]}">{flag(code)}<span class="ln">{t["name"]}</span>{line(DOWN, 14)}</summary><nav aria-label="{t["lang"]}">@SWITCH@</nav></details>'
            f'{github(code)}<a class="ico" href="{hub}" aria-label="{t["find"]}" title="{t["find"]}">{line(GLASS)}</a>'
            f'<details class="drop"><summary aria-label="{t["menu"]}">{line(MENU)}</summary><nav aria-label="{t["links"]}"><a class="mcv" href="{cv}">{line("M6 3h8l5 5v13H6zM9 12h7M9 16h7", 20)}{t["page"]}</a>{menu}</nav></details></div></header>')
    foot = f'<nav class="tabs" aria-label="{t["low"]}">' + "".join(f'<a href="{at(i)}">{icon(pictures[KEYS[i]], 23)}<span>{t["dock"][i]}</span></a>' for i in (0, 1, 2, 4, 6)) + "</nav>"
    foot += namecard.card(code, base, big, namecard.pictures(page, four, plain), contacts, go, t["home"] if not own else WORDS["en"]["home"] + " (English)")
    return head, foot


CLOSE = "<script>document.addEventListener('click',e=>document.querySelectorAll('.nav .drop[open]').forEach(d=>{if(!d.contains(e.target)||e.target.closest('.drop nav a'))d.open=false}));document.addEventListener('keydown',e=>{if(e.key==='Escape')document.querySelectorAll('.nav .drop[open]').forEach(d=>{d.open=false;d.firstElementChild.focus()})})</script>"
