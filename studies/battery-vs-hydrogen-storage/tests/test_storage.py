import subprocess
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from storage import BATTERY, HYDROGEN, cost_per_kwh, crossover


class StorageTests(unittest.TestCase):
    def test_battery_wins_short_and_hydrogen_wins_long(self):
        self.assertLess(cost_per_kwh(BATTERY, 2), cost_per_kwh(HYDROGEN, 2))
        self.assertLess(cost_per_kwh(HYDROGEN, 100), cost_per_kwh(BATTERY, 100))

    def test_crossover_is_where_the_costs_meet(self):
        h = crossover(50)
        self.assertAlmostEqual(cost_per_kwh(BATTERY, h), cost_per_kwh(HYDROGEN, h), places=6)
        self.assertEqual(round(h), 10)

    def test_more_cycles_push_the_crossover_later(self):
        self.assertLess(crossover(10), crossover(200))

    def test_script_runs(self):
        out = subprocess.run([sys.executable, "storage.py"], cwd=Path(__file__).resolve().parents[1], capture_output=True, text=True, check=True).stdout
        self.assertIn("50 cycles a year: hydrogen is cheaper above 10 h", out)


if __name__ == "__main__":
    unittest.main()
