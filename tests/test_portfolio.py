import re
import unittest
from pathlib import Path


README = Path(__file__).resolve().parents[1] / "README.md"


class PortfolioTests(unittest.TestCase):
    def test_lists_twelve_distinct_public_projects(self):
        readme = README.read_text(encoding="utf-8")
        rows = re.findall(r"^\|\s*(\d+)\s*\|", readme, re.MULTILINE)
        repositories = re.findall(
            r"https://github\.com/errajat060/([a-z0-9-]+)", readme
        )

        self.assertEqual(rows, [str(n) for n in range(1, 13)])
        self.assertEqual(len(set(repositories)), 12)

    def test_profile_includes_job_search_status(self):
        readme = README.read_text(encoding="utf-8").lower()
        self.assertIn("job", readme)
        self.assertIn("april 2027", readme)


if __name__ == "__main__":
    unittest.main()
