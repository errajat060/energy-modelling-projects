from datetime import date
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import traffic_report


class TrafficReportTests(unittest.TestCase):
    def test_report_summarizes_three_complete_days_and_links_source(self):
        views = {
            "views": [
                {"timestamp": "2027-01-01T00:00:00Z", "count": 12, "uniques": 8},
                {"timestamp": "2027-01-02T00:00:00Z", "count": 7, "uniques": 6},
                {"timestamp": "2027-01-03T00:00:00Z", "count": 4, "uniques": 4},
                {"timestamp": "2027-01-04T00:00:00Z", "count": 99, "uniques": 90},
            ]
        }
        paths = [{"title": "README", "path": "/", "count": 18, "uniques": 12}]
        referrers = [{"referrer": "github.com", "count": 10, "uniques": 7}]

        subject, body = traffic_report.report_text(
            views, paths, referrers, today=date(2027, 1, 4)
        )

        self.assertIn("2027-01-01 to 2027-01-03", subject)
        self.assertIn("Total repository views: 23", body)
        self.assertIn("Daily unique visitors summed: 18", body)
        self.assertIn("2027-01-03: 4 views; 4 unique visitors", body)
        self.assertNotIn("2027-01-04: 99", body)
        self.assertIn("README (/): 18 views", body)
        self.assertIn("github.com: 10 views", body)
        self.assertIn(traffic_report.REPOSITORY_URL, body)
        self.assertIn("not website page views or email-link clicks", body)

    def test_report_handles_days_without_traffic(self):
        subject, body = traffic_report.report_text({}, [], [], today=date(2027, 1, 4))

        self.assertIn("Total repository views: 0", body)
        self.assertIn("2027-01-01: 0 views; 0 unique visitors", body)
        self.assertIn("No popular paths were returned.", body)
        self.assertIn("No referrers were returned.", body)


if __name__ == "__main__":
    unittest.main()
