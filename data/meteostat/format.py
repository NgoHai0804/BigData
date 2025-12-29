import json
import csv

INPUT_JSON = "meteostat_48820_1900_2026.json"
OUTPUT_CSV = "meteostat_48820_1900_2026.csv"

with open(INPUT_JSON, "r", encoding="utf-8") as f:
    raw = json.load(f)

data = raw["data"]

if not data:
    raise ValueError("No data found")

fieldnames = data[0].keys()

with open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(data)

print(f"✅ Converted {len(data)} rows to CSV")
