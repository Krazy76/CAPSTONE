import pandas as pd
import requests
import json
import time

INPUT_FILE = "data/processed/cleaned_data.csv"
OUTPUT_FILE = "data/processed/labeled_data.csv"
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "mistral"  # or llama3

def create_prompt(text):
    return f"""
You are a financial NLP classifier.

Classify the following news article into:

1. Macro (economic level)
2. Industry (sector)
3. Entity (company or organisation)

If the article is NOT financial, return:

{{
  "macro": "None",
  "industry": "None",
  "entity": "None"
}}

Return ONLY valid JSON:

{{
  "macro": "",
  "industry": "",
  "entity": ""
}}

Article:
{text}
"""

def label_article(text):
    prompt = create_prompt(text)

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL,
                "prompt": prompt,
                "stream": False
            }
        )

        result = response.json()["response"]
        return result

    except Exception as e:
        print("Error:", e)
        return None

def parse_label(label_text):
    try:
        # Strip markdown code fences if Mistral wraps response in ```json ... ```
        clean = label_text.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
        return json.loads(clean)
    except:
        return {
            "macro": None,
            "industry": None,
            "entity": None
        }

def run_labeling():
    df = pd.read_csv(INPUT_FILE)

    macros = []
    industries = []
    entities = []

    for i, text in enumerate(df["text"]):
        print(f"Processing {i+1}/{len(df)}")

        result = label_article(text)

        parsed = parse_label(result) if result else {
            "macro": None,
            "industry": None,
            "entity": None
        }

        macros.append(parsed["macro"])
        industries.append(parsed["industry"])
        entities.append(parsed["entity"])

        time.sleep(1)  # prevent overload

    df["macro"] = macros
    df["industry"] = industries
    df["entity"] = entities

    df.to_csv(OUTPUT_FILE, index=False)
    print("Saved labeled dataset.")

# FIX: moved outside run_labeling() — was indented inside the function before
if __name__ == "__main__":
    run_labeling()