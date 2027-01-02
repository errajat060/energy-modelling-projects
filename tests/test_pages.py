"""Every page needs one address, a preview card and a record for search engines. Study pages also need a citation."""
import html
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
HOME = "https://errajat060.github.io/energy-modelling-projects/"
sys.path.insert(0, str(ROOT / "site"))

import build  # noqa: E402
import start  # noqa: E402


class PageTests(unittest.TestCase):
    def setUp(self):
        self.pages = {p.parent.relative_to(DOCS).as_posix().replace(".", "", 1): p.read_text(encoding="utf-8") for p in DOCS.rglob("index.html")}

    def test_one_address_and_one_preview_card(self):
        self.assertGreater(len(self.pages), 50)
        for path, page in self.pages.items():
            with self.subTest(path):
                url = HOME + (path + "/" if path else "")
                self.assertEqual(re.findall(r'rel="canonical" href="([^"]*)"', page), [url])
                for tag in ("og:title", "og:description", "og:image", "og:url"):
                    self.assertEqual(len(re.findall(f'property="{tag}"', page)), 1, tag)
                self.assertEqual(page.count('name="twitter:card"'), 1)
                self.assertNotRegex(page, r"workers\.dev|pages\.dev", "a second address would split the website")

    def test_search_record_matches_the_page(self):
        for path, page in self.pages.items():
            with self.subTest(path):
                records = re.findall(r'<script type="application/ld\+json">(.*?)</script>', page, re.S)
                self.assertEqual(len(records), 1)
                graph = json.loads(records[0])["@graph"]
                self.assertIn("Person", [x["@type"] for x in graph])
                self.assertNotRegex(records[0], r"(?i)doi\.org|\"doi\"", "no DOI is registered, so none may be claimed")
                if path:
                    self.assertEqual(graph[0]["name"], html.unescape(re.search(r"<title>([^<]*)", page)[1]))

    def test_study_pages_can_be_cited(self):
        for path, page in self.pages.items():
            study = path.split("/")[0] not in ("", "de", "it", "pa", "cv", "hub")
            with self.subTest(path):
                self.assertEqual(page.count('name="citation_title"'), int(study))
                self.assertEqual(page.count('class="cite"'), int(study))
                if study:
                    self.assertIn("not peer reviewed", page)

    def test_short_version_uses_the_numbers_of_the_projects(self):
        home = self.pages[""]
        for repo, low, high in start.REPOS:
            facts = json.dumps(next(p for p in build.PROJECTS if p[3] == repo), ensure_ascii=False) + json.dumps(build.PAPERS.get(repo, {}) if hasattr(build, "PAPERS") else {}, ensure_ascii=False)
            for value in (low, high):
                self.assertIn(f"{value:.2f}", facts)
                self.assertIn(f"<b>{value:.2f}</b>", home)
        self.assertLess(home.index('id="results"'), home.index('id="year"'))

    def test_core_work_and_extras_are_labelled(self):
        home = self.pages[""]
        self.assertEqual(home.count(start.CORE), len(build.GROUPS) + 1)
        for part in ("companies", "companies-2", "companies-3", "companies-4", "companies-5", "companies-6", "companies-7", "companies-8", "hydrides", "germany", "batch", "new", "real"):
            self.assertIn(start.LAB, home[home.index(f'id="{part}"'):][:12000], part)

    def test_voice_has_a_stop_button(self):
        for path, word in (("", "Stop"), ("de", "Stopp"), ("it", "Ferma"), ("pa", "ਬੰਦ ਕਰੋ"), ("cv", "Stop"), ("cv/de", "Stopp")):
            button = re.search(r'<button type="button" id="rd-close">.*?</button>', self.pages[path], re.S)
            self.assertIn(word, button[0], path)
            self.assertIn('"stop": "' + word, self.pages[path])

    def test_google_is_only_a_link(self):
        """The search offers Google, but no page loads anything from Google by itself."""
        for path in ("", "hub"):
            page = self.pages[path]
            self.assertIn("'https://www.google.com/search?q='+encodeURIComponent(", page)
            self.assertIn("noopener noreferrer", page)
        for path, page in self.pages.items():
            self.assertNotIn("google", re.search(r'Content-Security-Policy" content="([^"]*)"', page)[1], path)
            self.assertIsNone(re.search(r'<(?:script|iframe|link|img)[^>]*(?:src|href)="[^"]*google', page), path)

    def test_hub_has_the_toolbar_of_the_home_page(self):
        hub, home = self.pages["hub"], self.pages[""]
        bar = hub[hub.index('<header class="nav">'):hub.index("</header>")]
        for _, name, target in build.DOCK:
            self.assertIn(f'href="../#{target}"', bar)
            self.assertIn(f'id="{target}"', home)
        self.assertIn('<a class="idh" href="../">', hub)  # the identity card leads home
        for folder in ("../", "../de/", "../it/", "../pa/", "../cv/"):
            self.assertIn(f'href="{folder}"', bar)

    def test_the_name_shows_four_symbols(self):
        """In every language the symbols are closed at first, and the name opens them together with the identity card."""
        for path, page in self.pages.items():
            if '<header class="nav">' not in page:
                continue
            bar = page[page.index('<header class="nav">'):page.index("</header>")]
            name = re.search(r'<details class="who"><summary class="(?:me|brand)"[^>]*>(.*?)</summary>(.*?)</details>', bar, re.S)
            self.assertIsNotNone(name, path)
            self.assertIn("Rajat Kumar", name[1], path)
            self.assertEqual(re.findall(r'<svg class="(\w+)"', name[2]), ["unity", "ring", "solidarity", "care"], path)
            for symbol in ("unity", "ring", "solidarity", "care"):
                self.assertEqual(bar.count(f'<svg class="{symbol}"'), 1, path)
            self.assertEqual(page.count('id="idc"'), 1, path)
            card = page.split('<ul class="sym">', 1)[1].split("</ul>", 1)[0]
            self.assertEqual(card.count("<li>"), 8, path)

    def test_hub_voice_can_be_stopped(self):
        hub = self.pages["hub"]
        self.assertIn('<button id="hush" type="button">Stop</button>', hub)
        self.assertEqual(hub.count("TTS.speak("), 1)  # one place speaks, so one button stops it


if __name__ == "__main__":
    unittest.main()
