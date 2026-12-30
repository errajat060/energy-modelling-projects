"""Writes results/calculator.xlsx: a one-day calculator with formulas, all results and the program comparison."""
import csv
from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.styles import Alignment, Font, PatternFill

from model import Plant, read_data
from reading_page import load
from run_all import HORIZONS, TANKS

HERE = Path(__file__).resolve().parent
F = lambda **k: Font(name="Arial", size=k.pop("size", 10), **k)
HEAD, INPUT = PatternFill("solid", fgColor="DCE6F2"), PatternFill("solid", fgColor="FFFF00")


def style(ws, widths):
    for row in ws.iter_rows():
        for c in row:
            if c.value is not None and c.font.name != "Arial":
                c.font = F()
    for col, w in widths.items():
        ws.column_dimensions[col].width = w


def head(ws, row, names):
    for k, name in enumerate(names, 1):
        c = ws.cell(row, k, name)
        c.font, c.fill, c.alignment = F(bold=True), HEAD, Alignment(wrap_text=True, vertical="top")


def chart(kind, title, x, y):
    c = kind()
    c.title, c.x_axis.title, c.y_axis.title = title, x, y
    c.roundedCorners, c.x_axis.delete, c.y_axis.delete = False, False, False
    c.title.overlay = c.x_axis.title.overlay = c.y_axis.title.overlay = c.legend.overlay = False
    c.legend.position, c.width, c.height = "b", 17, 8.5
    return c


def calculator(ws):
    p = Plant()
    ws["A1"], ws["A1"].font = "One day of hydrogen: run evenly or in the cheapest hours?", F(bold=True, size=14)
    ws["A2"] = "Change the yellow cells. Everything else is a formula. Only bought power is counted here: no solar, no battery, and the tank must be as full at the end as at the start."
    rows = [("Hydrogen demand, kg per hour", p.demand_kg_h, "own assumption"), ("Electricity, kWh per kg", p.kwh_per_kg, "own assumption"),
            ("Electrolyzer, kW", p.electrolyzer_kw, "own assumption"), ("Fees and taxes, EUR per MWh", p.fee_eur_mwh, "own assumption")]
    for k, (name, value, note) in enumerate(rows, 4):
        ws.cell(k, 1, name), ws.cell(k, 3, note)
        c = ws.cell(k, 2, value)
        c.font, c.fill = F(color="0000FF"), INPUT
    out = [("Electricity needed, kWh per day", "=24*B4*B5", "#,##0"), ("Is the electrolyzer large enough?", '=IF(24*B6>=B9,"yes","no, choose a larger one")', "General"),
           ("Bill when running evenly, EUR", "=SUM(E18:E41)", "#,##0.00"), ("Bill in the cheapest hours, EUR", "=SUM(H18:H41)", "#,##0.00"),
           ("Saving", "=IF(B11=0,0,1-B12/B11)", "0.0%"), ("Tank needed for the cheap hours, kg", "=MAX(I18:I41,0)-MIN(I18:I41,0)", "#,##0.0")]
    for k, (name, formula, fmt) in enumerate(out, 9):
        ws.cell(k, 1, name)
        c = ws.cell(k, 2, formula)
        c.number_format, c.font = fmt, F(bold=k >= 11)
    head(ws, 17, ["Hour of 10 June 2025", "Price, EUR per MWh", "Price with fees, EUR per MWh", "Even power, kW", "Even bill, EUR", "Rank, 1 is cheapest", "Cheap-hour power, kW", "Cheap-hour bill, EUR", "Tank change since midnight, kg"])
    price = read_data()[0][3840:3864]
    for k, v in enumerate(price):
        r = 18 + k
        values = [k, float(v), f"=B{r}+$B$7", "=$B$9/24", f"=C{r}*D{r}/1000", f"=RANK(B{r},$B$18:$B$41,1)+COUNTIF($B$18:B{r},B{r})-1",
                  f"=MAX(0,MIN($B$6,$B$9-$B$6*(F{r}-1)))", f"=C{r}*G{r}/1000", (f"=I{r - 1}+" if k else "=") + f"G{r}/$B$5-$B$4"]
        for col, value in enumerate(values, 1):
            c = ws.cell(r, col, value)
            c.number_format = "0" if col in (1, 6) else "#,##0.00" if col != 9 else "#,##0.0"
            if col == 2:
                c.font = F(color="0000FF")
    ws["A43"] = "Prices: Bundesnetzagentur, SMARD.de, licence CC BY 4.0. German market."
    g = chart(BarChart, "Power of the electrolyzer", "Hour of the day", "kW")
    g.add_data(Reference(ws, min_col=4, min_row=17, max_row=41), titles_from_data=True)
    g.add_data(Reference(ws, min_col=7, min_row=17, max_row=41), titles_from_data=True)
    g.set_categories(Reference(ws, min_col=1, min_row=18, max_row=41))
    g.series[0].graphicalProperties.solidFill, g.series[1].graphicalProperties.solidFill = "7A7A7A", "1F5FA8"
    ws.add_chart(g, "K4")
    style(ws, {"A": 38, "B": 24, "C": 18, **{c: 15 for c in "DEFGHI"}})


def results(ws):
    r = load()
    ws["A1"], ws["A1"].font = "Power bill of the year 2025 in EUR, from run_all.py", F(bold=True, size=14)
    head(ws, 3, ["Hours the plant can see", *[f"Tank {t} kg" for t in TANKS], "Tank 120 kg, leftover hydrogen worth 6 EUR/kg", "Extra cost with 120 kg"])
    for k, h in enumerate([*HORIZONS, 0], 4):
        ws.cell(k, 1, h or "whole year")
        for col, t in enumerate(TANKS, 2):
            ws.cell(k, col, round(r[t, h, 0.0]["cost_eur"], 2)).number_format = "#,##0"
        if h:
            ws.cell(k, 7, round(r[120, h, 6.0]["cost_eur"], 2)).number_format = "#,##0"
        ws.cell(k, 8, f"=D{k}/$D$14-1").number_format = "0.0%"
    g = chart(LineChart, "Power bill with a tank of 120 kg", "Hours the plant can see", "EUR per year")
    g.add_data(Reference(ws, min_col=4, min_row=3, max_row=13), titles_from_data=True)
    g.add_data(Reference(ws, min_col=7, min_row=3, max_row=13), titles_from_data=True)
    g.set_categories(Reference(ws, min_col=1, min_row=4, max_row=13))
    g.y_axis.scaling.min = 0
    for s in g.series:
        s.smooth = False
    g.y_axis.number_format = "#,##0"
    g.series[0].graphicalProperties.line.solidFill, g.series[1].graphicalProperties.line.solidFill = "1F5FA8", "D9730D"
    ws.add_chart(g, "A17")
    style(ws, {"A": 24, **{c: 14 for c in "BCDEF"}, "G": 26, "H": 16})


def programs(ws):
    ws["A1"], ws["A1"].font = "The same summer week in every program, from compare_tools.py", F(bold=True, size=14)
    head(ws, 3, ["Program", "Bill of the week, EUR", "Solving, seconds", "Start to end, seconds", "Difference to Python, EUR"])
    with open(HERE / "results" / "tools.csv", encoding="utf-8") as f:
        for k, row in enumerate(csv.DictReader(f), 4):
            for col, v in enumerate([row["program"], float(row["cost_eur"]), float(row["solve_s"]), float(row["total_s"]), f"=B{k}-$B$4"], 1):
                ws.cell(k, col, v).number_format = ["General", "0.000000", "0.000", "0.00", "0.000000"][col - 1]
    ws.cell(k + 2, 1, "Median of five runs on one processor core of a cloud computer (2.1 GHz, Linux). MATLAB was not installed there.")
    style(ws, {"A": 30, "B": 22, "C": 18, "D": 22, "E": 26})


if __name__ == "__main__":
    wb = Workbook()
    wb.active.title = "Calculator"  # before the chart, because charts store the sheet name
    calculator(wb.active)
    results(wb.create_sheet("Results"))
    programs(wb.create_sheet("Programs"))
    for ws in wb:
        ws.sheet_view.showGridLines = False
        ws.page_setup.orientation, ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = "landscape", 1, 0
        ws.sheet_properties.pageSetUpPr.fitToPage = True
    wb.save(HERE / "results" / "calculator.xlsx")
