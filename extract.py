import requests
from bs4 import BeautifulSoup
import pandas as pd

def extract_books():
    url = "http://books.toscrape.com/catalogue/category/books_1/index.html"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    books = []

    for item in soup.select("article.product_pod"):
        title = item.h3.a["title"]
        price = item.select_one("p.price_color").text
        availability = item.select_one("p.instock.availability").text.strip()
        books.append({"title": title, "price": price, "availability": availability})

    return pd.DataFrame(books)

if __name__ == "__main__":
    df = extract_books()
    df.to_csv("data/raw_books.csv", index=False)
    print("Extraction terminée : data/raw_books.csv")
