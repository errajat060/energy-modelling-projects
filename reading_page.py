"""Reading page of this study, drawn from results/results.json. Run: python reading_page.py"""
import json
from pathlib import Path

from page import bars, build, line
from run_all import HORIZONS, TANKS

HERE = Path(__file__).resolve().parent
SOURCES = [
    ("Leonardo Belvedere", "Ottimizzazione di un impianto di produzione di idrogeno verde per la flessibilità energetica tramite modellazione MILP (Optimization of a Green Hydrogen Production Plant for Energy Flexibility Using MILP Modeling)",
     "Master&#39;s thesis, Politecnico di Torino, 2026. Supervisor: Davide Papurello. The idea of planning again and again with a 24-hour view comes from here.", "https://webthesis.biblio.polito.it/40025/"),
    ("Fabiana Nani", "The impact of the performance degradation on the optimal design of the hydrogen systems",
     "Master&#39;s thesis, Politecnico di Torino, 2025. Supervisors: Paolo Marocco, Marta Gandiglio, Massimo Santarelli, Gabriele Humbert. Only the abstract is public.", "https://webthesis.biblio.polito.it/34955/"),
    ("Bundesnetzagentur", "SMARD.de, electricity market data 2025", "Hourly prices and solar output, licence CC BY 4.0.", "https://www.smard.de"),
]


def load():
    rows = json.loads((HERE / "results" / "results.json").read_text(encoding="utf-8"))
    return {(r["tank_kg"], r["horizon_h"], r["value_eur_kg"]): r for r in rows}


def study():
    r = load()
    cost = lambda h, tank=120, value=0.0: r[tank, h, value]["cost_eur"]
    best = cost(0)
    more = lambda h: 100 * (cost(h) / best - 1)
    kilo = lambda values: [v / 1000 for v in values]
    days = [k / 24 for k in range(168)]
    val = [[cost(h, t) / 1000 for t in TANKS] for h in HORIZONS]
    text = [[f"{cost(h, t):,.0f} EUR a year, {100 * (cost(h, t) / cost(0, t) - 1):.0f} % more than with perfect knowledge" for t in TANKS] for h in HORIZONS]
    return dict(
        repo="hydrogen-plant-foresight", title="How many hours ahead must a hydrogen plant look?",
        lead="A small hydrogen plant has solar panels, a battery and a tank. Every hour it decides whether to buy power now or wait for a cheaper hour. I wanted to know how far it has to look ahead to decide well.",
        guess=("the plant sees only the next 24 hours instead of the whole year. How much more does it pay?", f"Only {more(24):.0f} %. But with one hour of foresight it pays {more(1):.0f} % more."),
        chapters=[
            dict(h=f"One day of foresight is almost enough", t=f"With one hour of foresight the power bill is {cost(1):,.0f} EUR a year. With 24 hours it is {cost(24):,.0f} EUR. Knowing the whole year in advance would give {best:,.0f} EUR, and no real plant can do that.",
                 x="Hours the plant can see", y="Power bill, thousand EUR a year", xr=[0, 49], yr=[0, 260], traces=[line("Plan again every hour", HORIZONS, kilo(cost(h) for h in HORIZONS)), line("Whole year known", [1, 48], [best / 1000] * 2, "dash")]),
            dict(h="A bigger tank does not replace foresight", t=f"A tank of 480 kg instead of 30 kg saves only {100 * (1 - cost(1, 480) / cost(1, 30)):.1f} % when the plant sees one hour. The tank stays nearly empty, because filling it looks like a waste of money. With 48 hours the same tank saves {100 * (1 - cost(48, 480) / cost(48, 30)):.0f} %.",
                 x="Size of the hydrogen tank, kg", y="Power bill, thousand EUR a year", xr=[0, 500], yr=[0, 260], traces=[line(f"{h} hours" if h > 1 else "1 hour", TANKS, kilo(cost(h, t) for t in TANKS)) for h in (1, 6, 48)] + [line("Whole year known", TANKS, kilo(cost(0, t) for t in TANKS), "dash")]),
            dict(h="One simple rule helps a short-sighted plant", t=f"A short plan ends with an empty tank, because the plan gives leftover hydrogen no value. I gave it a value of 6 EUR/kg, which is my own assumption. With 3 hours of foresight the bill falls from {cost(3):,.0f} to {cost(3, value=6.0):,.0f} EUR.",
                 x="", y="Thousand EUR a year", yr=[0, 275], bar=1, dec=0, traces=[bars("Leftover hydrogen has no value", [f"{h} h" for h in (1, 3, 6, 12, 24)], kilo(cost(h) for h in (1, 3, 6, 12, 24))), bars("Worth 6 EUR/kg", [f"{h} h" for h in (1, 3, 6, 12, 24)], kilo(cost(h, value=6.0) for h in (1, 3, 6, 12, 24)))]),
            dict(h="What the tank does in one summer week", t="With 3 hours of foresight the plant hardly uses its tank. With 24 hours it fills the tank around noon, when power is cheap, and lives from it in the expensive evening.",
                 x="Days from 10 June 2025", y="Hydrogen in the tank, kg", xr=[0, 7], yr=[0, 130], traces=[line("3 hours", days, r[120, 3, 0.0]["week"]["tank"]), line("24 hours", days, r[120, 24, 0.0]["week"]["tank"])])],
        tool=dict(t="Choose how far the plant can see and how big its tank is. All 50 combinations were calculated for every hour of 2025.", x="Hours the plant can see", y="Thousand EUR a year", yr=[120, 250], xr=[0, 49],
                  s=[dict(name="Foresight", unit="hours", v=HORIZONS, start=7), dict(name="Hydrogen tank", unit="kg", v=TANKS, start=2)], val=[[round(v, 3) for v in a] for a in val], text=text),
        inputs=[("Power prices and solar profile", "all 8760 hours of 2025, Germany", ("SMARD.de, CC BY 4.0", "https://www.smard.de")), ("Solar plant", "800 kW", "own assumption"), ("Electrolyzer", "500 kW, 52 kWh per kg", "own assumption"),
                ("Hydrogen customer", "5 kg every hour", "own assumption"), ("Tank", "120 kg, half full at the start", "own assumption"), ("Battery", "500 kWh, 250 kW, 95 % each way", "own assumption"), ("Fees and taxes on bought power", "60 EUR/MWh", "own assumption")],
        thanks="Thank you to the authors. The question grew out of the first thesis. I wrote the model, the text and the figures myself and copied nothing. The authors were not involved and do not endorse this work.", refs=SOURCES,
        limits="The plant knows the prices and the sun exactly for the hours it can see, but real forecasts are wrong sometimes. I used German prices because their open licence allows it, so the numbers are not valid for Italy. The bill contains only power, not the cost of the plant. Start-up, minimum load, ageing and compression are missing.")


if __name__ == "__main__":
    build(study())
