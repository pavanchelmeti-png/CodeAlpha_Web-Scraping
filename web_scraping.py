import requests
from bs4 import BeautifulSoup
import pandas as pd
import time


BASE_URL = "https://books.toscrape.com/catalogue/category/books_1/index.html"

books = []

# Scrape first 5 pages = 100 books
for page in range(1, 6):

    url = BASE_URL.format(page)

    print(f"Scraping page {page}...")

    response = requests.get(url, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    # Find all books on the page
    book_containers = soup.select("article.product_pod")

    for book in book_containers:

        # Book title
        title = book.h3.a.get("title")

        # Price
        price = book.select_one(".price_color").get_text(strip=True)

        # Availability
        availability = book.select_one(".availability").get_text(" ", strip=True)

        # Rating
        rating_element = book.select_one("p.star-rating")
        rating = rating_element.get("class")[1]

        # Book URL
        relative_url = book.h3.a.get("href")

        book_url = "https://books.toscrape.com/catalogue/" + relative_url

        # Store information
        books.append({
            "Title": title,
            "Price": price,
            "Rating": rating,
            "Availability": availability,
            "URL": book_url
        })

    # Wait before requesting next page
    time.sleep(1)


# Convert to DataFrame
df = pd.DataFrame(books)

# Save data
df.to_csv("books_data.csv", index=False)

print("\nScraping completed!")
print(f"Total books scraped: {len(df)}")

print("\nFirst 5 records:")
print(df.head())