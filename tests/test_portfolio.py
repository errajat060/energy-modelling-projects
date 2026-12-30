import re
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
sys.path.insert(0, str(ROOT / "site"))

import build  # noqa: E402


class PortfolioTests(unittest.TestCase):
    def test_lists_thirteen_distinct_public_projects(self):
        readme = README.read_text(encoding="utf-8")
        rows = re.findall(r"^\|\s*(\d+)\s*\|", readme, re.MULTILINE)
        repositories = re.findall(
            r"https://github\.com/errajat060/([a-z0-9-]+)", readme
        )

        self.assertEqual(rows, [str(n) for n in range(1, 14)])
        self.assertEqual(len(set(repositories) - {"energy-modelling-projects"}), 14)

    def test_links_only_the_maintained_pem_project(self):
        readme = README.read_text(encoding="utf-8")
        self.assertIn("pem-electrolyzer-model)", readme)
        self.assertNotIn("pem-electrolyzer-model-old", readme)

    def test_opens_with_results_before_the_project_list(self):
        readme = README.read_text(encoding="utf-8")
        self.assertLess(readme.index("## Three results"), readme.index("## Two GAMS projects"))

    def test_home_page_is_built_from_the_script(self):
        self.assertEqual((ROOT / "docs" / "index.html").read_text(encoding="utf-8"), build.build())

    def test_home_page_shows_every_project_of_the_readme(self):
        listed = set(re.findall(r"https://github\.com/errajat060/([a-z0-9-]+)", README.read_text(encoding="utf-8")))
        self.assertEqual({p[3] for p in build.PROJECTS}, listed - {"energy-modelling-projects"})

    def test_prices_cover_the_year(self):
        prices = build.prices()
        self.assertEqual(len(prices), 8760)
        self.assertEqual(sum(p < 0 for p in prices), 573)


if __name__ == "__main__":
    unittest.main()
