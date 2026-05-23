# category detection and product search service using Google Gemini API

import os
import re
import json
import random
import aiofiles
from google import genai

from config import STORAGE_DIR, SCRAPED_FILE, LAST_QUERY_FILE
from domain.categories import dict1, dict2, seasonal_categories
from services.scrape_service import scrape_flipkart_query
from models.schema import NewProduct
from fastapi import Query, HTTPException
from dotenv import load_dotenv
load_dotenv()
GEMINI_KEY = os.getenv("GEMINI_API_KEY")

# Make sure your seasonal_categories dictionary is already defined
# seasonal_categories = { "evergreen_categories": {...}, "summer_categories": {...} }

async def detect_query_category(query: str) -> dict:
    dict1 = {
        "evergreen_categories": list(seasonal_categories["evergreen_categories"].keys()),
        "summer_categories": list(seasonal_categories["summer_categories"].keys()),
        "rainy_categories": list(seasonal_categories["rainy_categories"].keys()),
        "winter_categories": list(seasonal_categories["winter_categories"].keys())
    }

    # Initialize the client once per process (not per request)
    client = genai.Client(api_key=GEMINI_KEY)

    evergreen_list = "\n".join(f"- {item}" for item in dict1["evergreen_categories"])
    summer_list = "\n".join(f"- {item}" for item in dict1["summer_categories"])
    rainy_list = "\n".join(f"- {item}" for item in dict1["rainy_categories"])
    winter_list = "\n".join(f"- {item}" for item in dict1["winter_categories"])

    prompt = f"""
You are a category detection system for an AI-powered e-commerce platform.

Your task is to:
1. Decide the parent category: either "evergreen_categories" or "summer_categories" or "rainy_categories" or "winter_categories"
2. Choose the correct sub-category from the list provided.
3. Do NOT invent new categories.
4. Return ONLY a JSON object in the following format (without explanations or markdown): 
{{ "parent_category": "...", "sub_category": "..." }}

Sub-categories you can choose from:

Evergreen Categories:
{evergreen_list}

Summer Categories:
{summer_list}

Rainy Categories:
{rainy_list}

Winter Categories:
{winter_list}

Query: "{query.strip()}"

If the query doesn't clearly match anything, return:
{{ "parent_category": "unknown", "sub_category": "unknown" }}
"""

    try:
        # Use the new generate_content() method
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        category_info = response.text.strip()

        # Extract JSON block safely
        match = re.search(r'\{[\s\S]*?\}', category_info)
        if match:
            category_info = match.group(0)
            return json.loads(category_info)
        else:
            raise ValueError("No valid JSON returned by Gemini")

    except Exception as e:
        print("❌ Error from Gemini category detection:", e)
        return {"parent_category": "unknown", "sub_category": "unknown"}



async def search_products(
    query: str = Query(..., min_length=1),
    offset: int = Query(0, ge=0),
    limit: int = Query(12, ge=1)
):
    query = query.strip().lower()
    matched_category = None
    for cat_key, synonyms in dict2.items():
        if query in synonyms:
            matched_category = cat_key
            break

    if (matched_category):
    
        parent_folder = None
        for folder, categories in dict1.items():
            if matched_category in categories:
                parent_folder = folder
                break

        if not parent_folder:
            raise HTTPException(status_code=404, detail="Matching folder not found.")

        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        PROJECT_ROOT = os.path.dirname(BASE_DIR)

        json_file_path = os.path.join(PROJECT_ROOT, "database" ,parent_folder, f"{matched_category}.json")

        if not os.path.exists(json_file_path):
            raise HTTPException(status_code=404, detail="Product file not found.")

        try:
            async with aiofiles.open(json_file_path, "r", encoding="utf-8") as f:
                content = await f.read()
                data = json.loads(content)

            random.shuffle(data)

            # Cyclic pagination function
            def cyclic_slice(data, offset, limit):
                n = len(data)
                result = []
                for i in range(limit):
                    index = (offset + i) % n  # Wrap around using modulo
                    result.append(data[index])
                return result

            paginated = cyclic_slice(data, offset, limit)

            return [NewProduct(**item) for item in paginated]
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Failed to load products: {str(e)}")

    # ✅ Try product-specific handling (Part-2 query)
    else:
        try:
            category_info = await detect_query_category(query)
            parent_cat = category_info.get("parent_category", "unknown")
            sub_cat = category_info.get("sub_category", "unknown")

            if parent_cat != "unknown" and sub_cat != "unknown":
                category_key = sub_cat
                category_details = seasonal_categories.get(parent_cat, {}).get(category_key)

                if category_details:
                    # 🔍 Check last query
                    last_scraped_query = ""
                    if os.path.exists(LAST_QUERY_FILE):
                        async with aiofiles.open(LAST_QUERY_FILE, "r", encoding="utf-8") as f:
                            try:
                                content = await f.read()
                                last_scraped_query = json.loads(content).get("query", "").strip().lower()
                            except:
                                pass

                    # 🧠 Only scrape if scrape_query is different
                    if query != last_scraped_query :
                        print(f"📡 Scraping because scraping_query is new: '{query}'")
                        await scrape_flipkart_query(
                            query=query,
                            category_name=category_key,
                            selector_type=category_details["selector_type"],
                            selector_value=category_details["selector_value"],
                            max_items=10
                        )

                        # 📂 Update last_scraped_query file
                        async with aiofiles.open(LAST_QUERY_FILE, "w", encoding="utf-8") as f:
                            await f.write(json.dumps({"query": query}))

                    else:
                        print(f"✅ Using cached data for last scraped_query: '{query}'")

                    # 📂 Load products
                    async with aiofiles.open(SCRAPED_FILE, "r", encoding="utf-8") as f:
                        content = await f.read()
                        data = json.loads(content)

                    random.shuffle(data)

                    def cyclic_slice(data, offset, limit):
                        n = len(data)
                        return [data[(offset + i) % n] for i in range(limit)]

                    paginated = cyclic_slice(data, offset, limit)
                    return [NewProduct(**item) for item in paginated]

        except Exception as e:
            print(f"❌ Error during category detection or scraping: {e}")

    # ❌ Nothing found or failed
    raise HTTPException(status_code=404, detail="No results found.")

