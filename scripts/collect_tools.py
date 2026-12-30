"""Collects the published result tables of all projects in site/tools.json.

Run: python scripts/collect_tools.py /folder/with/all/repositories
Nothing is calculated anew here except the hours below a price limit, which are counted from the 2025 prices.
"""
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "site"))
from build import prices  # noqa: E402

KEEP = 15  # largest number of slider positions, so that the page stays small


NOTES = {
    "alkaline-electrolysis-plant-balance": "The electricity of the heater is not in this number. With the heater, 53 % load is best.",
    "hydrogen-pipeline-vs-onsite-germany": "A small model with its own pipeline, so the costs differ from the full study.",
    "high-pressure-aem-stack-design": "This tool shows the lowest safe load, not the cost.",
    "electrolyzer-day-ahead-market-2025": "Electricity only, without the cost of the plant.",
    "electrolyzer-waste-heat-district-energy": "Four example hours.", "offshore-wind-hydrogen-water": "Four example hours.",
}


def thin(values, start):
    step = -(-len(values) // KEEP)
    index = sorted(set(range(start % step, len(values), step)) | {0, len(values) - 1})
    return index, index.index(start)


def from_page(folder):
    """The slider table that the project's own page already shows."""
    page = (folder / "docs" / "index.html").read_text(encoding="utf-8")
    tool = json.JSONDecoder().raw_decode(page[page.index("const S=") + 8:])[0]["tool"]
    a, b = tool["s"]
    (i, si), (j, sj) = thin(a["v"], a["start"]), thin(b["v"], b["start"])
    return {"y": tool["y"], "s": [[a["name"].strip(), a["unit"], [a["v"][k] for k in i], si], [b["name"].strip(), b["unit"], [b["v"][k] for k in j], sj]],
            "val": [[round(tool["val"][k][m], 3) for m in j] for k in i], "text": [[tool["text"][k][m] for m in j] for k in i]}


def market():
    p, limits = prices(), list(range(-20, 201, 20))
    val, text = [], []
    for limit in limits:
        run = [x for x in p if x <= limit]
        val.append([len(run)])
        text.append([f"{len(run):,} of {len(p):,} hours. Electricity for 1 kg: {sum(run) / len(run) * 0.0536:.2f} EUR"])
    return {"y": "Hours in which the plant runs", "s": [["Highest price", "EUR/MWh", limits, limits.index(80)]], "val": val, "text": text}


def pem(folder):
    rows = [r for r in csv.DictReader((folder / "data" / "matlab_results.csv").open()) if float(r["current_density"]) > 0]
    index, start = thin(rows, 9)
    columns = ["T60", "base", "T90"]
    val = [[round(float(rows[k][c]), 3) for c in columns] for k in index]
    return {"y": "Voltage of one cell, V", "s": [["Current density", "A/cm²", [float(rows[k]["current_density"]) for k in index], start], ["Cell temperature", "°C", [60, 80, 90], 1]],
            "val": val, "text": [[f"{v:.2f} V per cell. A higher voltage needs more electricity" for v in row] for row in val]}


def table(folder, y, name, cases):
    """Cases from the results table in the README. Every number must stand there."""
    readme = (folder / "README.md").read_text(encoding="utf-8")
    for _, shown, _, _ in cases:
        assert f" {shown} " in readme, (folder.name, shown)
    return {"y": y, "s": [[name, "", [c[0] for c in cases], 0]], "val": [[c[2]] for c in cases], "text": [[c[3]] for c in cases]}


def collect(base):
    tools = {f.name: from_page(f) for f in (base / n for n in (
        "alkaline-electrolysis-plant-balance", "high-pressure-aem-stack-design", "metal-hydride-compressor-screening", "hydrogen-pipeline-vs-onsite-germany",
        "compressed-hydrogen-bunkering", "offshore-wind-hydrogen-water", "hydrogen-dri-steel-balance", "solar-hydrogen-microgrid-sizing", "electrolyzer-waste-heat-district-energy"))}
    tools["electrolyzer-day-ahead-market-2025"] = market()
    tools["pem-electrolyzer-model"] = pem(base / "pem-electrolyzer-model")
    tools["risk-averse-investment-planner-gams"] = table(base / "risk-averse-investment-planner-gams", "Worst-case cost, million EUR per year", "Planner", [
        ("risk neutral", "540.9", 540.9, "Average 401.7, worst case 540.9 million EUR per year"),
        ("risk averse", "521.0", 521.0, "Average 414.7, worst case 521.0 million EUR per year")])
    tools["co2-price-investment-gams"] = table(base / "co2-price-investment-gams", "Emissions, t CO₂ per day", "CO₂ price", [
        ("0 EUR/t", "26 675", 26675, "26,675 t per day, with 1,335 MW of lignite"),
        ("80 EUR/t", "1 164", 1164, "1,164 t per day, no lignite and 3,447 MW of wind"),
        ("160 EUR/t", "716", 716, "716 t per day, no lignite and 3,804 MW of wind")])
    tools["italy-h2-valley-rail-refueling-opt"] = table(base / "italy-h2-valley-rail-refueling-opt", "Operating cost, EUR per day", "Case", [
        ("150 kg tank", "770.70", 770.7, "771 EUR per day (invented data)"),
        ("50 kg tank", "1,332.70", 1332.7, "1,333 EUR per day (invented data)"),
        ("no renewable power", "2,288.70", 2288.7, "2,289 EUR per day (invented data)")])
    for name, note in NOTES.items():
        tools[name]["n"] = note
    return tools


if __name__ == "__main__":
    out = ROOT / "site" / "tools.json"
    out.write_text(json.dumps(collect(Path(sys.argv[1])), ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    print(out.name, out.stat().st_size // 1000, "kB")
