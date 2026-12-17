# Python Automation - Excel, PDF and Web Tasks

Four real automations from the Simplified Dev Code Camp video
"Stop Doing Boring Tasks by Hand - Python Automation for Excel, PDF
and Web Tasks Step by Step".

## What it does

- `excel_report.py` - builds a formatted Excel sales report from
  `data/sales.csv` (styled header, filters, live SUM formula, summary
  sheet with a bar chart) using openpyxl
- `verify.py` - opens the generated workbook and checks sheets, rows
  and the total formula
- `pdf_report.py` - generates a clean PDF sales summary with ReportLab
- `extract_pdf.py` - reads the PDF back with pypdf and pulls out the
  title and grand total
- `web_scrape.py` - fetches quotes from quotes.toscrape.com (a site
  built for scraping practice) with requests and Beautiful Soup, and
  saves them to `output/quotes.csv`
- `main.py` - runs the whole pipeline with one command

## Run it

1. `python3 -m venv .venv`
2. `.venv/bin/pip install -r requirements.txt`
3. `.venv/bin/python main.py`

Outputs land in the `output/` folder: `sales-report.xlsx`,
`sales-summary.pdf` and `quotes.csv`.

Only scrape websites that allow it. Always check the terms of use and
robots.txt first, set a timeout, and be gentle with requests.
