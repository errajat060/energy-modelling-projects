"""The section with the Simulink and Simscape models: pictures, links and the same numbers in every language."""
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "site"))
import simscape


class SimscapeSectionTests(unittest.TestCase):
    def test_section_is_on_both_pages_with_pictures_and_links(self):
        for code, path in (("en", "docs/index.html"), ("de", "docs/de/index.html"), ("it", "docs/it/index.html"), ("pa", "docs/pa/index.html")):
            page = (ROOT / path).read_text(encoding="utf-8")
            self.assertEqual(page.count('id="simscape"'), 1)
            part = page[page.index('id="simscape"'):]
            part = part[:part.index("</section>")]
            for repo, *_ in simscape.MODELS:
                self.assertIn(f"{simscape.GIT}{repo}/tree/HEAD/simscape", part)
                self.assertIn(f"{simscape.GIT}{repo}/blob/HEAD/paper/paper.pdf", part)
            images = re.findall(r'<img[^>]*src="([^"]+)" alt="([^"]+)"', part)
            self.assertEqual(len(images), 2 * len(simscape.MODELS))
            for src, alt in images:
                self.assertTrue((ROOT / path).parent.joinpath(src).exists(), src)
                self.assertGreater(len(alt), 30)

    def test_the_same_numbers_in_every_language(self):
        for repo, *_ in simscape.MODELS:
            en = re.findall(r"\d[\d.,]*\d|\d", simscape.WORDS["en"]["models"][repo][1])
            for code, signs in (("de", ",."), ("it", ",."), ("pa", ".,")):
                other = re.findall(r"\d[\d.,]*\d|\d", simscape.WORDS[code]["models"][repo][1])
                self.assertEqual(en, [x.translate(str.maketrans(signs, ".,")) for x in other], (repo, code))


if __name__ == "__main__":
    unittest.main()
