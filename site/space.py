"""Less empty space: long lists are folded and cards stand in rows that slide. Nothing is removed from the pages."""
import re

WORDS = {
    "en": dict(h="{n} more studies", p="Eleven groups. Open the one that interests you.", more="Show {n} more", back="Previous cards", next="Next cards", links="More links and voices"),
    "de": dict(h="{n} weitere Studien", p="Elf Gruppen. Öffnen Sie die, die Sie interessiert.", more="{n} weitere zeigen", back="Vorige Karten", next="Nächste Karten", links="Mehr Links und Stimmen"),
    "it": dict(h="Altri {n} studi", p="Undici gruppi. Aprite quello che vi interessa.", more="Mostra altri {n}", back="Schede precedenti", next="Schede successive", links="Altri link e voci"),
    "pa": dict(h="{n} ਹੋਰ ਅਧਿਐਨ", p="ਗਿਆਰਾਂ ਹਿੱਸੇ ਨੇ। ਜਿਹੜਾ ਪੜ੍ਹਨਾ ਹੋਵੇ, ਉਹ ਖੋਲ੍ਹੋ।", more="{n} ਹੋਰ ਵੇਖੋ", back="ਪਿਛਲੇ ਕਾਰਡ", next="ਅਗਲੇ ਕਾਰਡ", links="ਹੋਰ ਲਿੰਕ ਤੇ ਆਵਾਜ਼ਾਂ"),
}
GROUPS = ("companies", "companies-2", "companies-3", "companies-4", "companies-5", "companies-6", "companies-7", "companies-8", "hydrides", "germany", "batch")

CSS = """<style>
.fold>summary,.rest>summary,.morec>summary{display:flex;align-items:center;gap:12px;cursor:pointer;list-style:none}.fold>summary::-webkit-details-marker,.rest>summary::-webkit-details-marker,.morec>summary::-webkit-details-marker{display:none}
.fold>summary::after,.rest>summary::after,.morec>summary::after{content:"";flex:none;width:9px;height:9px;margin:-4px 8px 0 auto;border:solid #0F766E;border-width:0 2.5px 2.5px 0;transform:rotate(45deg);transition:transform .2s}.fold[open]>summary::after,.rest[open]>summary::after,.morec[open]>summary::after{transform:translateY(5px) rotate(225deg)}
.fold>summary:focus-visible,.rest>summary:focus-visible,.morec>summary:focus-visible{outline:3px solid #0F766E;outline-offset:2px;border-radius:10px}
section.bt-fold{padding-block:0!important;scroll-margin-top:84px}section.bt-fold.wrap{max-width:1280px}.bt-fold .fold{margin:0;padding:0;border:0;border-top:1px solid #CBD5E1;border-radius:0;background:none;box-shadow:none;-webkit-backdrop-filter:none;backdrop-filter:none}.fold{border-top:1px solid #CBD5E1}.fold>summary{min-height:66px;padding:10px 2px}.fold>summary:hover h2{color:#0F766E}.fold>summary h2{margin:0;font-size:clamp(19px,1.8vw,23px)!important;line-height:1.3!important;letter-spacing:-.015em!important;max-width:none}.fold>summary .n{flex:none;min-width:34px;font-size:26px;font-weight:700;line-height:1;color:#0F766E;font-variant-numeric:tabular-nums}.fold>div{max-width:54em;padding:0 0 26px}.fold>div>p:first-child{margin-top:0}.bt-foldh{padding-bottom:16px}.bt-foldh p{margin-top:6px}
.rest>summary{justify-content:center;width:fit-content;min-height:48px;margin:14px 0 0;padding:0 20px;border:1px solid #64748B;border-radius:24px;font-weight:600;font-size:16px}.rest>summary::after{margin-left:0}.rest .rows{margin-top:10px}
</style>"""
OPEN = "<script>(()=>{const go=h=>{if(!/^#[\\w-]+$/.test(h))return;const t=document.getElementById(h.slice(1)),d=t&&(t.querySelector(':scope>.fold')||t.closest('.fold,.rest'));if(d&&!d.open){d.open=true;requestAnimationFrame(()=>t.scrollIntoView({block:'start',behavior:'instant'}))}if(t&&t.matches('article'))settle(t)},settle=t=>{let n=0,off=0;const stop=()=>off=1,ev=['wheel','touchstart','keydown','pointerdown'];ev.forEach(e=>addEventListener(e,stop,{once:true,passive:true}));const look=()=>{const y=t.getBoundingClientRect().top;if(!off&&(y<20||y>220))t.scrollIntoView({block:'start',inline:'center',behavior:'instant'});if(!off&&++n<4)setTimeout(look,260)};setTimeout(look,420)};document.addEventListener('click',e=>{const a=e.target.closest('a[href^=\"#\"]');if(a)go(a.hash)});addEventListener('hashchange',()=>go(location.hash));go(location.hash);addEventListener('beforeprint',()=>document.querySelectorAll('.fold,.rest').forEach(d=>d.open=true))})()</script>"


def fold_studies(page, code):
    """The six study groups become six lines that open. The number in front is the number of studies in the group."""
    total = 0
    for name in GROUPS:
        a = re.search(rf'<section class="([^"]*)" id="{name}" lang="{code}">', page)
        end = page.index("</section>", a.end())
        body = page[a.end():end]
        styles = "".join(re.findall(r"<style>.*?</style>", body, re.S))
        body = re.sub(r"<style>.*?</style>", "", body, flags=re.S)
        head = re.search(r"<h2>.*?</h2>", body, re.S)
        n = len(re.findall(r"<li><a ", body[body.index('<ul class="bt-l">'):].split("</ul>")[0]))
        total += n
        fold = f'<section class="{a[1]} bt-fold" id="{name}" lang="{code}">{styles}<details class="fold"><summary><span class="n">{n}</span>{head[0]}</summary><div>{body[:head.start()]}{body[head.end():]}</div></details></section>'
        page = page[:a.start()] + fold + page[end + 10:]
    w = WORDS[code]
    at = re.search(rf'<section class="([^"]*)" id="{GROUPS[0]}"', page)
    wrap = "wrap " if "wrap" in at[1] else ""
    return page[:at.start()] + f'<section class="{wrap}bt-foldh"><h2>{w["h"].format(n=total)}</h2><p>{w["p"]}</p></section>' + page[at.start():]


def fold_rows(page, code, keep=6):
    """Long lists show their first entries, the rest opens with one tap."""
    def cut(m):
        rows = re.findall(r"<li>.*?</li>", m[1], re.S)
        if len(rows) < keep + 3:
            return m[0]
        return f'<ul class="rows">{"".join(rows[:keep])}</ul><details class="rest"><summary>{WORDS[code]["more"].format(n=len(rows) - keep)}</summary><ul class="rows">{"".join(rows[keep:])}</ul></details>'
    return re.sub(r'<ul class="rows">(.*?)</ul>', cut, page, flags=re.S)


def finish(page):
    return page.replace("</head>", CSS + "</head>", 1).replace("</body>", OPEN + "</body>", 1)


ARROWS = ('<div class="nx" hidden><button type="button" aria-label="{back}"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m15 5-7 7 7 7"/></svg></button>'
          '<button type="button" aria-label="{next}"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m9 5 7 7-7 7"/></svg></button></div>').format(**WORDS["en"])
# the home page: every group of cards is one row
HOME = """<style>
@media(min-width:701px){.grid{display:flex;align-items:flex-start;gap:18px;overflow-x:auto;scroll-snap-type:x proximity;margin-inline:-20px;padding:4px 20px 16px;scroll-padding-inline:20px;overscroll-behavior-x:contain;scrollbar-width:thin;scrollbar-color:#94A3B8 transparent}.cols{display:contents}.grid .card{flex:0 0 clamp(330px,31.5%,410px);margin:0;scroll-snap-align:start}.grid .lead-card{display:flex}.grid .lead-card h4{font-size:clamp(21px,1.9vw,25px);line-height:1.2;letter-spacing:-.024em;margin-top:12px}.grid .lead-card .answer{font-size:inherit;margin-top:9px}.grid .lead-card>.shot{margin-top:18px;border:1px solid var(--line);align-self:auto}.grid .lead-card .act{align-self:auto}}
.discovery>summary{min-height:48px;align-content:center}.group{position:relative}.head .nx{display:flex;gap:8px;margin-top:12px}.nx[hidden]{display:none!important}@media(min-width:861px){.head .nx{position:absolute;right:0;bottom:0;margin:0}.head{position:relative;padding-right:120px}}.nx button{display:grid;place-items:center;width:46px;height:46px;padding:0;border-radius:50%;border:1px solid #64748B;background:#fff;color:#0F172A;cursor:pointer}.nx button:hover{border-color:#0F766E;color:#0F766E}.nx button:disabled{opacity:.38;cursor:default}@media(max-width:700px){.nx{display:none!important}}
main>section,section.wrap{padding-top:clamp(52px,8.5vh,92px)}section.year,section.bt-fold{padding-top:0}.split .stay{align-self:start}dl div{padding:15px 0}.rest dl{margin-top:0}.rest>summary{background:#fff}section.bt-foldh{padding-top:clamp(52px,8.5vh,92px)}
.morec{margin-top:12px;border-top:1px solid var(--line)}.morec>summary{min-height:48px;font-weight:600;font-size:15px;color:#0F766E}.morec .act{padding-top:4px}.late .group:not(.ready){contain-intrinsic-size:auto 1250px}.grid{align-items:flex-start}
@media(max-width:860px){.st3 ol{display:flex!important;gap:14px!important;overflow-x:auto;scroll-snap-type:x proximity;margin-inline:-16px!important;padding:0 16px 10px!important;scrollbar-width:thin;scrollbar-color:#64748B transparent;overscroll-behavior-x:contain}.st3 li{flex:0 0 min(84%,340px);scroll-snap-align:center;border:1px solid rgba(203,213,225,.28)!important;border-radius:20px;padding:16px!important}}
@media(max-width:700px){.write .all{grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}.write .all a{min-height:52px;padding:6px 14px;border-radius:16px;font-size:15px;overflow-wrap:anywhere}.write .all .ar{display:none}.off{display:grid!important;grid-auto-flow:column;grid-template-columns:none!important;grid-template-rows:repeat(3,auto);grid-auto-columns:min(80%,300px);overflow-x:auto;scroll-snap-type:x proximity;margin-inline:-20px;padding:2px 20px 10px;scroll-padding-inline:20px;scrollbar-width:thin;overscroll-behavior-x:contain}.off li{scroll-snap-align:start}}
.lists{margin-top:18px;border-top:1px solid rgba(255,255,255,.42)}.lists>summary{display:flex;align-items:center;min-height:58px;font-weight:650;font-size:19px;cursor:pointer}.lists .all{margin:4px 0 20px}.lists:last-of-type{border-bottom:1px solid rgba(255,255,255,.42)}
</style>"""
HUB = """
.grid article{scroll-margin-top:88px}
@media(min-width:761px){.cg{display:flex;align-items:flex-start;overflow-x:auto;scroll-snap-type:x proximity;overscroll-behavior-x:contain;margin-inline:-4px;padding:4px 4px 14px;scrollbar-width:thin;scrollbar-color:#64748B transparent}.cg article{flex:0 0 calc((100% - 28px)/3);min-width:300px;scroll-snap-align:start}.slide{position:relative}.slide .lead{padding-right:130px}}
.nx{display:flex;gap:8px;margin-top:12px}.nx[hidden]{display:none!important}@media(min-width:761px){.slide .nx{position:absolute;right:0;top:0;margin:0}}.nx button{display:grid;place-items:center;width:46px;height:46px;padding:0;border-radius:50%;border:1px solid var(--mute);background:var(--solid);color:var(--ink);cursor:pointer}.nx button:hover{border-color:var(--acc);color:var(--acc)}.nx button:disabled{opacity:.4;cursor:default}
@media(max-width:760px){.nx{display:none!important}.try3,.jump{flex-wrap:nowrap;overflow-x:auto;overscroll-behavior-x:contain;margin-inline:-14px;padding:2px 14px 8px;scrollbar-width:none}.try3>*,.jump>*{flex:none}}
"""
SLIDE = "<script>(()=>{document.querySelectorAll('.group,.slide').forEach(g=>{const r=g.querySelector('.grid'),n=g.querySelector('.nx');if(!r||!n)return;const[a,b]=n.children,set=()=>{n.hidden=r.scrollWidth<r.clientWidth+8;a.disabled=r.scrollLeft<8;b.disabled=r.scrollLeft+r.clientWidth>r.scrollWidth-8},go=d=>r.scrollBy({left:d*r.clientWidth*.9,behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'});a.onclick=()=>go(-1);b.onclick=()=>go(1);r.addEventListener('scroll',set,{passive:true});new ResizeObserver(set).observe(r);new MutationObserver(set).observe(r,{attributes:true,attributeFilter:['hidden'],subtree:true})})})()</script>"


def home(page):
    """The English home page."""
    page = fold_studies(page, "en")
    page = re.sub(r'(<div class="group"[^>]*><div class="head">.*?)(</div>\n<div class="grid">)', lambda m: m[1] + ARROWS + m[2], page, flags=re.S)
    def card(m):
        a = m[0]
        cut = a.index("<template>")
        body, rest = a[:cut], a[cut:]
        # the two main buttons stay in sight, the other links and the voices fold
        act = re.search(r'<div class="act">(<button type="button" class="btn main".*?</button>)(<button type="button" class="btn watch".*?</button>)(.*?)</div>', body, re.S)
        return body[:act.start()] + f'<div class="act">{act[1]}{act[2]}</div><details class="morec"><summary>{WORDS["en"]["links"]}</summary><div class="act">{act[3]}</div>{body[act.end():]}</details>' + rest
    page = re.sub(r'<article class="card.*?</article>', card, page, flags=re.S)
    def lists(m):
        return f'<details class="lists"{" open" if m[1].startswith("All fourteen") else ""}><summary>{m[1]}</summary>{m[2]}</details>'
    def texts(m):
        rows = re.findall(r"<div><dt>.*?</dd></div>", m[1], re.S)
        if len(rows) < 5:
            return m[0]
        keep = 3
        return f'<div><dl>{"".join(rows[:keep])}</dl><details class="rest"><summary>{WORDS["en"]["more"].format(n=len(rows) - keep)}</summary><dl>{"".join(rows[keep:])}</dl></details></div>'
    for name in ("skills", "about", "how"):
        a = page.index(f'id="{name}"')
        b = page.index("</section>", a)
        page = page[:a] + re.sub(r"<dl>(.*?)</dl>", texts, page[a:b], count=1, flags=re.S) + page[b:]
    a = page.index('<section class="write"')
    page = page[:a] + re.sub(r'<h3 class="allh">([^<]*)</h3>(<ul class="all">.*?</ul>)', lists, page[a:], flags=re.S)
    return finish(page).replace("</head>", HOME + "</head>", 1).replace("</body>", SLIDE + "</body>", 1)


def language(page, code):
    """The German, Italian and Punjabi pages."""
    row = HOME[HOME.index("@media(max-width:860px){.st3"):HOME.index("@media(max-width:700px){.write")]
    return finish(fold_rows(fold_studies(page, code), code)).replace("</head>", f"<style>{row}</style></head>", 1)
