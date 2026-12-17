"""Verify the generated workbook: sheets, formula and summary values."""
from pathlib import Path

from openpyxl import load_workbook

BASE = Path(__file__).parent


def verify():
    wb = load_workbook(BASE / "output" / "sales-report.xlsx")
    print("sheets:", wb.sheetnames)
    sales = wb["Sales"]
    print("sales rows:", sales.max_row - 2, "data rows plus header and total")
    print("total cell formula:", sales.cell(row=sales.max_row, column=5).value)
    summary = wb["Summary"]
    for row in summary.iter_rows(min_row=2, values_only=True):
        print("summary:", row[0], row[1])


if __name__ == "__main__":
    verify()
