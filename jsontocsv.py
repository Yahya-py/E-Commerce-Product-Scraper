import json
import csv

# Load your extracted product data
with open("all_products.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# Define CSV fieldnames based on known JSON keys
fieldnames = ["title", "price", "image", "brand", "method", "url", "success", "time_taken"]

# Write to CSV
with open("all_products.csv", "w", encoding="utf-8", newline='') as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(data)

print("✅ Converted to all_products.csv")