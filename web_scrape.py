"""Fetch quotes from a practice website and save them as CSV.

quotes.toscrape.com exists for scraping practice. On real sites, always
check the terms of use and robots.txt first, and be gentle with requests.
"""
import csv
from pathlib import Path

import requests
from bs4 import BeautifulSoup

BASE = Path(__file__).parent
URL = "https://quotes.toscrape.com/"


def scrape():
    response = requests.get(URL, timeout=15,
                            headers={"User-Agent": "Mozilla/5.0 (automation demo)"})
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    quotes = []
    for block in soup.select("div.quote"):
        text = block.select_one("span.text").get_text(strip=True)
        author = block.select_one("small.author").get_text(strip=True)
        quotes.append({"quote": text, "author": author})

    out = BASE / "output" / "quotes.csv"
    out.parent.mkdir(exist_ok=True)
    with open(out, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["quote", "author"])
        writer.writeheader()
        writer.writerows(quotes)

    print(f"saved {len(quotes)} quotes to {out.name}")
    for q in quotes[:3]:
        print("-", q["author"] + ":", q["quote"][:70] + "...")
    return out


if __name__ == "__main__":
    scrape()
