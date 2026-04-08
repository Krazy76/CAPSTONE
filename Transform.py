import json
import os
import pandas as pd

RAW_PATH = "data/raw"
PROCESSED_PATH = "data/processed"

os.makedirs(PROCESSED_PATH, exist_ok=True)


def load_raw_files():
    data = []

    for file in os.listdir(RAW_PATH):
        if file.endswith(".json"):
            with open(os.path.join(RAW_PATH, file)) as f:
                json_data = json.load(f)
                articles = json_data.get("articles", [])

                for article in articles:
                    data.append({
                        "title": article.get("title"),
                        "content": article.get("content"),
                        "source": article.get("source", {}).get("name"),
                        "publishedAt": article.get("publishedAt"),
                        "category": "business" if "business" in file else "sports"
                    })

    return pd.DataFrame(data)


def clean_data(df):
    # Remove nulls
    df = df.dropna(subset=["title", "content"])

    # Remove duplicates
    df = df.drop_duplicates(subset=["title"])

    # Combine title + content
    df["text"] = df["title"] + " " + df["content"]

    # Optional: trim text length (for LLM later)
    df["text"] = df["text"].str.slice(0, 1000)

    return df


def add_labels(df):
    # Financial vs non-financial
    df["is_financial"] = df["category"].apply(
        lambda x: 1 if x == "business" else 0
    )

    return df


def save_processed(df):
    output_file = os.path.join(PROCESSED_PATH, "cleaned_data.csv")
    df.to_csv(output_file, index=False)
    print(f"Saved processed data: {output_file}")


def run_transformation():
    df = load_raw_files()
    df = clean_data(df)
    df = add_labels(df)
    save_processed(df)


if __name__ == "__main__":
    run_transformation()