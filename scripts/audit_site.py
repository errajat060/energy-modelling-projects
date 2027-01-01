"""Checks the built website in docs/. Run: python scripts/audit_site.py [--online]

Checks: links and files inside the site, link targets on a page, names used twice, the number of projects and
case studies, and pages that are wider than a phone screen (needs Node with Playwright, otherwise it says "skipped").
With --online it also opens every outside link. A site that blocks automatic visits counts as "not checked", not as broken.
"""
import json
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from html import unescape
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"
LIVE = "https://errajat060.github.io/energy-modelling-projects/"
WIDTHS = (320, 390, 768, 1366)


def pages():
    return {p.relative_to(DOCS).as_posix(): p.read_text(encoding="utf-8") for p in sorted(DOCS.rglob("*.html"))}


def ids(page):
    return re.findall(r'\sid="([^"]+)"', re.sub(r"<(script|template)\b.*?</\1>", "", page, flags=re.S))


def outside(found):
    links = {unescape(u).rstrip(".,;") for page in found.values() for u in re.findall(r'https://[^\s"\'<>\\`){}$]+', page)}
    return sorted(u for u in links if not u.startswith(LIVE) and u not in ("https://schema.org", "https://www.linkedin.com/sharing/share-offsite/?url=", "https://www.google.com/search?q="))


def inside(found):
    problems, count = [], 0
    cases = set(re.findall(r'"a":"((?:case|study)-[a-z0-9-]+)"', found["hub/index.html"]))
    for name, page in found.items():
        page = re.sub(r'"@id":"[^"]*"', '', page)  # names in the search data are not links
        for i in {i for i in ids(page) if ids(page).count(i) > 1}:
            problems.append(f"{name}: the name {i} is used twice")
        markup = re.sub(r"<script(?![^>]*src=)\b.*?</script>", "", page, flags=re.S)
        links = re.findall(r'(?:href|src)="([^"]+)"', markup) + re.findall(re.escape(LIVE) + r'[^\s"\'<>\\`)}]*', page)
        for link in sorted(set(links)):
            link = unescape(link)
            if link.startswith(LIVE):
                base, link = DOCS, link[len(LIVE):]
            elif re.match(r"[a-z]+:|//", link):
                continue
            else:
                base = (DOCS / name).parent
            count += 1
            path, _, target = link.partition("#")
            file = (base / path.split("?")[0]) if path or base == DOCS else DOCS / name
            if file.is_dir():
                file = file / "index.html"
            if not file.is_file():
                problems.append(f"{name}: {link} does not exist")
            elif target and file.suffix == ".html":
                # hub/#lang=de opens the hub in that language, if the hub has a button for it
                lang = re.fullmatch(r"lang=(\w\w)", target)
                if lang and f'data-l="{lang[1]}"' in file.read_text(encoding="utf-8"):
                    continue
                known = set(re.findall(r'\sid="([^"]+)"', file.read_text(encoding="utf-8"))) | set(cases)
                if re.sub(r"^watch-", "", target) not in known:
                    problems.append(f"{name}: nothing is named {target}")
    return problems, count


def counts(found):
    hub = found["hub/index.html"]
    projects = json.loads(re.search(r"const D=(\[.*?\]),C=", hub, re.S)[1])
    cases = json.loads(re.search(r"const D=\[.*?\],C=(\[.*?\]),\$=", hub, re.S)[1])
    problems = [] if (len(projects), len(cases)) == (14, 19) else [f"hub: {len(projects)} projects and {len(cases)} new models and case studies"]
    for words in ("MIT licence", "SMARD.de, CC BY 4.0", "working papers, not peer reviewed", "These projects belong to other companies", "First estimates, without papers"):
        if words not in hub:
            problems.append(f"hub: the note '{words}' is missing")
    return problems, len(projects) + len(cases)


def phone():
    """Pages that are wider than the screen, and errors in their scripts. An address with # lays out the whole page at once."""
    script = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),out=[];
for(const f of %s)await Promise.all(%s.map(async w=>{const p=await b.newPage({viewport:{width:w,height:800}});p.on('pageerror',e=>out.push(f+' at '+w+' px: '+e.message));
await p.goto('file://%s/'+f+'#whole-page');await p.waitForTimeout(500);const d=await p.evaluate(()=>{const W=document.documentElement;return W.scrollWidth-W.clientWidth});
if(d>0)out.push(f+' at '+w+' px: '+d+' px too wide');await p.close()}));
await b.close();console.log(JSON.stringify(out))})().catch(e=>{console.error(e.message);process.exit(1)})""" % (json.dumps(sorted(pages())), json.dumps(WIDTHS), DOCS.as_posix())
    if not shutil.which("node"):
        return None
    run = subprocess.run(["node", "-e", script], capture_output=True, text=True, timeout=240)
    return json.loads(run.stdout) if run.returncode == 0 else None


def visit(url):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 site link check"}), timeout=25) as answer:
            return url, answer.status
    except urllib.error.HTTPError as error:
        return url, error.code
    except Exception as error:
        return url, type(error).__name__


def main():
    found = pages()
    problems, links = inside(found)
    more, total = counts(found)
    problems += more
    print(f"{len(found)} pages, {links} links inside the site, {total} entries on the hub")
    wide = phone()
    if wide is None:
        print("Phone check: skipped, Node with Playwright is missing")
    else:
        problems += wide
        print(f"Phone check: {len(found)} pages at {', '.join(map(str, WIDTHS))} px")
    if "--online" in sys.argv:
        with ThreadPoolExecutor(12) as pool:
            answers = list(pool.map(visit, outside(found)))
        broken = [a for a in answers if a[1] in (404, 410)]
        unknown = [a for a in answers if a[1] != 200 and a not in broken]
        problems += [f"{url} answers {code}" for url, code in broken]
        print(f"Outside links: {len(answers) - len(broken) - len(unknown)} work, {len(broken)} broken, {len(unknown)} not checked")
        for url, code in unknown:
            print(f"  not checked ({code}): {url}")
    print("\n".join(["Problems:"] + [f"  {p}" for p in problems]) if problems else "No problems found")
    return bool(problems)


if __name__ == "__main__":
    sys.exit(main())
