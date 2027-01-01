import subprocess
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from lcoh import Plant, annuity, hours_for_equal_shares, lcoh, sensitivity


class LcohTests(unittest.TestCase):
    def test_annuity_without_interest_is_straight_line(self):
        self.assertEqual(annuity(0, 20), 1 / 20)

    def test_parts_add_up_and_base_case(self):
        r = lcoh(Plant())
        self.assertAlmostEqual(r["total"], r["capital"] + r["operation"] + r["electricity"])
        self.assertEqual(round(r["total"], 2), 4.64)

    def test_more_full_load_hours_lower_the_cost(self):
        self.assertLess(lcoh(Plant(hours=8000))["total"], lcoh(Plant(hours=2000))["total"])

    def test_efficiency_matters_most_and_hours_reduce_cost(self):
        s = sensitivity(Plant())
        self.assertEqual(max(s, key=s.get), "sec")
        self.assertLess(s["hours"], 0)

    def test_equal_shares_point(self):
        r = lcoh(Plant(hours=hours_for_equal_shares(Plant())))
        self.assertAlmostEqual(r["capital"] + r["operation"], r["electricity"])

    def test_script_runs_and_prints_base_case(self):
        out = subprocess.run([sys.executable, "lcoh.py"], cwd=Path(__file__).resolve().parents[1], capture_output=True, text=True, check=True).stdout
        self.assertIn("'total': 4.64", out)


if __name__ == "__main__":
    unittest.main()
