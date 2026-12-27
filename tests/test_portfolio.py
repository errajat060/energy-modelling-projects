import re
import unittest
from pathlib import Path


README = Path(__file__).resolve().parents[1] / "README.md"


class PortfolioTests(unittest.TestCase):
    def test_lists_seven_table_projects_and_other_public_repositories(self):
        readme = README.read_text(encoding="utf-8")
        rows = re.findall(r"^\|\s*[1-7]\s*\|", readme, re.MULTILINE)
        repositories = re.findall(
            r"https://github\.com/errajat060/([a-z0-9-]+)", readme
        )

        self.assertEqual(len(rows), 7)
        self.assertEqual(len(set(repositories)), 9)

    def test_links_maintained_pem_project_and_marks_archive(self):
        readme = README.read_text(encoding="utf-8")
        self.assertIn("pem-electrolyzer-model)", readme)
        self.assertIn("pem-electrolyzer-model-old", readme)
        self.assertIn("is an archive", readme)

    def test_profile_includes_job_search_status(self):
        readme = README.read_text(encoding="utf-8").lower()
        self.assertIn("seeking", readme)
        self.assertIn("role", readme)
        self.assertIn("april 2027", readme)


if __name__ == "__main__":
    unittest.main()
