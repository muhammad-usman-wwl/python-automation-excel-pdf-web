"""One command runs the whole automation pipeline."""
from excel_report import build_excel
from pdf_report import build_pdf
from extract_pdf import extract
from web_scrape import scrape

if __name__ == "__main__":
    build_excel()
    build_pdf()
    extract()
    scrape()
    print("all tasks done")
