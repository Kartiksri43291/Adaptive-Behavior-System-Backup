# Building the evergreen.json and summer.json

import os
import json

# Define the evergreen_categories folder
base_dir = os.path.dirname(__file__)
folder_path = os.path.join(base_dir, "winter_categories")
output_path = os.path.join(base_dir, "winter_category.json")

all_products = []

# Loop through all .json files in evergreen_categories folder
for file_name in os.listdir(folder_path):
    if file_name.endswith(".json"):
        file_path = os.path.join(folder_path, file_name)
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                products = json.load(f)
                all_products.extend(products)
                print(f"✅ Loaded {len(products)} from {file_name}")
        except Exception as e:
            print(f"❌ Error reading {file_name}: {e}")

# Save combined products to summer_category.json
try:
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(all_products, f, indent=2, ensure_ascii=False)
        print(f"📦 Merged {len(all_products)} products into evergreen_category.json")
except Exception as e:
    print(f"❌ Failed to write evergreen_category.json: {e}")
