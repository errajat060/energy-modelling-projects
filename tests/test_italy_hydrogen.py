import importlib.util
import unittest
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "studies/italy-hydrogen/italy_hydrogen.py"
spec = importlib.util.spec_from_file_location("italy_hydrogen", path)
models = importlib.util.module_from_spec(spec)
spec.loader.exec_module(models)


class ItalyHydrogenTests(unittest.TestCase):
    def test_examples(self):
        self.assertAlmostEqual(models.solar_hydrogen(13, 1500), 375)
        self.assertAlmostEqual(models.rail_demand(14, 300, .22), 304.92)
        self.assertAlmostEqual(models.bus_demand(6, 250, 8), 120)
        self.assertAlmostEqual(models.vessel_hydrogen(600, .5), 36.0036, places=3)
        self.assertAlmostEqual(models.water_need(160, 4000, 12), 147692.3077, places=3)

    def test_solar_is_limited_by_both_supply_and_electrolyzer(self):
        self.assertEqual(models.solar_hydrogen(0, 1500), 0)
        self.assertAlmostEqual(models.solar_hydrogen(100, 1500), 40000 / 52)

    def test_zero_and_invalid_inputs(self):
        self.assertEqual(models.rail_demand(0, 300, .22), 0)
        self.assertEqual(models.bus_demand(0, 250, 8), 0)
        self.assertEqual(models.water_need(0, 4000, 12), 0)
        for fn, args in (
            (models.solar_hydrogen, (13, 1500, 10, 9000)),
            (models.rail_demand, (14.5, 300, .22)),
            (models.bus_demand, (6, -1, 8)),
            (models.vessel_hydrogen, (600, 0)),
            (models.vessel_hydrogen, (600, 1.1)),
            (models.water_need, (160, 8761, 12)),
        ):
            with self.subTest(fn=fn.__name__, args=args), self.assertRaises(ValueError):
                fn(*args)
