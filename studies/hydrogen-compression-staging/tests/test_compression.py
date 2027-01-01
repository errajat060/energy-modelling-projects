import subprocess
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from compression import isothermal_limit, outlet_temperature, work


class CompressionTests(unittest.TestCase):
    def test_more_stages_need_less_work_but_not_below_the_limit(self):
        w = [work(30, 350, n) for n in (1, 2, 4, 8)]
        self.assertEqual(w, sorted(w, reverse=True))
        self.assertGreater(w[-1], isothermal_limit(30, 350))

    def test_known_values(self):
        self.assertEqual(round(work(30, 350, 1), 2), 1.64)
        self.assertEqual(round(work(30, 350, 3), 2), 1.27)

    def test_staging_lowers_outlet_temperature(self):
        self.assertLess(outlet_temperature(30, 350, 3), outlet_temperature(30, 350, 1))

    def test_bad_input(self):
        with self.assertRaises(ValueError):
            work(350, 30)

    def test_script_runs(self):
        out = subprocess.run([sys.executable, "compression.py"], cwd=Path(__file__).resolve().parents[1], capture_output=True, text=True, check=True).stdout
        self.assertIn("1.64 kWh/kg", out)


if __name__ == "__main__":
    unittest.main()
