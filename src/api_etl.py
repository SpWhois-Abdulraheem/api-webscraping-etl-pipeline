# import required libraries for api data_fetch()

import requests
import pandas as pd
import logging
import os


# logging configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("api_etl.log"),
        logging.StreamHandler()
    ]
)

# Fetch and transformation function


def fetch_api_data():
    try:
        logging.info("Starting API data extraction....")

        url = "https://jsonplaceholder.typicode.com/users"
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        users_list = []

        for user in data:
            try:
                users_list.append({
                    "name": user.get("name"),
                    "username": user.get("username"),
                    "email": user.get("email"),
                    "city": user.get("address", {}).get("city"),
                    "company": user.get("company", {}).get("name")

                })
            except Exception as e:
                logging.warning(f"Skipping record due to error: {e}")

        df = pd.DataFrame(users_list)

        logging.info(f"Extraction completed: {len(df)} records")

        return df
    except Exception as e:
        logging.error(f"Error fetching API data: {e}")
        return pd.DataFrame()


df = fetch_api_data()
print(df.head())


# data cleaning
def api_clean_data(df):
    try:
        logging.info("Starting data cleaning....")

        if df.empty:
            logging.warning("Received empty dataset")
            return df
        # standardizing column names
        df.columns = df.columns.str.lower().str.replace(" ", "_")

        # Handling Missing Values
        df = df.fillna("unknown")

        logging.info("Data cleaning completed successfully")

        return df
    except Exception as e:
        logging.error(f"Error during data cleaning: {e}")
        return pd.DataFrame()


cleaned_df = api_clean_data(df)
print(cleaned_df.head())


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

    users = fetch_api_data()

    # save raw data
    save_data(users, "apidata/raw/users_raw.csv")

    # transform
    clean_users = api_clean_data(users)

    # save clean data
    save_data(clean_users, "apidata/processed/users_clean.csv")

    logging.info("Pipeline completed successfully")


if __name__ == "__main__":
    main()
