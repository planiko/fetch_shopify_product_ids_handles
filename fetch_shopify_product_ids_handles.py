import csv
import json
import glob
import os

OUTPUT_CSV = "product_ids_handles.csv"

rows = []
seen_ids = set()

# Find every JSON file in the same folder as this script
json_files = glob.glob("products*.json")

# Sort files by name so they are processed in order
json_files.sort()

print("Found these JSON files:")
for filename in json_files:
    print(" -", filename)

print()

for filename in json_files:
    print("Reading:", filename)

    with open(filename, "r", encoding="utf-8") as file:
        data = json.load(file)

    products = data.get("products", [])

    print("Found", len(products), "products in", filename)

    for product in products:
        product_id = product.get("id")
        handle = product.get("handle")

        if product_id is None or handle is None:
            continue

        if product_id in seen_ids:
            continue

        seen_ids.add(product_id)

        rows.append({
            "id": product_id,
            "handle": handle
        })

with open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["id", "handle"])
    writer.writeheader()
    writer.writerows(rows)

print()
print("Done!")
print("Saved", len(rows), "products to", OUTPUT_CSV)
print("CSV location:", os.path.abspath(OUTPUT_CSV))