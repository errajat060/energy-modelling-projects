"""Runs every case of the study for the whole year 2025 and saves results/results.json (about ten minutes)."""
import json
from concurrent.futures import ProcessPoolExecutor
from dataclasses import replace

from model import HERE, Plant, money, perfect, read_data, rolling

HORIZONS = [1, 2, 3, 6, 9, 12, 18, 24, 36, 48]
TANKS = [30, 60, 120, 240, 480]
VALUE = 6.0  # EUR per kg of hydrogen left at the end of each plan, own assumption


def case(job):
    tank, horizon, value = job
    price, solar = read_data()
    plant = replace(Plant(), tank_kg=tank)
    r = rolling(plant, price, solar, horizon, value) if horizon else perfect(plant, price, solar, value)
    bought = r["buy"].sum()
    row = dict(tank_kg=tank, horizon_h=horizon, value_eur_kg=value, cost_eur=money(plant, price, r).sum(), bought_mwh=bought / 1000,
               sold_mwh=r["sell"].sum() / 1000, bought_price_eur_mwh=(r["buy"] * price).sum() / bought, tank_end_kg=r["tank"][-1])
    if tank == Plant().tank_kg and value == 0 and horizon in (0, 3, 24):  # one summer week for the page
        a = 24 * 160
        row["week"] = {k: [round(float(v), 3) for v in r[k][a:a + 168]] for k in ("electrolyzer", "tank", "battery")}
    return row


if __name__ == "__main__":
    jobs = [(t, h, 0.0) for t in TANKS for h in [0, *HORIZONS]] + [(Plant().tank_kg, h, VALUE) for h in HORIZONS]
    with ProcessPoolExecutor(max_workers=4) as pool:
        rows = list(pool.map(case, jobs, chunksize=1))
    (HERE / "results").mkdir(exist_ok=True)
    (HERE / "results" / "results.json").write_text(json.dumps(rows, indent=1), encoding="utf-8")
    for r in rows:
        print(r["tank_kg"], r["horizon_h"] or "all", r["value_eur_kg"], round(r["cost_eur"]))
