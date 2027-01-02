import json
import re
import xml.etree.ElementTree as ET
import sys
import unittest
from html.parser import HTMLParser
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
sys.path.insert(0, str(ROOT / "site"))
sys.path.insert(0, str(ROOT / "scripts"))

import build  # noqa: E402
import sync_repos  # noqa: E402


class PortfolioTests(unittest.TestCase):
    def test_funding_button_needs_a_real_address(self):
        self.assertEqual(build.funding(""), "")
        self.assertIn("Support via Patreon", build.funding("https://www.patreon.com/example"))
        self.assertIn("Support via PayPal", build.funding("https://paypal.me/example"))
        self.assertIn(
            "https://www.paypal.com/donate/?hosted_button_id=ABC123",
            build.funding("https://www.paypal.com/donate/?hosted_button_id=ABC123"),
        )
        buttons = build.funding(("https://paypal.me/example", "https://www.patreon.com/example"))
        self.assertIn("Support via PayPal", buttons)
        self.assertIn("Support via Patreon", buttons)
        for wrong in ("http://www.patreon.com/a", "https://patreon.example/a", 'https://ko-fi.com/a"b',
                      "https://paypal.me", "https://paypal.me/example?redirect=https://example.com"):
            with self.assertRaises(ValueError):
                build.funding(wrong)

    def test_lists_all_projects_once(self):
        readme = README.read_text(encoding="utf-8")
        rows = re.findall(r"^\|\s*(\d+)\s*\|", readme, re.MULTILINE)
        repositories = re.findall(
            r"https://github\.com/errajat060/([a-z0-9-]+)", readme
        )

        self.assertEqual(rows, [str(n) for n in range(1, 14)])
        self.assertEqual(len(set(repositories) - {"energy-modelling-projects"}), 14 + len(build.repositories.OWN))

    def test_links_only_the_maintained_pem_project(self):
        readme = README.read_text(encoding="utf-8")
        self.assertIn("pem-electrolyzer-model)", readme)
        self.assertNotIn("pem-electrolyzer-model-old", readme)

    def test_opens_with_results_before_the_project_list(self):
        readme = README.read_text(encoding="utf-8")
        self.assertLess(readme.index("## Three results"), readme.index("## Two GAMS projects"))

    def test_home_page_is_built_from_the_script(self):
        self.assertEqual((ROOT / "docs" / "index.html").read_text(encoding="utf-8"), build.protect(build.build()))

    def test_home_page_counts_all_entries_and_links_the_github_project_list(self):
        page = build.build()
        total = len(build.PROJECTS) + len(build.studies()) + len(build.cases()) + len(build.batch.IDS) + len(build.germany.IDS) + len(build.thermo.IDS) + len(build.companies.IDS) + len(build.companies2.IDS) + len(build.companies3.IDS) + len(build.companies4.IDS) + len(build.companies5.IDS) + len(build.companies6.IDS) + len(build.companies7.IDS) + len(build.companies8.IDS)
        self.assertEqual(total, 87)
        self.assertIn(f"<b>{total}</b> total entries", page)
        self.assertIn(
            'href="https://github.com/errajat060/energy-modelling-projects/blob/main/README.md"><b>' + str(14 + len(build.repositories.OWN)) + '</b> project repos',
            page,
        )
        self.assertIn(f"<b>{build.counts()['companies']}</b> questions from public projects", page)
        self.assertIn("See all 87 entries", page)
        self.assertIn(f"33 of my {build.counts()['total']} portfolio entries", build.build_hub())

    def test_homepage_brand_has_accessible_humanity_symbols_for_small_screens(self):
        page = build.build()
        header = page.split('class="brand-symbols"', 1)[1].split("</span>", 1)[0]
        self.assertIn('aria-label="People linked around a circle, a sign for solidarity"', header)
        self.assertIn('aria-label="Heart, a sign for care and compassion"', header)
        identity = page.split('<ul class="sym">', 1)[1].split('</ul>', 1)[0]
        self.assertIn("<b>Solidarity</b>", identity)
        self.assertIn("<b>Care</b>", identity)

    def test_project_player_has_previous_and_next_controls(self):
        page = build.build()
        self.assertIn('id="mv-back" type="button">Previous project</button>', page)
        self.assertIn('id="mv-next" type="button" class="mv-go">Next project</button>', page)

    def test_four_language_bundles_have_touch_exploration_and_quick_scroll(self):
        english = build.build()
        self.assertIn("Point or tap a cell to inspect the day and hour.", english)
        self.assertEqual(build.protect(english).count('id="h2sx"'), 1)
        self.assertNotIn("quick-scroll", english)
        for language, hint, up, down in (
            ("de", "Tippen Sie auf die Karte", "Nach oben", "Nach unten"),
            ("it", "Tocca la mappa", "Vai in alto", "Vai in fondo"),
            ("pa", "ਨਕਸ਼ੇ ਨੂੰ ਛੂਹੋ", "ਉੱਪਰ ਜਾਓ", "ਹੇਠਾਂ ਜਾਓ"),
        ):
            with self.subTest(language=language):
                page = (ROOT / "docs" / language / "index.html").read_text(encoding="utf-8")
                self.assertIn('role="slider"', page)
                self.assertIn('addEventListener(\'pointerdown\',pick)', page)
                self.assertIn("ArrowRight", page)
                self.assertIn(hint, page)
                self.assertIn(up, page)
                self.assertIn(down, page)

    def test_no_page_tells_which_computer_or_browser_was_used(self):
        for path in [*ROOT.glob("docs/**/*.html"), *ROOT.glob("*.md"), *ROOT.glob("studies/**/*.md")]:
            with self.subTest(path=path.name):
                self.assertNotRegex(path.read_text(encoding="utf-8"), "MacBook|Playwright|Computer used|macOS")

    def test_studies_show_checked_numbers_and_their_source(self):
        for g, skipped in ((build.germany, set()), (build.thermo, {"COMSOL"}), (build.companies, {"MATLAB"}), (build.companies2, {"MATLAB"}), (build.companies3, {"MATLAB", "GNU Octave"}), (build.companies4, {"MATLAB"}), (build.companies5, {"MATLAB"}), (build.companies6, {"MATLAB"}), (build.companies7, {"MATLAB"}), (build.companies8, {"MATLAB"})):  # a program that has not been run must never count as passed
            self.assertEqual({r["result"] for r in g.CHECKS if r["program"] not in skipped}, {"PASS"})
            self.assertLessEqual({r["program"] for r in g.CHECKS if r["result"] == "SKIP"}, skipped)
            self.assertTrue(all(row[2] == "–" or row[1] == row[2] for row in g.tally() if row[0] in skipped))
            self.assertLessEqual(set(g.IDS), {r["study"][:len(g.IDS[0])] for r in g.CHECKS})
            for code in build.batch.CODES:
                page = (ROOT / "docs" / build.batch.url(g.SLUG, code, "") / "index.html").read_text(encoding="utf-8")
                for i in g.IDS:
                    self.assertIn(f'id="{i.lower()}"', page)
                    self.assertIn(build.html.escape(g.say(g.T[code][i][2], code)), page)
                for text in (g.T[code]["ev"]["w"], "MIT", *g.SOURCES):
                    self.assertIn(text, page)
            self.assertIn(g.readme_section("en"), (ROOT / "README.md").read_text(encoding="utf-8"))

    def test_security_box_is_not_inside_the_two_column_section(self):
        page = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")
        how = page[page.index('id="how"'):]
        self.assertLess(how.index("</section>"), how.index("security-board"))  # inside it, the sticky heading would cover the box

    def test_company_rows_link_to_their_own_websites(self):
        page = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")
        row = page.split('aria-labelledby="fh2"', 1)[1].split("</ul>", 1)[0]
        for name in ("Enel", "Eni", "Snam", "Terna", "Edison", "A2A", "Ansaldo Energia", "De Nora", "Saipem", "Sapio"):
            self.assertRegex(row, rf'href="https://[^"]+" target="_blank" rel="noopener">{name}</a>')
        self.assertIn("I have no partnership with them", page)

    def test_happy_face_stays_upright(self):
        page = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")
        self.assertNotRegex(page, r"\.ring[^{}]*\{[^}]*rotate\(")

    def test_every_heart_turns_red_and_beats_when_touched(self):
        for folder, hearts in (("", 4), ("pa", 3)):
            page = (ROOT / "docs" / folder / "index.html").read_text(encoding="utf-8")
            self.assertEqual(page.count('<svg class="care"'), hearts)
            self.assertEqual(page.count('class="hp"'), hearts)
            for name in ("hbeat", "blush", "ripple", "float", "touch"):
                self.assertEqual(page.count(f"@keyframes {name}{{"), 1)
            self.assertIn(".care *{animation:none!important", page)

    def test_slides_show_published_results_and_open_the_right_page(self):
        import batch
        import build
        import hero
        from studies import STUDIES
        facts = {"study-" + x[0]: " ".join(str(v) for v in x) for x in STUDIES}
        for topic, question, answer, repo, live, paper in build.PROJECTS:
            facts[repo] = " ".join([question, answer, json.dumps(build.PAPERS[repo], ensure_ascii=False)])
        number = lambda text: {float(n.replace(",", "")) for n in re.findall(r"\d[\d,]*(?:\.\d+)?", text)}
        for key, topic, line, text, (value, digits, unit), title, rows, best, scene in hero.SLIDES:
            self.assertLessEqual(len(line), 44, line)
            self.assertLess(best, len(rows), line)
            if scene:
                self.assertTrue((ROOT / "docs" / "scenes" / f"{scene}.svg").is_file(), scene)
            if key in hero.SETS:
                study = hero.SETS[key]
                known = number(" ".join(study.say(t, "en") for t in study.T["en"][key]) + " ".join(f"{r[0]} {batch.num(r[1], 'en', r[2])}" for r in study.bars(key, "en")))
            elif key in batch.IDS:
                known = {round(v["eur_per_kg_power"], 2) for v in hero.SITES.values()} | {70.0}
            else:
                known = number(facts[key]) | ({200.0, 100.0} if key == "study-wind" else set())
            shown = number(text + " " + " ".join(batch.num(r[1], "en", r[2]) for r in rows)) | {round(value, digits)}
            self.assertEqual(shown - known, set(), f"{line}: numbers that are not in the results of {key}")
        page = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")
        self.assertEqual(page.count('class="sl-hs'), len(hero.SLIDES))
        self.assertEqual(page.count("<h1"), 1)
        for link in re.findall(r'class="sl-ho" href="([^"]+)"', page):
            if link.startswith("#"):
                self.assertEqual(page.count(f'id="{link[1:]}"'), 1, link)
            elif not link.startswith("https:"):
                path, _, anchor = link.partition("#")
                self.assertIn(f'id="{anchor}"' if anchor else "<h1", (ROOT / "docs" / path / "index.html").read_text(encoding="utf-8"))

    def test_german_and_italian_slides_show_the_same_numbers_as_the_english_ones(self):
        import hero
        from hero_words import DRAWING, SAME, SLIDES
        english = lambda text: sorted(float(n.replace(",", "")) for n in re.findall(r"\d[\d,]*(?:\.\d+)?", text))
        other = lambda text: sorted(float(n.replace(".", "").replace(",", ".")) for n in re.findall(r"\d[\d.]*(?:,\d+)?", text.replace("\u202f", "").replace("1.900 km", "1900 km")))
        words = lambda s: " | ".join([s[2].replace("1,900 km", "1900 km"), s[3], s[4][2], s[5]])
        for code in ("de", "it"):
            self.assertEqual(set(SLIDES[code]), {s[0] for s in hero.SLIDES})
            for item in hero.SLIDES:
                translated = hero.in_language(item, code)
                self.assertEqual(english(words(item)), other(words(translated)), f"{code} {item[0]}")
                self.assertEqual([r[1:] for r in item[6]], [r[1:] for r in translated[6]])
                self.assertEqual([english(r[0]) for r in item[6]], [other(r[0]) for r in translated[6]], f"{code} {item[0]}")
            for old, new in DRAWING.items():
                self.assertEqual(english(old), other(new[("de", "it").index(code)]), old)
            page = (ROOT / "docs" / code / "index.html").read_text(encoding="utf-8")
            self.assertEqual(page.count('class="sl-hs'), len(hero.SLIDES))
            self.assertEqual(page.count("<h1"), 1)
            for text in re.findall(r'data-src="\.\./scenes/([^"]+)"', page):
                drawing = (ROOT / "docs" / "scenes" / text).read_text(encoding="utf-8")
                ET.fromstring(drawing)
                known = SAME | {w[("de", "it").index(code)] for w in DRAWING.values()}
                for word in re.findall(r"<text[^>]*>(?:<tspan[^>]*>)?([^<]+)<", drawing):
                    self.assertIn(word, known)
            main = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")
            for link in re.findall(r'class="sl-ho" href="([^"]+)"', page):
                if link.startswith("../#"):
                    self.assertEqual(main.count(f'id="{link[4:]}"'), 1, link)
                elif not link.startswith("https:"):
                    path, _, anchor = link[3:].partition("#")
                    self.assertTrue(path.endswith(f"/{code}/"), link)
                    self.assertIn(f'id="{anchor}"' if anchor else "<h1", (ROOT / "docs" / path / "index.html").read_text(encoding="utf-8"))

    def test_punjabi_slides_show_the_same_numbers_as_the_english_ones(self):
        import hero
        import hero_pa
        from hero_words import DRAWING, SAME
        numbers = lambda text: sorted(float(n.replace(",", "")) for n in re.findall(r"\d[\d,]*(?:\.\d+)?", text))
        words = lambda s: " | ".join([s[2], s[3], s[4][2], s[5]])
        self.assertEqual(set(hero_pa.SLIDES), {s[0] for s in hero.SLIDES})
        self.assertEqual(set(hero_pa.DRAWING), set(DRAWING) | {"Gas"})
        for item in hero.SLIDES:
            translated = hero.in_language(item, "pa")
            self.assertEqual(numbers(words(item)), numbers(words(translated)), item[0])
            self.assertEqual([r[1:] for r in item[6]], [r[1:] for r in translated[6]])
            self.assertEqual([numbers(r[0]) for r in item[6]], [numbers(r[0]) for r in translated[6]], item[0])
        for old, new in hero_pa.DRAWING.items():
            self.assertEqual(numbers(old), numbers(new), old)
        page = (ROOT / "docs" / "pa" / "index.html").read_text(encoding="utf-8")
        self.assertEqual(page.count('class="sl-hs'), len(hero.SLIDES))
        self.assertEqual(page.count("<h1"), 1)
        self.assertLess(page.index("<h1"), page.index('id="sl-hx"'))  # the words for the parents stay first
        for text in set(re.findall(r'data-src="\.\./scenes/([^"]+)"', page)):
            drawing = (ROOT / "docs" / "scenes" / text).read_text(encoding="utf-8")
            ET.fromstring(drawing)
            for word in re.findall(r"<text[^>]*>(?:<tspan[^>]*>)?([^<]+)<", drawing):
                self.assertIn(word, SAME | set(hero_pa.DRAWING.values()))
        main = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")
        for link in re.findall(r'class="sl-ho" href="([^"]+)"', page):
            if link.startswith("../#"):
                self.assertEqual(main.count(f'id="{link[4:]}"'), 1, link)
            elif not link.startswith("https:"):
                path, _, anchor = link[3:].partition("#")
                self.assertTrue(path.endswith("/pa/"), link)
                self.assertIn(f'id="{anchor}"' if anchor else "<h1", (ROOT / "docs" / path / "index.html").read_text(encoding="utf-8"))

    def test_top_bar_has_home_the_sections_and_a_language_menu_with_flags(self):
        page = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")
        dock = page.split('<nav class="dock"', 1)[1].split("</nav>", 1)[0]
        links = re.findall(r'href="#([^"]+)">.*?<span>([^<]+)</span>', dock)
        self.assertEqual([name for _, name in links], ["Home", "Prices", "Projects", "Industry", "Skills", "Checks", "Contact"])
        for target, _ in links:
            self.assertEqual(page.count(f' id="{target}"'), 1, target)
        menu = page.split('<details class="drop langs">', 1)[1].split("</details>", 1)[0]
        for code, name in (("en", "English"), ("de", "Deutsch"), ("it", "Italiano"), ("pa", "ਪੰਜਾਬੀ")):
            self.assertRegex(menu, rf'<a [^>]*hreflang="{code}"[^>]*><svg class="fl".*?</svg>{name}</a>')
        bar = page.split('<nav class="tabs"', 1)[1].split("</nav>", 1)[0]
        self.assertEqual(bar.count("<a "), 5)

    def test_other_pages_link_home_in_their_own_language(self):
        for name, link in (("company-questions-3", "../"), ("company-questions-3/de", "../../de/"), ("p26/it", "../../it/"), ("p26/pa", "../../pa/"), ("pa", "../")):
            page = (ROOT / "docs" / name / "index.html").read_text(encoding="utf-8")
            self.assertIn(f'<a class="idh" href="{link}"', page)
            self.assertEqual(page.split("<body", 1)[1].count('<svg class="fl"'), 5, name)

    def test_sign_shakes_hands_and_two_glass_buttons_on_the_main_pages(self):
        for name in ("", "de/", "it/", "pa/"):
            with self.subTest(name=name):
                page = (ROOT / "docs" / name / "index.html").read_text(encoding="utf-8")
                self.assertNotRegex(page, r'class="(sgn )?(hyd|pwr)"')
                self.assertEqual(page.count('class="h2b"'), 1)
                self.assertEqual(page.count("data-gas="), 2)
                self.assertIn("@keyframes hms", page)
                self.assertIn("@keyframes wink", page)
                self.assertNotIn(".popup{", page)
                self.assertNotIn("M16.10 4.90A8.2", page)
                self.assertIn("prefers-reduced-motion:reduce){.h2s.shk", page)
                self.assertGreaterEqual(page.count('<details class="bt-d">'), 3)

    def test_carousel_includes_all_models_and_distinguishes_company_case_studies(self):
        entries = build.carousel_ideas()
        self.assertEqual(len(entries), 33)
        self.assertEqual([entry["kind"] for entry in entries].count("Project"), 14)
        self.assertEqual([entry["kind"] for entry in entries].count("New model"), 13)
        self.assertEqual([entry["kind"] for entry in entries].count("Case study"), 6)
        for item, entry in zip(build.studies() + build.cases(), entries[14:]):
            self.assertEqual(entry["l"], f'hub/#{item["a"]}')
            self.assertEqual(entry["d"], item["d"])
        self.assertEqual(build.strip(entries).count('data-k='), 33)
        self.assertIn("case studies describe projects by other companies", build.build())

    def test_company_studies_state_their_independence_and_use_no_logo(self):
        sites = {"c01-c05": ("rwe.com", "gasworld.com", "eurometal.net", "hydrogenfuelnews.com", "smard.de"), "c06-c10": ("gasworld.com", "basf.com", "pv-magazine.com", "eni.com", "smard.de"),
                 "c11-c15": ("volkswagen-group.com", "bmwgroup.com", "mercedes-benz.com", "arera.it", "saipem.com", "open-meteo.com", "smard.de"),
                 "c16-c20": ("uniper.energy", "fnb-gas.de", "bundesnetzagentur.de", "covestro.com", "italgas.it", "powermag.com", "open-meteo.com", "smard.de"),
                 "c21-c25": ("basf.com", "gasworld.com", "uniper.energy", "webbook.nist.gov", "eni.com", "open-meteo.com", "smard.de"),
                 "c26-c30": ("volksstimme.de", "ted.europa.eu", "ihk.de", "leag.de", "bundeswirtschaftsministerium.de", "open-meteo.com", "smard.de"),
                 "c31-c35": ("bundesnetzagentur.de", "imws.fraunhofer.de", "mbenergy.com", "eur-lex.europa.eu", "autobrennero.it", "open-meteo.com", "smard.de"),
                 "c36-c40": ("smard.de", "open-meteo.com", "siemens-energy.com", "cordis.europa.eu", "amprion.net", "bp.com", "eur-lex.europa.eu", "linde.com", "hydrogen.energy.gov", "airliquide.com", "osti.gov")}
        for c in (build.companies, build.companies2, build.companies3, build.companies4, build.companies5, build.companies6, build.companies7, build.companies8):
            for code in build.batch.CODES:
                page = (ROOT / "docs" / build.batch.url(c.SLUG, code, "") / "index.html").read_text(encoding="utf-8")
                body = page.split('<main id="main">', 1)[1].split("</main>", 1)[0]
                self.assertEqual(body.count(f'<li class="v-n">{c.T[code]["ev"]["n"]}</li>'), 5)
                self.assertEqual(body.count("<img"), 1)  # only my own figure
                self.assertIn(c.figure, body)
                for source in sites[c.folder]:
                    self.assertIn(source, body)
            self.assertIn("No affiliation or endorsement", (ROOT / "studies" / c.folder / "README.md").read_text(encoding="utf-8"))

    def test_sentence_being_read_stays_readable_on_dark_parts(self):
        style = (ROOT / "site" / "reader.html").read_text(encoding="utf-8")
        mark = re.search(r"\.rd-now\{background:([^;]+);", style).group(1)
        self.assertEqual(mark, "var(--said,rgba(251,191,36,.235))")  # see-through, so light text keeps its dark background
        self.assertIn(".write{--said:", style)

    def test_three_studies_show_a_graph_of_the_saved_results(self):
        curves = json.loads((ROOT / "studies" / "c16-c20" / "data" / "results.json").read_text(encoding="utf-8"))["CURVES"]
        self.assertEqual({len(v) for v in curves["level"].values()}, {365})
        for code in build.batch.CODES:
            page = (ROOT / "docs" / build.batch.url("company-questions-4", code, "") / "index.html").read_text(encoding="utf-8")
            self.assertEqual(page.count('<figure class="gg"'), 3)
            for i in ("C16", "C17", "C20"):
                title, names, axis, sentence = build.companies4.T[code]["g"][i]
                self.assertIn(f'aria-label="{build.html.escape(title)}. {build.html.escape(sentence)}"', page)
            for hours in curves["turbine"]["hours"]["0.5"]:
                self.assertIn(build.batch.num(hours, code, 0), page)  # the table below the graph

    def test_badge_shows_the_current_number(self):
        badge = (ROOT / "docs" / "badge.svg").read_text(encoding="utf-8")
        self.assertIn(f"{build.counts()['total']} entries", badge)
        self.assertEqual(badge, build.badge())

    def test_matlab_counts_only_with_a_saved_matlab_result(self):
        for c in (build.companies, build.companies2, build.companies3, build.companies4, build.companies5, build.companies6, build.companies7, build.companies8):
            saved = (ROOT / "studies" / c.folder / "data" / "matlab.json").exists()
            self.assertEqual(any(r["program"] == "MATLAB" and r["result"] == "PASS" for r in c.CHECKS), saved)

    def test_top_list_includes_every_entry(self):
        page = build.build()
        section = page.split('<details class="top-projects"', 1)[1].split('</details>', 1)[0]
        expected = {p[3] for p in build.PROJECTS} | {c["a"] for c in build.studies() + build.cases()}
        for entry in expected:
            self.assertIn(f'href="#{entry}"', section)
        topics = {k: section.split(f'id="topic-{k}"', 1)[1].split("</section>", 1)[0].count("<li>") for k in ("hydrogen", "thermal", "power", "italy")}
        self.assertEqual(topics["hydrogen"] + topics["thermal"] + topics["power"], 87)
        self.assertEqual(section.count("real project by another company"), 6 + 2)  # two of them are in Italy and appear twice
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for (key, n), name in zip(topics.items(), ("Hydrogen", "Thermal", "Power", "Italy")):
            self.assertIn(f"[{name} {n}]", readme)
            for folder in ("", "de/", "it/", "pa/"):
                shown = (ROOT / "docs" / folder / "index.html").read_text(encoding="utf-8")
                self.assertEqual(shown.count(f'<a href="#topic-{key}"><b>{n}</b>'), 1)
                self.assertIn("63 + 12 + 12 = 87", shown)
        self.assertIn("Show full list", section)
        self.assertNotIn("<details class=\"top-projects\" open", page)
        self.assertNotIn('class="studio-wave"', page)

    def test_energy_map_opens_the_matching_project_cards(self):
        page = build.build()
        section = page.split('class="wrap system-map"', 1)[1].split('</section>', 1)[0]
        targets = ("electrolyzer-day-ahead-market-2025", "alkaline-electrolysis-plant-balance",
                   "solar-hydrogen-microgrid-sizing", "hydrogen-pipeline-vs-onsite-germany",
                   "hydrogen-dri-steel-balance")
        for target in targets:
            with self.subTest(target=target):
                self.assertIn(f'href="#{target}"', section)
                self.assertIn(f'id="{target}"', page)
        self.assertIn("not a live process simulation", section)

    def test_additional_software_links_show_the_evidence(self):
        page = build.build()
        for name, path in (("HTML", "site/template.html"), ("CSS", "site/tool.css"),
                           ("WebGL", "site/template.html"), ("SVG", "site/scenes.py"),
                           ("unittest", "tests/test_portfolio.py"), ("Git", ".github/workflows/deploy.yml"),
                           ("CBC solver", "CHECKS.md"), ("SoPlex solver", "CHECKS.md"),
                           ("IPOPT solver", "CHECKS.md"), ("CONOPT solver", "CHECKS.md"),
                           ("SCIP solver", "CHECKS.md"), ("GNU Octave", "CHECKS.md")):
            with self.subTest(name=name):
                self.assertTrue((ROOT / path).is_file())
                self.assertIn(build.software("", name, build.GIT + "energy-modelling-projects/blob/main/" + path), page)
        self.assertIn(build.software("python", "Python", build.GIT + "energy-modelling-projects/blob/main/studies/models.py"), page)
        self.assertIn(build.software("", "VS Code", "https://github.dev/errajat060/energy-modelling-projects"), page)

    def test_cv_is_built_and_names_known_projects(self):
        self.assertEqual((ROOT / "docs" / "cv" / "index.html").read_text(encoding="utf-8"), build.protect(build.build_cv()))
        self.assertLessEqual(set(build.CV), {p[3] for p in build.PROJECTS})

    def test_hub_is_built_and_shows_every_project(self):
        self.assertEqual((ROOT / "docs" / "hub" / "index.html").read_text(encoding="utf-8"), build.protect(build.build_hub()))
        self.assertEqual(set(build.HUB), {p[3] for p in build.PROJECTS})

    def test_case_studies_have_sources_and_are_marked_as_other_peoples_work(self):
        cases = build.cases()
        self.assertEqual(len(cases) + len(build.studies()) + len(build.ideas()), 33)
        self.assertEqual([c["o"] for c in cases], ["Germany"] * 4 + ["Italy"] * 2)
        names = {p["s"] for p in build.ideas()}
        for c in cases:
            self.assertEqual((len(c["f"]), len(c["c"])), (3, 3), c["i"])
            self.assertTrue(c["l"] and all(url.startswith("https://") for _, url in c["l"]), c["i"])
            self.assertIn(c["n"], names)
            ET.fromstring(f"<svg>{c['v']}</svg>")
        self.assertIn("These projects belong to other companies. I am not part of them.", build.build_hub())

    def test_the_sliders_of_the_case_studies_start_at_the_published_numbers(self):
        def start(c):
            a, *b = c["d"]["s"]
            return c["d"]["val"][a[3]][b[0][3] if b else 0]
        now = {c["i"]: start(c) for c in build.cases()}
        self.assertEqual((round(now["lingen"], 1), round(now["salcos"]), round(now["wilhelmshaven"])), (5.6, 8, 351))
        self.assertAlmostEqual(now["core-grid"] * (.6 + .4 * 4) * 9040, 18900, delta=10)  # the table is rounded to three decimals
        self.assertAlmostEqual(now["puglia"] / .0899, 250, delta=3)
        for c in build.cases():
            sizes = [len(s[2]) for s in c["d"]["s"]] + [1]
            self.assertEqual((len(c["d"]["val"]), len(c["d"]["val"][0])), tuple(sizes[:2]), c["i"])

    def test_the_case_studies_are_on_the_home_page_and_on_github(self):
        page, readme = build.build(), (ROOT / "README.md").read_text(encoding="utf-8")
        for c in build.cases():
            name = f"case-{c['i']}"
            self.assertEqual((page.count(f'data-watch="{name}"'), page.count(f'data-pic="{name}"')), (2, 1))  # on the card and in its reading window
            self.assertIn(f"scenes/{name}.svg", readme)
            self.assertIn("The project belongs to other companies, and I am not part of it.", page)
            self.assertIn(c["k"], readme)
            for _, url in c["l"]:
                self.assertIn(url, readme)
            self.assertEqual((ROOT / "docs" / "scenes" / f"{name}.svg").read_text(encoding="utf-8"), build.scene_file(name))

    def test_the_new_models_give_the_stored_and_the_published_numbers(self):
        sys.path.insert(0, str(ROOT / "studies"))
        import models
        r = json.loads((ROOT / "studies" / "results.json").read_text(encoding="utf-8"))
        at = lambda name, a, b: r[name]["values"][r[name]["rows"].index(a)][r[name]["columns"].index(b)]
        for name in ("soec", "carrier", "wind"):  # these three need no extra package
            for a in r[name]["rows"][::3]:
                b = r[name]["columns"][1]
                for new, old in zip(getattr(models, name)(a, b), at(name, a, b)):
                    self.assertAlmostEqual(new, old, 3)
        p = models.prices()
        self.assertEqual(len(p), 8760)
        self.assertAlmostEqual(at("cavern", 0, 2), 53.2 * sum(p) / 8760 / 1000, 3)  # without a store there is no choice
        self.assertAlmostEqual(at("methanol", 0, 100), 53.2 * sum(p) / 8760 * models.H2_PER_METHANOL, 2)
        text = " ".join(x for c in build.studies() for x in c["f"])
        for number in (f"{at('cavern', 0, 2):.2f} to {at('cavern', 336, 2):.2f}", f"{at('soec', 5000, .25)[0]:.2f} EUR/kg for energy, PEM {at('soec', 5000, .25)[1]:.2f}",
                       f"needs {at('carrier', 300, 0)[0]:.1f} kWh/kg and compressed gas {at('carrier', 300, 0)[1]:.1f}", f"{at('methanol', 0, 100):.0f} to {at('methanol', 12, 100):.0f}",
                       f"about {at('wind', 70, 10)[1]:.0f} GWh", f"{at('methanol', 12, 50):.0f} EUR per t"):
            self.assertIn(number, text)
        saved = at("cavern", 0, 2) - at("cavern", 24, 2)
        self.assertIn(f"only {saved:.2f} EUR/kg", text)

    def test_projects_link_to_the_new_models_and_case_studies(self):
        page = build.build()
        for c in build.studies() + build.cases():
            card = page.split(f'id="{c["r"]}"', 1)[1].split("</article>", 1)[0]
            self.assertIn(f'href="hub/#{c["a"]}"', card)

    def test_the_new_models_are_shown_with_limits_and_sources(self):
        page, readme = build.build(), (ROOT / "README.md").read_text(encoding="utf-8")
        for c in build.studies():
            self.assertEqual((page.count(f'data-watch="{c["a"]}"'), page.count(f'data-pic="{c["a"]}"')), (2, 1))
            self.assertTrue(c["k"] and all(u.startswith("https://") for _, u in c["l"]))
            self.assertEqual((len(c["f"]), len(c["c"])), (3, 3))
            self.assertIn(c["f"][0], readme)
            ET.fromstring(f"<svg>{c['v']}</svg>")
            self.assertEqual((ROOT / "docs" / "scenes" / f"{c['a']}.svg").read_text(encoding="utf-8"), build.scene_file(c["a"]))
        self.assertIn("CC BY 4.0", page)

    def test_added_study_sliders_match_the_standalone_models(self):
        studies = {c["i"]: c for c in build.studies()}
        self.assertAlmostEqual(studies["green-hydrogen-cost-sensitivity"]["d"]["val"][2][1], 4.643, places=3)
        self.assertAlmostEqual(studies["hydrogen-compression-staging"]["d"]["val"][2][2], 1.271, places=3)
        self.assertAlmostEqual(studies["battery-vs-hydrogen-storage"]["d"]["val"][2][1], 0.806, places=3)
        page = build.build()
        for key in ("green-hydrogen-cost-sensitivity", "hydrogen-compression-staging", "battery-vs-hydrogen-storage"):
            c = studies[key]
            source = ROOT / c["q"]
            self.assertTrue(source.is_file(), c["q"])
            self.assertIn(f'href="{build.GIT}energy-modelling-projects/blob/main/{c["q"]}"', page)
            self.assertEqual(page.count(f'data-speak="{key}"'), 8)
        # every card can be heard in the same four languages
        keys = {code: set(texts) for code, texts in build.AUDIO_TEXT.items()}
        self.assertEqual(keys["it"], keys["de"])
        self.assertEqual(keys["it"], keys["pa"])
        self.assertEqual(keys["it"], keys["en"])
        for code, known in keys.items():
            self.assertEqual(set(re.findall(rf'data-speak="([^"]+)" data-language="{code}"', page)), known)

    def test_italy_study_slider_defaults_match_examples(self):
        examples = {"italy-solar": 375, "italy-rail": 304.92, "italy-bus": 120,
                    "italy-vessel": 36.004, "italy-water": 147692.308}
        for item in build.studies():
            if item["i"] in examples:
                tool = item["d"]
                row, col = (slider[3] for slider in tool["s"])
                self.assertAlmostEqual(tool["val"][row][col], examples[item["i"]], places=3)
                self.assertEqual(item["q"], "studies/italy-hydrogen/italy_hydrogen.py")

    def test_company_arrows_and_previous_air_scene(self):
        page = build.build()
        self.assertIn('.firms a::after{content:"↗"', page)
        self.assertIn("c=C.getContext('2d')", page)
        self.assertNotIn("startAir3d", page)
        self.assertNotIn("Drag the scene", page)

    def test_footer_links_to_profiles_and_evidence(self):
        footer = build.build().split('<section class="footer-evidence"', 1)[1].split('</section>', 1)[0]
        for _, name, _, url in build.PROOF:
            with self.subTest(name=name):
                self.assertIn(f'href="{url}"', footer)
                self.assertIn(name, footer)
        self.assertIn(f'href="{build.CONTACT[1][2]}"', footer)
        self.assertIn('href="#how"', footer)

    def test_audio_service_links_are_removed(self):
        page = build.build()
        for url in ("https://open.spotify.com/", "https://music.apple.com/", "https://music.youtube.com/", "https://soundcloud.com/"):
            self.assertNotIn(f'href="{url}"', page)
        self.assertNotIn("Explore audio services", page)

    def test_project_topics_link_to_related_projects(self):
        projects = {p[3] for p in build.PROJECTS}
        supplements = build.studies() + build.cases()
        anchors = projects | {c["a"] for c in supplements}
        self.assertEqual(set(build.RELATED), projects)
        for repo, targets in build.RELATED.items():
            with self.subTest(repo=repo):
                self.assertGreaterEqual(len(targets), 2)
                self.assertTrue(set(targets) <= anchors)
                links = build.related_links(repo)
                self.assertTrue(all(f'href="{"hub/" if target.startswith(("study-", "case-")) else ""}#{target}"' in links for target in targets))
        for item in supplements:
            with self.subTest(card=item["a"]):
                self.assertIn(f'href="#{item["r"]}"', build.related_links(item["r"], include_parent=True))
        self.assertIn("<summary><span>Show more</span>", build.build())

    def test_discovery_covers_every_entry_with_valid_related_links(self):
        class Entries(HTMLParser):
            def __init__(self):
                super().__init__()
                self.entries = {}
                self.current = None

            def handle_starttag(self, tag, attrs):
                attrs = dict(attrs)
                if tag == "details" and "data-entry" in attrs:
                    self.current = attrs["data-entry"]
                    self.entries[self.current] = []
                elif tag == "a" and self.current:
                    self.entries[self.current].append(attrs["href"])

            def handle_endtag(self, tag):
                if tag == "details":
                    self.current = None

        parsed = Entries()
        parsed.feed(build.discovery())
        supplements = build.studies() + build.cases()
        anchors = {p[3] for p in build.PROJECTS} | {c["a"] for c in supplements}
        self.assertEqual(set(parsed.entries), anchors)
        for entry, links in parsed.entries.items():
            with self.subTest(entry=entry):
                targets = [link.split("#", 1)[1] for link in links]
                self.assertGreaterEqual(len(targets), 2)
                self.assertNotIn(entry, targets)
                self.assertTrue(set(targets) <= anchors)
        for item in supplements:
            self.assertIn(f'#{item["r"]}', parsed.entries[item["a"]])
        self.assertIn("They are not generated by AI.", build.build())

    def test_project_cards_link_to_their_source_and_inspiration_notes(self):
        page = build.build()
        for project in build.PROJECTS:
            repo = project[3]
            branch = "master" if repo == "offshore-wind-hydrogen-water" else "main"
            source = f'{build.GIT}{repo}/blob/{branch}/README.md'
            with self.subTest(repo=repo):
                self.assertIn(f'href="{source}">Project sources and inspiration', page)
                self.assertIn(f'href="{source}">Open the source notes on GitHub', page)

    def test_security_dashboard_links_only_to_this_repository(self):
        page = build.build()
        self.assertIn("Repository security dashboard", page)
        self.assertIn("This site does not scan third-party systems.", page)
        for path in ("security/code-scanning", "security/dependabot", "security/secret-scanning", "actions"):
            self.assertIn(f"https://github.com/errajat060/energy-modelling-projects/{path}", page)

    def test_credibility_section_explains_what_is_and_is_not_verified(self):
        page = build.build()
        self.assertIn("Credibility, with evidence", page)
        self.assertIn("not peer reviewed", page)
        self.assertIn("Test runs for all 14 projects", page)

    def test_the_sums_in_the_case_studies(self):
        self.assertEqual(round(300 / 5.6), 54)
        hydrogen_per_iron = 3 * 2.016 / (2 * 55.845)
        self.assertEqual(round(1000 * hydrogen_per_iron), 54)
        self.assertEqual(round(100 * 9000 / hydrogen_per_iron / 2e6), 8)
        self.assertEqual(round(18900 / 9040, 1), 2.1)
        share = 3 * 1.008 / 17.031
        self.assertEqual((round(100 * share, 1), round(2600 * share), round(35000 / 2600 / share)), (17.8, 462, 76))
        tonnes = 250e6 * 0.0899 / 1000
        self.assertEqual((round(tonnes, -2), round(tonnes * 53.2 / 160, -2)), (22500, 7500))
        self.assertEqual(round(500000 / 365, -1), 1370)

    def test_the_hub_answers_inside_the_page(self):
        know = build.knowledge()
        self.assertTrue({p["t"] for p in build.ideas()} <= {e["h"] for e in know})
        for entry in know:
            self.assertTrue(entry["l"].startswith("https://"), entry["h"])
            for sentence in entry["x"]:
                self.assertTrue(sentence)
                self.assertNotRegex(sentence, r"@[A-Z]|<|thes[ie]s")
        self.assertNotIn("window.open", build.build_hub())
        for tool in ("Python", "GAMS", "MATLAB"):  # the same labels as on the project cards
            count = sum(tool.lower() in build.tags(p[0], p[3]) for p in build.PROJECTS)
            self.assertTrue(any(e["x"][0].startswith(f"{count} of the 14 projects use {tool}") for e in know))

    def test_names_on_the_page_are_used_once(self):
        ids = re.findall(r'\sid="([^"]+)"', re.sub(r"<(script|template)\b.*?</\1>", "", build.build(), flags=re.S))
        self.assertEqual(sorted({i for i in ids if ids.count(i) > 1}), [])

    def test_hub_speaks_four_languages(self):
        page = (ROOT / "docs" / "hub" / "index.html").read_text(encoding="utf-8")
        for code in ("en", "de", "it", "pa"):
            self.assertIn(f'data-l="{code}"', page)
        self.assertIn("#lang=(de|it|pa|en)", page)

    def test_electrolyzer_animation_can_be_paused_on_both_pages(self):
        for name in ("", "hub/"):
            page = (ROOT / "docs" / name / "index.html").read_text(encoding="utf-8")
            self.assertEqual(page.count('id="electrolysis"'), 1, name)
            self.assertIn("Pause", page[page.index('id="electrolysis"'):][:4000])

    def test_github_mark_opens_the_profile(self):
        for page in ("", "hub/", "de/", "it/", "pa/", "company-questions-5/", "company-questions-5/de/"):
            bar = re.search(r'<header class="nav">.*?</header>', (ROOT / "docs" / page / "index.html").read_text(encoding="utf-8"), re.S)[0]
            marks = re.findall(r'<a class="(?:ico|round) gh" href="([^"]+)" aria-label="[^"]+"', bar)
            self.assertEqual(marks, ["https://github.com/errajat060"], page)

    def test_language_pages_have_the_toolbar_of_the_home_page(self):
        for name in ("de", "it", "pa", "p26/de", "p26/it", "p26/pa", "company-questions", "company-questions-3/pa"):
            page = (ROOT / "docs" / name / "index.html").read_text(encoding="utf-8")
            for part in ('<header class="nav">', 'class="dock"', 'class="tabs"', 'class="drop langs"'):
                self.assertEqual(page.count(part), 1, f"{name} {part}")
            for bar in (page[page.index('<header class="nav">'):page.index("</header>")], page[page.index('<nav class="tabs"'):]):
                for anchor in re.findall(r'href="#([\w-]+)"', bar.split("</nav><script")[0]):
                    self.assertIn(f'id="{anchor}"', page, name)

    def test_long_lists_are_folded_but_complete(self):
        for name in ("", "de", "it", "pa"):
            page = (ROOT / "docs" / name / "index.html").read_text(encoding="utf-8")
            self.assertEqual(page.count("bt-fold\""), 11, name)
            shown = [int(n) for n in re.findall(r'<span class="n">(\d+)</span>', page)]
            self.assertEqual(sum(shown), 54, name)
            self.assertEqual(len(re.findall(r"^@$", page, re.M)), 0, name)

    def test_every_project_has_a_moving_drawing(self):
        self.assertEqual(set(build.SCENES), set(build.HUB))
        for repo, (drawing, steps) in build.SCENES.items():
            ET.fromstring(f"<svg>{drawing}</svg>")
            self.assertEqual(len(steps), 3, repo)
            self.assertEqual((ROOT / "docs" / "scenes" / f"{repo}.svg").read_text(encoding="utf-8"), build.scene_file(repo))
            ET.fromstring(build.scene_file(repo))
            self.assertEqual(build.build().count(f'data-watch="{repo}"'), 2)  # on the card and in its reading window
            for times in re.findall(r'keyTimes="([^"]+)"', drawing):
                values = [float(x) for x in times.split(";")]
                self.assertEqual(values, sorted(values), repo)
                self.assertTrue(values[0] == 0 and values[-1] <= 1, repo)

    def test_github_data_covers_every_project(self):
        self.assertEqual(set(build.GITHUB), {p[3] for p in build.PROJECTS})
        for data in build.GITHUB.values():
            self.assertRegex(data["updated"], r"^\d{4}-\d{2}-\d{2}$")

    def test_readme_summary_skips_badges_and_links(self):
        text = "# Title\n\n[![Tests](a.svg)](b)\n\nBinder needs no account; the first start can take a few minutes.\n\nA **small** model of a [plant](x) that shows one clear thing."
        self.assertEqual(sync_repos.summary(text), "A small model of a plant that shows one clear thing.")

    def test_home_page_shows_every_project_of_the_readme(self):
        listed = set(re.findall(r"https://github\.com/errajat060/([a-z0-9-]+)", README.read_text(encoding="utf-8")))
        self.assertEqual({p[3] for p in build.PROJECTS} | set(build.repositories.OWN.values()), listed - {"energy-modelling-projects"})

    def test_studies_with_their_own_repository_link_to_it(self):
        for code in ("en", "de", "it", "pa"):
            text = (README.parent / ("README.md" if code == "en" else f"README.{code}.md")).read_text(encoding="utf-8")
            self.assertTrue(build.repository_list(code) in text, code)
            page = (README.parent / "docs" / ("" if code == "en" else code) / "index.html").read_text(encoding="utf-8")
            for repo in build.repositories.OWN.values():
                self.assertTrue(f'href="https://github.com/errajat060/{repo}"' in page, (code, repo))

    def test_prices_cover_the_year(self):
        prices = build.prices()
        self.assertEqual(len(prices), 8760)
        self.assertEqual(sum(p < 0 for p in prices), 573)

    def test_tree_scene_keeps_its_names_to_itself(self):
        # its draw() once replaced the draw() of the price map
        page = build.build()
        self.assertIn("(()=>{const C=$('air')", page)
        self.assertNotIn("@STREET", page)
        for part in ("function mountains(", "function foliage(", "function walk(", "speechBubble('It is everyone’s problem.'", "speechBubble('Not our problem!'"):
            self.assertEqual(page.count(part), 1, part)

    def test_the_slides_at_the_top_run_by_themselves(self):
        # they once stood still while the mouse was over them
        script = build.hero({p[3]: p[4] for p in build.PROJECTS})
        self.assertNotIn("pointerenter", script)
        self.assertIn("setTimeout(()=>show(k+1),left)", script)

    def test_tree_scene_has_one_draw(self):
        page = build.build()
        self.assertEqual(len(re.findall(r"^function draw\(", page.replace(build.TOOLJS, "").split("(()=>{const C=$('air')")[0], re.M)), 1)

    def test_every_project_has_a_working_tool(self):
        tools = json.loads((ROOT / "site" / "tools.json").read_text(encoding="utf-8"))
        self.assertEqual(set(tools), {p[3] for p in build.PROJECTS})
        for name, tool in tools.items():
            shape = [len(s[2]) for s in tool["s"]] + [1] * (2 - len(tool["s"]))
            for table in (tool["val"], tool["text"]):
                self.assertEqual([len(table)] + sorted({len(row) for row in table}), shape, name)
            for s in tool["s"]:
                self.assertIn(s[3], range(len(s[2])), name)

    def test_path_answers_stand_in_the_results(self):
        questions = [q for _, _, qs in build.PATH for q in qs]
        self.assertEqual([len(qs) for _, _, qs in build.PATH], [3] * 5)
        prices, known = build.prices(), {p[3]: p[2] for p in build.PROJECTS}
        guesses = {q["to"]: q for q in questions if q["k"] == "guess"}
        self.assertTrue(all(q["a"] <= q["n"] <= q["b"] for q in guesses.values()))
        self.assertEqual(guesses["electrolyzer-day-ahead-market-2025"]["n"], sum(p < 0 for p in prices))
        for name in ("alkaline-electrolysis-plant-balance", "electrolyzer-waste-heat-district-energy", "solar-hydrogen-microgrid-sizing"):
            self.assertRegex(known[name], rf"\b{guesses[name]['n']} (%|kW)")
        hours = [sum(prices[h::24]) / 365 for h in range(24)]
        self.assertEqual((hours.index(min(hours)), hours.index(max(hours)), round(min(hours)), round(max(hours))), (12, 18, 46, 141))
        fill = json.loads((ROOT / "site" / "tools.json").read_text(encoding="utf-8"))["compressed-hydrogen-bunkering"]
        self.assertIn("(112 °C)", fill["text"][fill["s"][0][3]][fill["s"][1][3]])
        readme = "".join(p.read_text(encoding="utf-8") for p in ROOT.parent.glob("compressed-hydrogen-bunkering/README.md"))
        if readme:
            self.assertIn("17 % less than", readme)
        text = build.build()
        for number in ("6.24", "5.84", "6.40", "4.71", "5.49", "9.40"):
            self.assertIn(number, " ".join(known.values()) + text.split('id="guess"')[0], number)
        for q in questions:
            self.assertTrue(f'id="{q["to"].lstrip("#")}"' in text, q["to"])

    def test_new_year_greeting_in_three_languages(self):
        for path, first in (("", "Happy New Year"), ("de/", "Frohes neues Jahr"), ("it/", "Buon anno")):
            page = (ROOT / "docs" / path / "index.html").read_text(encoding="utf-8")
            self.assertIn(f'<h2 id="nyt">{first}</h2>', page)
            self.assertTrue(all(word in page for word in ("Happy New Year", "Frohes neues Jahr", "Buon anno")), path)
            self.assertIn('id="nyb" hidden', page)
            self.assertNotIn("@N_", page)

    def test_dates_of_2027_stand_in_the_case_studies(self):
        cases = {c["a"]: " ".join(c["f"]) for c in build.cases()}
        for card, words in (("case-lombardy", ("14 hydrogen trains", "early 2027")), ("case-salcos", ("first half of 2027", "without a blast furnace")), ("case-lingen", ("300 MW from 2027",))):
            self.assertTrue(all(word in cases[card] for word in words), card)
        self.assertEqual({y[0] for y in build.YEAR}, {"case-lombardy", "case-salcos", "case-lingen"})

    def test_every_idea_has_a_card_and_an_open_question(self):
        self.assertEqual(set(build.WHATIF), set(build.HUB))
        self.assertTrue(all(w.startswith("What if ") and w.endswith("?") for w in build.WHATIF.values()))
        self.assertEqual(build.strip(build.carousel_ideas()).count("<button"), 33)
        page = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")
        for repo in build.HUB:  # the sliding text links to these cards
            self.assertIn(f'id="{repo}"', page)

    def test_cv_file_is_there(self):
        years = lambda path: set(re.findall(r"\b20\d\d\b", re.sub(r"<(script|style).*?</\1>", "", (ROOT / "docs" / path / "index.html").read_text(encoding="utf-8").split("<main>")[1], flags=re.S)))
        for code, name in (("de", "Lebenslauf"), ("it", "CV_Italiano"), ("pa", "CV_Punjabi")):
            self.assertEqual(years(f"cv/{code}") - {"2025"}, years("cv") - {"2025"})
            self.assertTrue((ROOT / "docs" / "cv" / code / f"Rajat_Kumar_{name}.pdf").read_bytes().startswith(b"%PDF"))
        self.assertTrue((ROOT / "docs" / "cv" / "Rajat_Kumar_CV.pdf").read_bytes().startswith(b"%PDF"))

    def test_size_comparison(self):
        """The comparison repeats the facts of the case studies, and GitHub shows the same numbers as the website."""
        import sys
        sys.path.insert(0, str(ROOT / "site"))
        import build
        facts = {c["i"]: " ".join(c["f"]) + c["k"] for c in build.cases()}
        for anchor, words in {"wilhelmshaven": "350,000 t", "lingen": "5.6 t", "puglia": "22,500 t", "salcos": "9,000 t", "lombardy": "500 t"}.items():
            self.assertIn(words, facts[anchor])
        page, readme = (ROOT / "docs/index.html").read_text(encoding="utf-8"), (ROOT / "README.md").read_text(encoding="utf-8")
        for name, _, *numbers, _, _ in build.sizes():
            shown = [build.rounded(x) for x in numbers]
            self.assertIn('data-v="' + "|".join(shown) + '"', page)
            self.assertIn(f"| {name} | " + " | ".join(shown) + " |", readme)

    def test_languages(self):
        """German, Italian and Punjabi repeat the numbers of the English page, and every project has a text."""
        import sys
        sys.path.insert(0, str(ROOT / "site"))
        import build

        def english(text):
            return set(re.findall(r"\d+(?:\.\d+)?", text.replace(",", "")))

        def local(text):
            return set(re.findall(r"\d+(?:\.\d+)?", re.sub(r"(?<=\d)\.(?=\d{3})", "", text).replace(",", ".")))

        facts = lambda c: " ".join([c["s"], *c["f"], c["k"]])
        source = {"projects": {p[3]: p[1] + p[2] for p in build.PROJECTS}, "studies": {c["i"]: facts(c) for c in build.studies()}, "cases": {c["i"]: facts(c) for c in build.cases()}}
        for words in build.LANGUAGES:
            for part, texts in source.items():
                self.assertEqual(set(words[part]), set(texts))
                for key, text in texts.items():
                    self.assertLessEqual((english if words["code"] == "pa" else local)(" ".join(words[part][key])), english(text) , (words["code"], key))
            page = (ROOT / "docs" / words["code"] / "index.html").read_text(encoding="utf-8")
            self.assertIn(f'<html lang="{words["code"]}">', page)
            self.assertNotRegex(page, r"@[A-Z_0-9]+@")

    def test_security_policy(self):
        """Every page allows only its own scripts."""
        import base64
        import hashlib
        for path in ("", "hub/", "cv/", "cv/de/", "cv/it/", "cv/pa/", "de/", "it/", "pa/"):
            page = (ROOT / "docs" / path / "index.html").read_text(encoding="utf-8")
            self.assertIn("default-src 'none'", page)
            self.assertNotRegex(page, r" on[a-z]+=\"")
            for script in re.findall(r"<script>(.*?)</script>", page, re.S):
                self.assertIn(base64.b64encode(hashlib.sha256(script.encode()).digest()).decode(), page)


if __name__ == "__main__":
    unittest.main()
