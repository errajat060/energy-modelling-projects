"""Shows a set of small studies: a block for the home page and short pages, one page per language, and a README section.

Used by germany.py (P31 to P35), thermo.py (TC-01 to TC-04), companies.py (C01 to C05), companies2.py (C06 to C10), companies3.py (C11 to C15), companies4.py (C16 to C20), companies5.py (C21 to C25), companies6.py (C26 to C30), companies7.py (C31 to C35) and companies8.py (C36 to C40). All numbers come from the data files of the studies.
"""
from collections import Counter

import batch
import repositories
from batch import CODES, e, fold, num
from start import LAB

STYLE = ("<style>.ge{display:grid;gap:16px;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));list-style:none;padding:0;margin:18px 0}.ge>li{min-width:0;padding:20px;border:1px solid #CBD5E1;border-radius:20px;background:#fff;color:#0F172A}"
         ".ge h3{margin:0 0 6px;font-size:20px;line-height:1.25}.ge p{margin:8px 0}.ge .gk{color:#0F766E;font-weight:700}.ge ul{list-style:none;padding:0;margin:8px 0 12px}.gb li{display:grid;grid-template-columns:minmax(84px,38%) 1fr auto;gap:10px;align-items:center;margin:5px 0;font-size:15px}.gb i{display:block;height:13px;border-radius:0 4px 4px 0;background:#0F766E}.gb .o i{background:#64748B}.gb b{font-variant-numeric:tabular-nums}"
         ".gv{display:flex;flex-wrap:wrap;gap:6px}.gv li{font-size:13px;line-height:1.3;padding:4px 9px;border-radius:8px;border:1px solid #CBD5E1;background:#F8FAFC;color:#334155}.gv .v-m,.gv .v-o,.gv .v-p,.gv .v-l,.gv .v-d,.gv .v-f{border-color:#0F766E;background:#F0FDFA;color:#115E59}.gv .v-a{border-color:#B45309;background:#FFFBEB;color:#92400E}.ge .gc{font-size:14px;color:#475569;margin:12px 0 2px}</style>")


class Studies:
    """ids, T: texts per language, N: numbers in the texts (value, decimals), bars(i, code): label, value, decimals, unit."""

    def __init__(self, ids, texts, values, checks, bars, evidence, folder, slug, anchor, figure, size, sources, related=None, graph=None):
        self.IDS, self.T, self.N, self.CHECKS, self.bars, self.EVIDENCE = ids, texts, values, checks, bars, evidence
        self.SRC, self.SLUG, self.anchor, self.figure, self.size, self.SOURCES = f"https://github.com/errajat060/energy-modelling-projects/blob/main/studies/{folder}/", slug, anchor, figure, size, sources
        self.related, self.graph = related or {}, graph or (lambda i, code: "")  # graph(i, code): extra HTML on the card
        self.folder, self.BADGES = folder, list(texts["en"]["ev"])

    def say(self, text, code):
        return text.format(**{k: str(v) if d is None else num(v, code, d) for k, (v, d) in self.N.items()})

    def link(self, i, code):
        """A line with the related work: a study of another set or a repository."""
        to = self.related.get(i)
        if not to:
            return ""
        if isinstance(to, str):
            url, name = to, to.rsplit("/", 1)[1]
        else:
            url, name = batch.WEB + batch.url(to[0].SLUG, code, "") + "#" + to[1].lower(), f"{to[1]} {to[0].T[code][to[1]][0]}"
        return f'<p>{e(self.T[code]["rel"])}: <a href="{url}">{e(name)}</a></p>'

    def card(self, i, code):
        t = self.T[code]; name, ask, found, unit, limits = t[i]; b = self.bars(i, code); top = max(x[1] for x in b)
        rows = "".join(f'<li{" class=o" if len(r) > 4 else ""}><span>{e(r[0])}</span><i style="width:{r[1] / top * 100:.1f}%"></i><b>{num(r[1], code, r[2])}{r[3]}</b></li>' for r in b)
        badges = "".join(f'<li class="v-{k}">{e(t["ev"][k])}</li>' for k in self.EVIDENCE[i])
        own = f"<p>{repositories.link(i, code)}{repositories.paper(i, code)}</p>" if i in repositories.OWN else ""
        return (f'<li id="{i.lower()}"><h3><span class="gk">{i}</span> {e(name)}</h3><ul class="gv">{badges}</ul><p>{e(self.say(ask, code))}</p><p><strong>{e(self.say(found, code))}</strong></p>'
                f'<p class="gc">{e(unit)}</p><ul class="gb">{rows}</ul>{self.graph(i, code)}{self.link(i, code)}{own}{fold(t["lim"], f"<p>{e(self.say(limits, code))}</p>")}</li>')

    def tally(self):
        """Programs with the number of comparisons and of passed ones. SKIP is not counted as passed."""
        n, ok = Counter(r["program"] for r in self.CHECKS), Counter(r["program"] for r in self.CHECKS if r["result"] == "PASS")
        skipped = {r["program"] for r in self.CHECKS if r["result"] == "SKIP"}
        return [(p, "–", "–") if p in skipped else (p, n[p], ok[p]) for p in n]

    def check_text(self, code):
        res = Counter(r["result"] for r in self.CHECKS)
        run = any(r["program"] == "MATLAB" and r["result"] == "PASS" for r in self.CHECKS)
        extra = " " + self.T[code]["chkM"][run] if "chkM" in self.T[code] else ""
        return self.T[code]["chkT"].format(n=len(self.CHECKS) - res["SKIP"], ok=res["PASS"], bad=res["FAIL"]) + extra

    def more(self, code, base):
        t = self.T[code]
        links = "".join(f'<li><a href="{u}">{e(s)}</a></li>' for u, s in zip(self.SOURCES, t["s"], strict=True))
        return (fold(t["chk"], f"<p>{e(self.check_text(code))}</p>" + batch.table(t["cols"], self.tally()))
                + fold(t["fig"], f'<figure class="bt-f"><img src="{base}figures/{self.figure}" width="{self.size[0]}" height="{self.size[1]}" alt="{e(t["fig"])}" loading="lazy"></figure>')
                + fold(t["lic"], f'<p>{e(t["licT"])}</p>') + fold(t["sources"], f'<ul class="bt-l">{links}</ul>'))

    def overview(self, code, base):
        """The block on the home page and on the short pages: question and answer of each study. The cards are on the own page."""
        t, page = self.T[code], batch.url(self.SLUG, code, base)
        rows = "".join(f'<li><a href="{page}#{i.lower()}">{i} {e(t[i][0])}</a>: {e(self.say(t[i][2], code))} {repositories.link(i, code)}</li>' for i in self.IDS)
        badges = "".join(f'<li class="v-{k}">{e(t["ev"][k])}</li>' for k in self.BADGES)
        return (f'<section class="{"wrap " if base == "" else ""}bt-sec" id="{self.anchor}" lang="{code}">{STYLE}{LAB if base == "" else ""}<h2>{e(t["h"])}</h2><p>{e(t["intro"])}</p><ul class="gv" style="list-style:none;padding:0;margin:12px 0 18px">{badges}</ul>'
                f'<ul class="bt-l">{rows}</ul><p class="bt-p"><a href="{page}">{e(t["open"])}</a> · <a href="{self.SRC}README.md">{e(t["src"])}</a></p></section>')

    def main(self, code, base):
        t = self.T[code]
        return (f'{batch.STYLE}{STYLE}<div class="w bt-sec"><h1>{e(t["h"])}</h1><p class="lead">{e(t["intro"])}</p><div class="go"><a href="{self.SRC}README.md">{e(t["src"])}</a><a href="{base}">{e(batch.T[code]["home"])}</a></div>'
                f'<ul class="ge">{"".join(self.card(i, code) for i in self.IDS)}</ul>{self.more(code, base)}</div>')

    def pages(self):
        return [(self.SLUG, c, self.T[c]["title"], self.T[c]["desc"], self.main) for c in CODES]

    def readme_section(self, code):
        t = self.T[code]; link = batch.WEB + batch.url(self.SLUG, code, "")
        rows = "\n".join(f"- [{i} {t[i][0]}]({link}#{i.lower()}): {self.say(t[i][2], code)}" for i in self.IDS)
        return (f'## {t["h"]}\n\n{t["intro"]} {t["ev"]["w"]}.\n\n{rows}\n\n[{t["src"]}](studies/{self.folder})\n\n<details>\n<summary>{t["chk"]}</summary>\n\n{self.check_text(code)}\n\n</details>\n\n'
                f'<details>\n<summary>{t["lic"]}</summary>\n\n{t["licT"]}\n\n</details>\n\n')
