"""Writes gams/week.inc: price and solar power of one summer week (hours 3840 to 4007 of 2025)."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from model import read_data

price, solar = read_data()
lines = ["table d(t,*) 'price in EUR per MWh and solar output as a share of the yearly maximum'", "        price       solar"]
for k in range(168):
    lines.append(f"h{k + 1:<4} {price[3840 + k]:10.2f} {solar[3840 + k]:12.8f}")
(HERE / "week.inc").write_text("\n".join(lines) + "\n;\n", encoding="utf-8")
