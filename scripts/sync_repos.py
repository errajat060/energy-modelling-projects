"""Reads the public GitHub data of every project and writes src/data/projects.json.

Run: python scripts/sync_repos.py
Only the projects listed in site/build.py are read. GITHUB_TOKEN is optional and only raises the request limit.
If GitHub does not answer for a project, its last known entry is kept, so the website never loses a card.
"""

import base64
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "src" / "data" / "projects.json"
OWNER = "errajat060"
sys.path.insert(0, str(ROOT / "site"))


def get(path):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "portfolio-sync"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request("https://api.github.com/" + path, headers=headers), timeout=20) as answer:
                return json.load(answer)
        except urllib.error.HTTPError as error:
            if error.code < 500:
                raise
        except OSError:
            pass
        time.sleep(2 ** attempt)
    raise OSError(f"no answer for {path}")


def summary(markdown, limit=280):
    """First paragraph of real text in a README: no title, badges, lists, tables or contact lines."""
    text = re.sub(r"```.*?```", "", markdown, flags=re.S)
    for block in re.split(r"\n\s*\n", text):
        block = " ".join(block.split())
        if not block or block[0] in "#[!|<>-*`" and not re.match(r"\*\*[^*]+[.?!]\*\*", block) or "linkedin.com" in block or block.startswith("Binder needs"):
            continue
        block = re.sub(r"!\[[^]]*\]\([^)]*\)", "", block)
        block = re.sub(r"\[([^]]*)\]\([^)]*\)", r"\1", block)
        block = re.sub(r"[*`]", "", block).strip()
        if len(block) < 40:
            continue
        if len(block) > limit:
            cut = block[:limit]
            end = max(cut.rfind(". "), cut.rfind("? "))
            block = cut[:end + 1] if end > 60 else cut[:cut.rfind(" ")] + " …"
        return block
    return ""


def read(repo):
    data = get(f"repos/{OWNER}/{repo}")
    readme = base64.b64decode(get(f"repos/{OWNER}/{repo}/readme")["content"]).decode("utf-8")
    return {"description": data["description"] or "", "stars": data["stargazers_count"], "language": data["language"] or "",
            "updated": data["pushed_at"][:10], "summary": summary(readme), "url": data["html_url"]}


def main():
    from build import PROJECTS
    repos = [p[3] for p in PROJECTS]
    old = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}

    def safe(repo):
        try:
            return repo, read(repo), None
        except (OSError, KeyError, ValueError) as error:
            return repo, old.get(repo), error

    with ThreadPoolExecutor(4) as pool:
        results = list(pool.map(safe, repos))
    failed = [repo for repo, _, error in results if error]
    for repo, _, error in results:
        if error:
            print(f"warning: {repo}: {error}; the last known entry is kept", file=sys.stderr)
    new = {repo: entry for repo, entry, _ in results if entry}
    if len(failed) == len(repos) or len(new) < len(repos):
        sys.exit("GitHub gave no data for some projects without a stored entry. Nothing was written.")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(new, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{len(repos) - len(failed)} of {len(repos)} projects read, {sum(old.get(r) != new[r] for r in repos)} changed")


if __name__ == "__main__":
    main()
