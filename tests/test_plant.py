"""The plant page calculates like the Python study, and all four languages have every text."""
import json
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "site"))
import plant
import programs

# annual_offtake of electrolyzer-day-ahead-market-2025 with its own price file: hours, electricity and total cost in EUR/kg
STUDY = {2000: (1.0137300770610589, 7.372819346682921), 5750: (3.3845997360358595, 5.5964568732956375), 8000: (4.271933479663478, 5.861705797068944)}
CHECK = """
const M=plantModel({mw:1,kwh:53.6,fee:0,capex:1886,fom:4,rate:7,life:25},P),out={};
for(const h of [2000,5750,8000]){const r=M.run(h);out[h]=[r.power,r.lcoh,r.power+r.fee+r.plant,r.kg,r.make.reduce((s,v)=>s+v,0)]}
const big=plantModel({mw:10,kwh:53.6,fee:30,capex:1886,fom:4,rate:7,life:25},P).run(5750);
let low=1e9;for(let h=1000;h<=8760;h++)low=Math.min(low,M.at(h).lcoh);
const flat=plantModel({mw:1,kwh:50,fee:0,capex:1000,fom:0,rate:0,life:10},new Array(8760).fill(0)).run(4000);
console.log(JSON.stringify({out,big:[big.lcoh,big.power+big.fee+big.plant,big.kg],best:M.best,low,flat:[flat.lcoh,flat.plant],
read:[readPrices('time;price\\n1;10,5\\n2;-3,25'),readPrices('price\\n1.5\\n-2'),readPrices('a,b\\n2025-01-01,1.234'),readPrices('12,5\\n13,5'),readPrices('1;1.234,5')]}))
"""


class PlantTests(unittest.TestCase):
    @unittest.skipUnless(shutil.which("node"), "needs Node.js")
    def test_same_numbers_as_the_study(self):
        code = (ROOT / "site/plant.js").read_text(encoding="utf-8").split("/*PAGE*/")[0]
        run = subprocess.run(["node", "-"], input=f"const P={plant.market()};{code}{CHECK}", capture_output=True, text=True, check=True)
        r = json.loads(run.stdout)
        for hours, (power, total) in STUDY.items():
            got = r["out"][str(hours)]
            self.assertAlmostEqual(got[0], power, places=9)
            self.assertAlmostEqual(got[1], total, places=9)
            self.assertAlmostEqual(got[2], total, places=9)
            self.assertAlmostEqual(got[3], got[4], places=5)
        self.assertAlmostEqual(r["big"][0], r["big"][1], places=9)
        self.assertGreater(r["big"][0], STUDY[5750][1] + 1.5)  # 30 EUR/MWh on more than 50 kWh per kg
        self.assertLessEqual(r["best"]["lcoh"], r["low"] + 1e-12)
        self.assertAlmostEqual(r["flat"][0], 1000 * 1000 / 10 / (4000 * 1000 / 50), delta=1e-4)
        self.assertEqual(r["read"], [[10.5, -3.25], [1.5, -2], [1.234], [12.5, 13.5], [1234.5]])

    def test_every_language_has_every_text(self):
        def shape(x):
            return {k: shape(v) for k, v in x.items()} if isinstance(x, dict) else [shape(v) for v in x] if isinstance(x, list) else set(re.findall(r"\{\w\}", x))
        for texts in (plant.T, programs.T):
            for code in ("de", "it", "pa"):
                self.assertEqual(shape(texts[code]), shape(texts["en"]), code)

    def test_pages_and_links(self):
        for code in plant.CODES:
            page = (ROOT / "docs" / plant.url(code, "") / "index.html").read_text(encoding="utf-8")
            self.assertNotRegex(page, r"@[A-Z_]{4,}@")
            self.assertEqual(len(re.findall(r"<h1[ >]", page)), 1)
            ids = re.findall(r' id="([^"]+)"', re.sub(r"<script>.*?</script>", "", page, flags=re.S))
            self.assertEqual(len(ids), len(set(ids)), code)
            for name, *_ in plant.FIELDS:
                self.assertIn(f'<label for="{name}"', page)
            home = (ROOT / "docs" / ("" if code == "en" else code) / "index.html").read_text(encoding="utf-8")
            self.assertEqual(home.count('id="your-plant"'), 1)
            self.assertEqual(home.count('id="programs"'), 1)


if __name__ == "__main__":
    unittest.main()
