# import required libraries for api data_fetch()

import requests
from bs4 import BeautifulSoup
import pandas as pd
import logging
import os


# logging configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("webscraping_etl.log"),
        logging.StreamHandler()
    ]
)

# data extraction function


def scrape_books_data():
    try:
        logging.info("Starting web scraping...")

        base_url = "https://books.toscrape.com/catalogue/page-{}.html"
        books = []

        for page in range(1, 6):
            url = base_url.format(page)
            response = requests.get(url)
            response.raise_for_status()

            soup = BeautifulSoup(response.text, "html.parser")
            articles = soup.find_all("article", class_="product_pod")

            for article in articles:
                try:
                    title = article.h3.a["title"]
                    price = article.find("p", class_="price_color").text
                    rating = article.p["class"][1]

                    books.append({
                        "title": title,
                        "price": price,
                        "rating": rating
                    })

                except Exception as e:
                    logging.warning(f"Skipping book due to error: {e}")

        df = pd.DataFrame(books)

        logging.info("Web scraping completed successfully")

        return df

    except Exception as e:
        logging.error(f"Error during scraping: {e}")
        return pd.DataFrame()


df = scrape_books_data()
print(df.head())

# data cleaning


def book_clean_data(df):
    try:
        logging.info("Starting data cleaning...")

        if df.empty:
            logging.warning("Received empty dataset")
            return df
        # standardizing column names
        df.columns = df.columns.str.lower().str.replace(" ", "_")

        # fill missing values
        df = df.fillna("unknown")

        # clean price and rating
        if "price" in df.columns:

            df["price"] = df["price"].str.replace("Â£", "", regex=False)
            df["price"] = pd.to_numeric(df["price"], errors="coerce")

            rating_map = {
                "One": 1,
                "Two": 2,
                "Three": 3,
                "Four": 4,
                "Five": 5
            }

            df["rating"] = df["rating"].map(rating_map)

        logging.info(f"Cleaned dataset shape: {df.shape}")
        logging.info(f"Remaining missing values:\n{df.isnull().sum()}")

        logging.info("Data cleaning completed successfully")

        return df

    except Exception as e:
        logging.error(f"Error during data cleaning: {e}")
        return pd.DataFrame()


books = scrape_books_data()
clean_books = book_clean_data(books)
print(clean_books.head())


def save_data(df, filename):
    try:
        logging.info(f"Saving data to {filename}...")

        if df.empty:
            logging.warning("No data to save.")
            return

        # Create folder if not exist
        os.makedirs(os.path.dirname(filename), exist_ok=True)

        df.to_csv(filename, index=False)

        logging.info(f"Data successfullly saved to {filename}")

    except Exception as e:
        logging.error(f"Error saving data: {e}")


def main():
    logging.info("Pipeline started")

    books = scrape_books_data()

    # save raw data
    save_data(books, "webdata/raw/books_raw.csv")

    # transform
    clean_books = book_clean_data(books)

    # save clean data
    save_data(clean_books, "webdata/processed/books_clean.csv")

    logging.info("Pipeline completed successfully")


if __name__ == "__main__":
    main()
