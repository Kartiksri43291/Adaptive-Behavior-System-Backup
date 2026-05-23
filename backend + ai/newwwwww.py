import asyncio
import google.generativeai as genai

# Configure Gemini API Key
genai.configure(api_key="AIzaSyCa_R2iEN8HRkSsB72wuV5tKQqwmxMeYhc")

model = genai.GenerativeModel("gemini-1.5-flash")

# Your category dictionary
dict1 = {
    "evergreen_categories": ["mobiles", "laptops", "headphones", "smartwatches", "bedsheets", "casual_shoes", "Chargers & Cables", "earbuds", "face_wash", "headphones", "jeans", "kitchen_appliances", "powerbanks"],
    "summer_categories": ["air_conditioners", "baby_clothes", "sunglasses", "cooler_bags", "cotton_curtains", "cotton_kurtas", "face_mist", "flip_flops", "mini_fans", "moisturizers", "shorts", "sunglasses", "sunscreen", "tshirts", "usb_fans", "water_bottles"]
}

# async def detect_query_category(query: str) -> dict:
#     prompt = f"""
# You are a category detection system for an AI-powered e-commerce platform. 

# Your task is to:
# 1. Decide which parent category the query belongs to: "evergreen_categories" or "summer_categories"
# 2. Identify the exact sub-category from the list below.
# 3. Return a JSON object in this format: {{ "parent_category": "...", "sub_category": "..." }}

# Only choose sub-categories from these:

# Evergreen Categories:
# {dict1["evergreen_categories"]}

# Summer Categories:
# {dict1["summer_categories"]}

# Now classify this query: "{query.strip()}"

# If the query does not match anything clearly, return:
# {{ "parent_category": "unknown", "sub_category": "unknown" }}
# """

#     try:
#         response = model.generate_content(prompt)
#         category_info = response.text.strip()

#         # Handle possible code formatting
#         if category_info.startswith("```json"):
#             category_info = category_info.strip("```json").strip("```").strip()

#         import json
#         return json.loads(category_info)
#     except Exception as e:
#         print("Error from Gemini category detection:", e)
#         return {"parent_category": "unknown", "sub_category": "unknown"}
    


async def detect_query_category(query: str) -> dict:
    import json
    import re
    import google.generativeai as genai

    # Replace with your actual dict1
    dict1 = {
        "evergreen_categories": ["mobiles", "laptops", "headphones", "smartwatches", "bedsheets", "casual_shoes",
                                 "Chargers & Cables", "earbuds", "face_wash", "headphones", "jeans",
                                 "kitchen_appliances", "powerbanks"],
        "summer_categories": ["air_conditioners", "baby_clothes", "sunglasses", "cooler_bags", "cotton_curtains",
                              "cotton_kurtas", "face_mist", "flip_flops", "mini_fans", "moisturizers", "shorts",
                              "sunglasses", "sunscreen", "tshirts", "usb_fans", "water_bottles"]
    }

    genai.configure(api_key="AIzaSyCa_R2iEN8HRkSsB72wuV5tKQqwmxMeYhc")
    model = genai.GenerativeModel("gemini-1.5-flash")

    # Format subcategory lists for the prompt
    evergreen_list = "\n".join(f"- {item}" for item in dict1["evergreen_categories"])
    summer_list = "\n".join(f"- {item}" for item in dict1["summer_categories"])

    # Prompt construction
    prompt = f"""
You are a category detection system for an AI-powered e-commerce platform.

Your task is to:
1. Decide the parent category: either "evergreen_categories" or "summer_categories"
2. Choose the correct sub-category from the list provided.
3. Return ONLY a JSON object in the following format (without explanations or markdown): 
{{ "parent_category": "...", "sub_category": "..." }}

Sub-categories you can choose from:

Evergreen Categories:
{evergreen_list}

Summer Categories:
{summer_list}

Query: "{query.strip()}"

If the query doesn't clearly match anything, return:
{{ "parent_category": "unknown", "sub_category": "unknown" }}
"""

    try:
        response = model.generate_content(prompt)
        category_info = response.text.strip()

        # Debug print
        print("Raw Gemini Response:\n", category_info)

        # Extract JSON from response
        match = re.search(r'\{[\s\S]*?\}', category_info)
        if match:
            category_info = match.group(0)

        return json.loads(category_info)

    except Exception as e:
        print("Error from Gemini category detection:", e)
        return {"parent_category": "unknown", "sub_category": "unknown"}


import asyncio

if __name__ == "__main__":
    query = "HP Victus Intel Core i5 13th Gen 13420H - (16 GB/512 GB SSD/Windows 11 Home/6 GB Graphics/NVIDIA GeForce RTX 3050) 15-fa2700TX Gaming Laptop  (15.6 inch, Mica Silver Color, 2.29 Kg, With MS Office)"  # Replace this with any product query you want to test

    result = asyncio.run(detect_query_category(query))
    print("LLM Classified Result:")
    print(result)


