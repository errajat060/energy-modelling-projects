import re
import unittest
from pathlib import Path


README = Path(__file__).resolve().parents[1] / "README.md"


class PortfolioTests(unittest.TestCase):
    def test_lists_thirteen_distinct_public_projects(self):
        readme = README.read_text(encoding="utf-8")
        rows = re.findall(r"^\|\s*(\d+)\s*\|", readme, re.MULTILINE)
        repositories = re.findall(
            r"https://github\.com/errajat060/([a-z0-9-]+)", readme
        )

        self.assertEqual(rows, [str(n) for n in range(1, 14)])
        self.assertEqual(len(set(repositories)), 15)

    def test_links_maintained_pem_project_and_marks_archive(self):
        readme = README.read_text(encoding="utf-8")
        self.assertIn("pem-electrolyzer-model)", readme)
        self.assertIn("pem-electrolyzer-model-old", readme)
        self.assertIn("is an archive", readme)

    def test_opens_with_results_before_the_project_list(self):
        readme = README.read_text(encoding="utf-8")
        self.assertLess(readme.index("## Three results"), readme.index("## Two GAMS projects"))


if __name__ == "__main__":
    unittest.main()
