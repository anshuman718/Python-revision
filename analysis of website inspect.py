import json
import pandas as pd
import requests

url="https://github.com/anshuman718/Python-revision/recently-touched-branches"


headers = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "application/json, text/plain, */*",
}

resp = requests.get(url, headers=headers, timeout=15)
resp.raise_for_status()

data = resp.json()  # parses JSON into Python dict or list

# Save raw JSON so you don't lose it
with open("raw_data.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

# Convert to DataFrame if it's a list of records or has a nested list
if isinstance(data, list):
    df = pd.DataFrame(data)
    print(df.head())
    df.to_csv("data.csv", index=False)
else:
    print("Top-level keys:", list(data.keys()) if isinstance(data, dict) else type(data))