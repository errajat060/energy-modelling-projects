"""Every entry has exactly one main topic, so the topics add up to the total. Italy is counted across the topics."""
import html

ORDER = ("hydrogen", "thermal", "power")
# Studies that are not mainly about making, moving or using hydrogen. Everything else without its own topic is hydrogen.
THERMAL = {"C06", "C22", "C27", "hydrogen-compression-staging", "TC-01", "TC-02", "TC-03", "TC-04"}
POWER = {"C13", "C18", "C20", "C26", "C29", "C30", "wind", "battery-vs-hydrogen-storage", "P34"}
ITALY = {"C04", "C05", "C09", "C10", "C14", "C15", "C19", "C20", "C24", "C25", "C35", "italy-h2-valley-rail-refueling-opt", "P29", "P30", "italy-solar", "italy-rail", "italy-bus", "italy-vessel", "italy-water", "puglia", "lombardy"}

W = {
    "en": {"hydrogen": ("Hydrogen", "Making hydrogen, moving it, storing it and using it."), "thermal": ("Thermal", "Heat balances, waste heat, metal hydrides and temperature."),
           "power": ("Power", "Power plants, wind, storage and the power market."), "italy": ("Italy", "Trains, buses, solar power and hydrogen valleys. These entries are also counted in their topic."),
           "topic": "By topic", "type": "By type", "sum": "{h} + {t} + {p} = {n}. The {i} entries about Italy are part of these.", "project": "project", "company": "question from a public project", "thermo": "metal hydride study", "germany": "Germany study", "site": "site", "model": "small model", "case": "real project by another company"},
    "de": {"hydrogen": ("Wasserstoff", "Wasserstoff herstellen, transportieren, speichern und nutzen."), "thermal": ("Wärme", "Wärmebilanzen, Abwärme, Metallhydride und Temperatur."),
           "power": ("Strom", "Kraftwerke, Wind, Speicher und der Strommarkt."), "italy": ("Italien", "Züge, Busse, Solarstrom und Wasserstofftäler. Diese Beiträge zählen auch bei ihrem Thema mit."),
           "topic": "Nach Themen", "type": "", "sum": "{h} + {t} + {p} = {n}. Die {i} Beiträge zu Italien sind darin enthalten.", "project": "Projekt", "company": "Frage aus einem öffentlichen Projekt", "thermo": "Studie zu Metallhydriden", "germany": "Studie zu Deutschland", "site": "Standort", "model": "kleines Modell", "case": "echtes Projekt eines anderen Unternehmens"},
    "it": {"hydrogen": ("Idrogeno", "Produrre, trasportare, stoccare e usare l’idrogeno."), "thermal": ("Calore", "Bilanci termici, calore di scarto, idruri metallici e temperatura."),
           "power": ("Elettricità", "Centrali, eolico, accumulo e mercato elettrico."), "italy": ("Italia", "Treni, autobus, fotovoltaico e valli dell’idrogeno. Questi contenuti sono contati anche nel loro tema."),
           "topic": "Per tema", "type": "", "sum": "{h} + {t} + {p} = {n}. I {i} contenuti sull’Italia sono già compresi.", "project": "progetto", "company": "domanda da un progetto pubblico", "thermo": "studio sugli idruri metallici", "germany": "studio sulla Germania", "site": "sito", "model": "piccolo modello", "case": "progetto reale di un’altra azienda"},
    "pa": {"hydrogen": ("ਹਾਈਡ੍ਰੋਜਨ", "ਹਾਈਡ੍ਰੋਜਨ ਬਣਾਉਣੀ, ਲੈ ਕੇ ਜਾਣੀ, ਸਾਂਭਣੀ ਤੇ ਵਰਤਣੀ।"), "thermal": ("ਗਰਮੀ", "ਗਰਮੀ ਦਾ ਹਿਸਾਬ, ਬਚੀ ਹੋਈ ਗਰਮੀ ਤੇ ਤਾਪਮਾਨ।"),
           "power": ("ਬਿਜਲੀ", "ਬਿਜਲੀ ਘਰ, ਹਵਾ, ਬੈਟਰੀ ਤੇ ਬਿਜਲੀ ਦੀ ਮੰਡੀ।"), "italy": ("ਇਟਲੀ", "ਰੇਲਾਂ, ਬੱਸਾਂ ਤੇ ਸੂਰਜ ਦੀ ਬਿਜਲੀ। ਇਹ ਉੱਪਰਲੀ ਗਿਣਤੀ ਵਿੱਚ ਵੀ ਨੇ।"),
           "topic": "ਵਿਸ਼ੇ", "type": "", "sum": "{h} + {t} + {p} = {n}। ਇਟਲੀ ਦੇ {i} ਕੰਮ ਇਨ੍ਹਾਂ ਵਿੱਚ ਹੀ ਨੇ।", "project": "ਪ੍ਰੋਜੈਕਟ", "company": "ਕੰਪਨੀ ਦੇ ਕੰਮ ’ਚੋਂ ਸਵਾਲ", "thermo": "ਧਾਤ ਤੇ ਹਾਈਡ੍ਰੋਜਨ", "germany": "ਜਰਮਨੀ", "site": "ਥਾਂ", "model": "ਛੋਟਾ ਮਾਡਲ", "case": "ਹੋਰ ਕੰਪਨੀ ਦਾ ਪ੍ਰੋਜੈਕਟ"},
}


def topic(key, own=None):
    return own or ("thermal" if key in THERMAL else "power" if key in POWER else "hydrogen")


def count(entries):
    """entries: (key, topic, kind, link, name)"""
    out = {t: sum(e[1] == t for e in entries) for t in ORDER}
    return {**out, "italy": sum(e[0] in ITALY for e in entries)}


def counters(entries, code):
    n = count(entries)
    return "".join(f'<li class="tp {t}"><a href="#topic-{t}"><b>{n[t]}</b> {html.escape(W[code][t][0])}</a></li>' for t in (*ORDER, "italy"))


def total(entries, code):
    n = count(entries)
    return W[code]["sum"].format(h=n["hydrogen"], t=n["thermal"], p=n["power"], n=len(entries), i=n["italy"])


def groups(entries, code):
    """(topic, name, text, items); an item is a list entry with its kind and a link to Italy or back to its topic."""
    w, esc = W[code], html.escape
    def item(e, here):
        key, top, kind, link, name = e
        other = "italy" if here != "italy" and key in ITALY else top if here == "italy" else ""
        cross = f' <a class="x" href="#topic-{other}">{esc(w[other][0])}</a>' if other else ""
        title = f'<a href="{esc(link, quote=True)}">{esc(name)}</a>' if link else f"<b>{esc(name)}</b>"
        return f'<li>{title}<small>{esc(w[kind])}{cross}</small></li>'
    for t in (*ORDER, "italy"):
        rows = [e for e in entries if (e[0] in ITALY if t == "italy" else e[1] == t)]
        yield t, w[t][0], w[t][1], "".join(item(e, t) for e in rows), len(rows)
