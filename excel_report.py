"""Build a formatted Excel sales report from data/sales.csv."""
import csv
from collections import defaultdict
from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import get_column_letter

BASE = Path(__file__).parent
ROWS = list(csv.DictReader(open(BASE / "data" / "sales.csv")))
for row in ROWS:
    row["units"] = int(row["units"])
    row["unit_price"] = float(row["unit_price"])
    row["revenue"] = round(row["units"] * row["unit_price"], 2)


def build_excel():
    wb = Workbook()
    ws = wb.active
    ws.title = "Sales"
    header_fill = PatternFill("solid", fgColor="1F4E79")
    header_font = Font(bold=True, color="FFFFFF")

    headers = ["Date", "Product", "Units", "Unit Price", "Revenue"]
    ws.append(headers)
    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font

    for row in ROWS:
        ws.append([row["date"], row["product"], row["units"],
                   row["unit_price"], row["revenue"]])

    total_row = ws.max_row + 1
    ws.cell(row=total_row, column=4, value="Grand total").font = Font(bold=True)
    total_cell = ws.cell(row=total_row, column=5,
                         value=f"=SUM(E2:E{total_row - 1})")
    total_cell.font = Font(bold=True)
    total_cell.number_format = '"$"#,##0.00'
    for col, width in enumerate([14, 24, 10, 14, 14], start=1):
        ws.column_dimensions[get_column_letter(col)].width = width
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions

    # Summary sheet: revenue per product, plus a bar chart.
    totals = defaultdict(float)
    for row in ROWS:
        totals[row["product"]] += row["revenue"]
    summary = wb.create_sheet("Summary")
    summary.append(["Product", "Revenue"])
    for cell in summary[1]:
        cell.fill = header_fill
        cell.font = header_font
    for product, revenue in sorted(totals.items(), key=lambda x: -x[1]):
        summary.append([product, round(revenue, 2)])
    summary.column_dimensions["A"].width = 24
    summary.column_dimensions["B"].width = 14

    chart = BarChart()
    chart.title = "Revenue by Product"
    chart.y_axis.title = "Revenue ($)"
    data = Reference(summary, min_col=2, min_row=1, max_row=summary.max_row)
    cats = Reference(summary, min_col=1, min_row=2, max_row=summary.max_row)
    chart.add_data(data, titles_from_data=True)
    chart.set_categories(cats)
    chart.legend = None
    chart.width = 17
    chart.height = 8.5
    summary.add_chart(chart, "D2")
    for sheet in (ws, summary):
        sheet.page_setup.orientation = "landscape"
        sheet.page_setup.fitToWidth = 1
        sheet.page_setup.fitToHeight = 1
        sheet.sheet_properties.pageSetUpPr.fitToPage = True

    out = BASE / "output" / "sales-report.xlsx"
    out.parent.mkdir(exist_ok=True)
    wb.save(out)
    grand = sum(row["revenue"] for row in ROWS)
    print(f"wrote {out.name}: {len(ROWS)} rows, grand total ${grand:,.2f}")
    return out


if __name__ == "__main__":
    build_excel()
