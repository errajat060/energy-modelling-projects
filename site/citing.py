"""What search engines, Google Scholar and link previews read: one record per page, made from the page itself.
Study pages and the paper also get a visible box with the citation. No DOI is claimed, because none is registered."""
import html
import json
import re

HOME = "https://errajat060.github.io/energy-modelling-projects/"
REPO = "https://github.com/errajat060/energy-modelling-projects"
DATE = "2027-01-01"  # first publication of the study pages and the working paper
ME = {"@type": "Person", "@id": HOME + "#me", "name": "Rajat Kumar", "url": HOME, "affiliation": {"@type": "CollegeOrUniversity", "name": "BTU Cottbus-Senftenberg"},
      "sameAs": ["https://orcid.org/0009-0009-8115-8099", "https://github.com/errajat060", "https://www.linkedin.com/in/rajat-k-914028201/", "https://www.researchgate.net/profile/Rajat-Kumar-88"]}
SITE = {"@type": "WebSite", "@id": HOME + "#site", "name": "Rajat Kumar: hydrogen and power system models", "url": HOME, "inLanguage": ["en", "de", "it", "pa"], "author": {"@id": HOME + "#me"}}
STATUS = {"en": "Working paper, not peer reviewed", "de": "Arbeitspapier, nicht begutachtet", "it": "Documento di lavoro, senza revisione tra pari", "pa": "ਵਰਕਿੰਗ ਪੇਪਰ, ਮਾਹਿਰਾਂ ਵੱਲੋਂ ਜਾਂਚਿਆ ਨਹੀਂ ਗਿਆ"}
BOX = {"en": ("Cite this page", "Mark the text to copy it. Please check the numbers in the code before you use them."),
       "de": ("Diese Seite zitieren", "Den Text zum Kopieren markieren. Bitte prüfen Sie die Zahlen im Code, bevor Sie sie verwenden."),
       "it": ("Citare questa pagina", "Selezionare il testo per copiarlo. Si prega di controllare i numeri nel codice prima di usarli."),
       "pa": ("ਇਸ ਪੰਨੇ ਦਾ ਹਵਾਲਾ", "ਕਾਪੀ ਕਰਨ ਲਈ ਲਿਖਤ ਚੁਣੋ।")}
HOMEWORD = {"en": "Home", "de": "Startseite", "it": "Pagina iniziale", "pa": "ਮੁੱਖ ਪੰਨਾ"}
CSS = ('<style>.cite{margin:34px 0 8px;border:1px solid #CBD5E1;border-radius:16px;background:#fff;color:#0F172A}.cite summary{display:flex;align-items:center;min-height:52px;padding:0 18px;cursor:pointer;font-weight:650}'
       '.cite div{padding:0 18px 16px}.cite p{margin:0 0 10px;overflow-wrap:anywhere}.cite pre{margin:0;padding:14px;border-radius:10px;background:#F1F5F9;color:#0F172A;font:400 14px/1.55 ui-monospace,Menlo,Consolas,monospace;white-space:pre-wrap;overflow-wrap:anywhere;user-select:all;-webkit-user-select:all}</style>')


def bib(path, title, url):
    key = "kumar2027" + re.sub(r"[^a-z0-9]", "", path.split("/")[0])
    return f"@misc{{{key},\n  author = {{Kumar, Rajat}},\n  title  = {{{title}}},\n  year   = {{2027}},\n  note   = {{Working paper, not peer reviewed}},\n  url    = {{{url}}}\n}}"


def describe(page):
    """Adds the record, the preview card and, on study pages, the citation tags and the citation box."""
    pick = lambda pattern: html.unescape(re.search(pattern, page)[1])
    url, title, text, lang = pick(r'rel="canonical" href="([^"]*)"'), pick(r"<title>([^<]*)"), pick(r'name="description" content="([^"]*)"'), pick(r'<html lang="(\w+)"')
    if not url.startswith(HOME):
        raise ValueError("the canonical address is not on the main website: " + url)
    path = url[len(HOME):]
    first = path.split("/")[0]
    study = first not in ("", "de", "it", "pa", "cv", "hub")
    head = ""
    if 'name="twitter:card"' not in page:
        head += '<meta name="twitter:card" content="summary_large_image">'
    if first == "cv" and 'hreflang="x-default"' not in page:
        head += "".join(f'<link rel="alternate" hreflang="{c}" href="{HOME}cv/{p}">' for c, p in (("en", ""), ("de", "de/"), ("it", "it/"), ("pa", "pa/"), ("x-default", "")))
    if path and "application/ld+json" not in page:
        about = {"url": url, "name": title, "description": text, "inLanguage": lang, "isPartOf": {"@id": SITE["@id"]}, "image": pick(r'property="og:image" content="([^"]*)"')}
        if first == "cv":
            item = {"@type": "ProfilePage", **about, "mainEntity": {"@id": ME["@id"]}}
        elif study:
            item = {"@type": ["Report", "TechArticle"], **about, "headline": title[:110], "author": {"@id": ME["@id"]}, "datePublished": DATE, "creativeWorkStatus": STATUS["en"], "isAccessibleForFree": True,
                    "license": "https://opensource.org/license/mit", "isBasedOn": {"@type": "SoftwareSourceCode", "name": "Code and data of the studies", "codeRepository": REPO, "license": "https://opensource.org/license/mit"}}
        else:
            item = {"@type": "CollectionPage", **about, "author": {"@id": ME["@id"]}}
        crumbs = [(HOMEWORD[lang], HOME + ("" if lang == "en" or not study else lang + "/")), (title, url)]
        trail = {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": n, "name": a, "item": b} for n, (a, b) in enumerate(crumbs, 1)]}
        record = json.dumps({"@context": "https://schema.org", "@graph": [item, ME, SITE, trail]}, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
        head += f'<script type="application/ld+json">{record}</script>'
    if study:
        # the cards come right after the main heading, so a screen reader hears them as level 2
        cut = page.find("<h2", page.index("</h1>")) if "<h2" in page[page.index("</h1>"):] else len(page)
        page = page[:cut].replace("<h3>", '<h3 aria-level="2">') + page[cut:]
        tag = lambda k, v: f'<meta name="citation_{k}" content="{html.escape(v, quote=True)}">'
        head += (tag("title", title) + tag("author", "Kumar, Rajat") + tag("author_institution", "BTU Cottbus-Senftenberg") + tag("author_orcid", "0009-0009-8115-8099")
                 + tag("publication_date", DATE.replace("-", "/")) + tag("language", lang) + tag("fulltext_html_url", url))
        name, hint = BOX[lang]
        plain = f"Kumar, R. (2027). {title.rstrip('.')}. {STATUS[lang]}. {url}"
        box = f'{CSS}<div class="w bt-sec"><details class="cite"><summary>{name}</summary><div><p>{html.escape(plain)}</p><pre>{html.escape(bib(path, title, url))}</pre><p style="margin:10px 0 0">{hint}</p></div></details></div>'
        if page.count("</main>") != 1:
            raise ValueError("a study page needs exactly one main part: " + url)
        page = page.replace("</main>", box + "</main>")
    return page.replace("</head>", head + "</head>", 1)
