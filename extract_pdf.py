"""Read text back out of the PDF we generated, with pypdf."""
from pathlib import Path

from pypdf import PdfReader

BASE = Path(__file__).parent


def extract():
    pdf = BASE / "output" / "sales-summary.pdf"
    reader = PdfReader(str(pdf))
    print(f"{pdf.name}: {len(reader.pages)} page(s)")
    text = "\n".join(page.extract_text() or "" for page in reader.pages)
    for line in text.splitlines():
        if "Grand total" in line or "Sales Summary" in line:
            print("found:", line.strip())
    return text


if __name__ == "__main__":
    extract()
