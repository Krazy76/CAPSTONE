import requests
import json
import os
from datetime import datetime

API_KEY = "c1fb552c387742e5ae2fd3183a27088e"

BASE_URL = "https://newsapi.org/v2/top-headlines"

# Create raw data folder if it doesn't exist
os.makedirs("data/raw", exist_ok=True)


def fetch_news(category="business", country="us"):
    params = {
        "apiKey": API_KEY,
        "category": category,
        "country": country,
        "pageSize": 50
    }

    response = requests.get(BASE_URL, params=params)
    data = response.json()

    return data


def save_raw_data(data, category):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"data/raw/news_{category}_{timestamp}.json"

    with open(filename, "w") as f:
        json.dump(data, f, indent=4)

    print(f"Saved: {filename}")


def run_extraction():
    categories = ["business", "sports"]  # financial + negative samples

    for category in categories:
        print(f"Fetching {category} news...")
        data = fetch_news(category)
        save_raw_data(data, category)


if __name__ == "__main__":
    run_extraction()