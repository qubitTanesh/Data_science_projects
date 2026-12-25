import re
from urllib.parse import urljoin

import pandas as pd
import requests
from bs4 import BeautifulSoup


URL = "https://books.toscrape.com/"
OUTPUT_FILE = "books_to_scrape.csv"
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/157.0.0.0 Safari/537.36"
    )
}


def clean_text(text):
    """Normalize whitespace and trim text extracted from HTML."""
    return re.sub(r"\s+", " ", text).strip()


response = requests.get(URL, headers=HEADERS, timeout=30)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")
books = []

for book in soup.select("article.product_pod"):
    title_link = book.select_one("h3 a")
    price = book.select_one(".price_color")
    availability = book.select_one(".availability")
    rating_element = book.select_one(".star-rating")

    books.append(
        {
            "title": clean_text(title_link.get("title", title_link.get_text())),
            "price": clean_text(price.get_text()) if price else "",
            "availability": clean_text(availability.get_text()) if availability else "",
            "rating": (
                rating_element.get("class", ["", ""])[1]
                if rating_element and len(rating_element.get("class", [])) > 1
                else ""
            ),
            "product_url": urljoin(URL, title_link.get("href", "")),
        }
    )

df = pd.DataFrame(books)
df.to_csv(OUTPUT_FILE, index=False, encoding="utf-8")

print(f"Saved {len(df)} books to {OUTPUT_FILE}")
