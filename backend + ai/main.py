
# cd "backend + ai"
# Activate: .\backend_venv_latest\Scripts\Activate.ps1 (PowerShell)
# Run: uvicorn main:app --host 127.0.0.1 --port 8000

import sys
import asyncio
if sys.platform.startswith("win"):
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

import json
import re
import os
import random

import aiofiles
from fastapi import FastAPI, HTTPException,Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from fastapi import FastAPI, Request


from fastapi import FastAPI, Query, HTTPException
from typing import List
from playwright.async_api import async_playwright
import google.generativeai as genai



app = FastAPI()

# ✅ Enable CORS for frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Original product schema from display.json and like.json
class Product(BaseModel):
    id: str
    name: str
    price: int
    originalPrice: Optional[int] = None
    image: str
    rating: float
    numReviews: int
    category: str
    isNew: bool
    isTrending: bool
    discount: int

# ✅ 🔄 NEW schema for search results from new.json
class NewProduct(BaseModel):
    title: str
    price: str
    discount: str
    product_url: str
    image_link: str
    description: Optional[str]
    rating: str
    source: Optional[str]
    category: Optional[str]


dict1 = {
    "evergreen_categories": ["mobiles", "laptops", "headphones", "smartwatches", "bedsheets","casual_shoes","Chargers & Cables","earbuds","face_wash","headphones" ,"jeans" , "kitchen_appliances" ,"powerbanks","trimmers","smart_tvs","office_bags","backpacks"],
    "summer_categories": ["air_conditioners", "baby_clothes", "sunglasses", "cooler_bags" , "cotton_curtains", "cotton_kurtas","face_mist" , "flip_flops" , "mini_" , "moisturizers" ,"shorts"  ,"sunglasses" , "sunscreen",  "tshirts"  ,"usb_fans" , "water_bottles"],
    "rainy_categories": ["raincoats", "umbrellas", "waterproof_backpacks", "waterproof_shoes"],
    "winter_categories": ["blankets", "hoodies", "jackets", "room_heaters", "sweaters", "winter_skin_care"]
}

# -- Dict 2: Synonym mapping

dict2 = {
    "raincoats": ["raincoat","raincoats"],
    "umbrellas": ["umbrella","umbrellas"],
    "waterproof_shoes": ["waterproof shoes","waterproofshoe","waterproofshoes"],
    "waterproof_backpacks": ["waterproof backpacks","waterproofbackpacks","waterproof backpack"],
    "jackets": ["jacket","jackets"],
    "hoodies": ["hoodie","hoodies"],
    "sweaters": ["sweater","sweaters"],
    "blankets": ["blanket","blankets"],
    "room_heaters": ["room heater","room heaters"],
    "winter_skin_care": ["winter skin care","winterskincare","winter skincare"],
    "trimmers": ["trimmer","trimmers"],
    "smart_tvs": ["tvs","tv","televisions","smart tv","smart tvs","smarttv","smarttvs"],
    "office_bags": ["office bags","officebag","officebags"],
    "backpacks": ["backpack","backpacks"],
    "usb_fans":["usb fans","usbfans"],
    "tshirts": ["tshirt","tshirts"],
    "sunscreen": ["sunscreen","sunscreens","sun screen"],
    "shorts": ["shorts","short"],
    "moisturizers": ["moisturizers","moisturizer"],
    "mini_fans": ["mini fans","minifans"],
    "flip_flops": ["flipflop","flipflops","flip flops"],
    "face_mist": ["facemist","face mist"],
    "cotton_kurtas": ["kurtas","curtas","cotton kurtas","curta","kurta"],
    "cotton_curtains": ["curtains","cotton curtains","cottoncurtains"],
    "cooler_bags": ["cooler_bags","coolerbag","coolerbags","cooler bags"],
    "sunglasses": ["sunglass","sunglasses"],
    "water_bottles": ["waterbottles","water bottles","waterbottle","water bottle"],
    "baby_clothes": ["baby clothes","babyclothes"],
    "air_conditioners": ["airconditioners","air conditioners","air_conditioners","aircooler","cooler","ac"],
    "powerbanks": ["powerbank","powerbanks"],
    "kitchen_appliances": ["kitchen","kitchen appliances","kitchen items"],
    "jeans": ["jeans","jean","pants","pant"],
    "face_wash": ["facewash","face wash"],
    "earbuds": ["earbud","earbuds"],
    "Chargers & Cables": ["charger","chargers","cables","cable"],
    "casual_shoes" : ["shoes","casual shoes","casualshoes"],
    "headphones" : ["headphones","headphone"],
    "mobiles": ["mobile", "mobiles", "phone", "phones"],
    "laptops": ["laptop", "laptops"],
    "smartwatches": ["smartwatch", "smartwatches"],
    "bedsheets": ["bedsheet", "bedsheets"]
}



def load_products() -> List[NewProduct]:
    try:
        json_path = os.path.join(os.path.dirname(__file__), "display.json")
        print(f"📁 Loading products from: {json_path}")  # Debug path
        with open(json_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        print(f"📦 Loaded {len(data)} items")
        return [NewProduct(**item) for item in data]
    except Exception as e:
        print(f"❌ Failed loading products.json: {e}")
        raise


# ✅ /products endpoint
@app.get("/products", response_model=List[NewProduct])
async def get_products():
    try:
        products = load_products()
        random.shuffle(products)
        return products
    except Exception as e:
        print(f"❌ Error in /products: {e}")  # Log full error to terminal
        raise HTTPException(status_code=500, detail=str(e))
    
    
from datetime import datetime
import math
import numpy as np
import os
import json

LAMBDA = 0.30
PAST_EMBEDDING_FILE = "past_user_embedding.json"
SESSION_META_FILE = "session_meta.json"
EMBEDDING_SIZE = 384

def today_str():
    return datetime.now().date().isoformat()

def get_last_session_date():
    if not os.path.exists(SESSION_META_FILE):
        return None

    with open(SESSION_META_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f).get("last_session_date")
        except:
            return None
        
def update_session_date():
    with open(SESSION_META_FILE, "w", encoding="utf-8") as f:
        json.dump(
            {"last_session_date": today_str()},
            f,
            indent=2
        )


def apply_time_decay_to_past_embedding_using_session_date():
    if not os.path.exists(PAST_EMBEDDING_FILE):
        return

    # Load past embedding
    with open(PAST_EMBEDDING_FILE, "r", encoding="utf-8") as f:
        past_embedding = np.array(json.load(f))

    # Load last session date
    if not os.path.exists(SESSION_META_FILE):
        return

    with open(SESSION_META_FILE, "r", encoding="utf-8") as f:
        last_session_date_str = json.load(f).get("last_session_date")

    if not last_session_date_str:
        return

    last_session_date = datetime.fromisoformat(last_session_date_str).date()
    today = datetime.now().date()

    delta_days = (today - last_session_date).days

    if delta_days <= 0:
        return  # same day → no decay

    decay_factor = math.exp(-LAMBDA * delta_days)
    decay_factor = max(0.05, decay_factor)  # keep memory essence

    decayed_embedding = (past_embedding * decay_factor).tolist()

    # Save back
    with open(PAST_EMBEDDING_FILE, "w", encoding="utf-8") as f:
        json.dump(decayed_embedding, f)

    print(
        f"🧠 Decay applied using session date | "
        f"days_gap={delta_days} | factor={decay_factor:.4f}"
    )



def initialize_session_if_needed():
    last_session_date = get_last_session_date()
    today = today_str()

    if last_session_date == today:
        print("🟢 Same day → no decay")
        return

    print("🧠 New day → applying decay & regenerating AI picks")

    # ✅ decay using session date ONLY
    apply_time_decay_to_past_embedding_using_session_date()

    # regenerate user_interest.json
    past_embedding = get_past_embedding()
    recommendations = search_similar_items(past_embedding)

    with open(USER_INTEREST_FILE, "w", encoding="utf-8") as f:
        json.dump(recommendations, f, indent=2, ensure_ascii=False)

    update_session_date()



# For " Top Ai picks for you " section
@app.get("/api/ai-recommendations", response_model=List[NewProduct])
async def get_ai_recommendations():
    try:
        base_dir = os.path.dirname(__file__)

        # for users having search history
        user_interest_path = os.path.join(base_dir, "user_interest.json")

        # for new users
        display_path = os.path.join(base_dir, "display.json")

        # Check if user_interest.json exists and is non-empty
        if os.path.exists(user_interest_path):
            initialize_session_if_needed()
            with open(user_interest_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                if data:  
                    print("✅ Loaded user_interest.json")
                    return [NewProduct(**item) for item in data]
                else:
                    print("⚠️ User_interest.json is empty. New User logged in !!.Falling back to display.json")

        # Fallback to display.json
        with open(display_path, "r", encoding="utf-8") as f:
            data = json.load(f)
            print("🔄 Fallback: Loaded display.json")
            return [NewProduct(**item) for item in data]

    except Exception as e:
        print(f"❌ Error loading recommendations: {e}")
        raise HTTPException(status_code=500, detail=str(e))
    


def load_products_from_file(filename: str) -> List[dict]:
    path = os.path.join(os.path.dirname(__file__),"database", filename)
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


# For " You might like " section
def load_like_products() -> List[NewProduct]:
    try:
        summer_data = load_products_from_file("summer_category.json")
        evergreen_data = load_products_from_file("evergreen_category.json")

        summer_sample = random.sample(summer_data, min(30, len(summer_data)))
        evergreen_sample = random.sample(evergreen_data, min(10, len(evergreen_data)))

        combined = summer_sample + evergreen_sample
        random.shuffle(combined)

        return [NewProduct(**item) for item in combined]
    except Exception as e:
        print(f"❌ Error in load_like_products: {e}")
        raise HTTPException(status_code=500, detail="Failed to load 'You Might Like' products")


@app.get("/api/you-might-like", response_model=List[NewProduct])
async def get_you_might_like():
    return load_like_products()



# @app.get("/api/ai-recommendations", response_model=List[NewProduct])
# async def get_ai_recommendations():
#     try:
#         json_path = os.path.join(os.path.dirname(__file__), "like.json")
#         with open(json_path, "r", encoding="utf-8") as f:
#             data = json.load(f)
#         return [NewProduct(**item) for item in data]
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))



# def load_like_products() -> List[NewProduct]:
#     json_path = os.path.join(os.path.dirname(__file__), "like.json")
#     with open(json_path, "r", encoding="utf-8") as f:
#         data = json.load(f)

#     return [NewProduct(**item) for item in data]

# @app.get("/api/you-might-like", response_model=List[NewProduct])
# async def get_you_might_like():
#     try:
#         products = load_like_products()
#         random.shuffle(products)
#         return products
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=f"Failed to load like.json: {str(e)}")




# ✅ Load display.json product data
# def load_products() -> List[Product]:
#     json_path = os.path.join(os.path.dirname(__file__), "display.json")
#     with open(json_path, "r") as f:
#         data = json.load(f)
#     return [Product(**item) for item in data]

# @app.get("/products", response_model=List[Product])
# async def get_products():
#     try:
#         products = load_products()
#         random.shuffle(products)  # Shuffle products for randomness
#         return products
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))

# @app.get("/products/{product_id}", response_model=Product)
# async def get_product_by_id(product_id: str):
#     products = load_products()
#     for product in products:
#         if product.id == product_id:
#             return product
#     raise HTTPException(status_code=404, detail="Product not found")

# # ✅ AI recommendations endpoint (using display.json)
# @app.get("/api/ai-recommendations")
# async def get_ai_recommendations():
#     try:
#         json_path = os.path.join(os.path.dirname(__file__), "display.json")
#         with open(json_path, "r") as f:
#             data = json.load(f)
#         return data
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))
    
    

# ✅ You-might-like products (from like.json)
# def load_like_products() -> List[Product]:
#     json_path = os.path.join(os.path.dirname(__file__), "like.json")
#     with open(json_path, "r") as f:
#         data = json.load(f)
#     return [Product(**item) for item in data]

# @app.get("/api/you-might-like", response_model=List[Product])
# async def get_you_might_like():
#     try:
#         products = load_like_products()
#         random.shuffle(products)
#         return products
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))



# ✅ ✅ ✅ NEW: Load search results from new.json using NewProduct model
# def load_new_products() -> List[NewProduct]:
#     json_path = os.path.join(os.path.dirname(__file__), "search.json")
#     with open(json_path, "r") as f:
#         data = json.load(f)
#     return [NewProduct(**item) for item in data]

# @app.get("/api/search", response_model=List[NewProduct])
# async def get_search_products():
#     try:
#         products = load_new_products()
#         return products
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))


# properly working
# @app.get("/api/search", response_model=List[NewProduct])
# async def get_search_products(query: str = Query(..., min_length=1)):
#     query = query.strip().lower()
#     matched_category = None

#     # Step 1: Match user query to a known category
#     for cat_key, synonyms in dict2.items():
#         if query in synonyms:
#             matched_category = cat_key
#             break

#     if not matched_category:
#         raise HTTPException(status_code=404, detail="No matching category found.")

#     # Step 2: Locate which folder the category is in
#     parent_folder = None
#     for folder, categories in dict1.items():
#         if matched_category in categories:
#             parent_folder = folder
#             break

#     if not parent_folder:
#         raise HTTPException(status_code=404, detail="Matching folder not found.")

#     # Step 3: Load the relevant JSON file
#     json_file_path = os.path.join(os.path.dirname(__file__), parent_folder, f"{matched_category}.json")
    
#     if not os.path.exists(json_file_path):
#         raise HTTPException(status_code=404, detail="Product file not found.")

#     try:
#         async with aiofiles.open(json_file_path, "r", encoding="utf-8") as f:
#             content = await f.read()
#             data = json.loads(content)

#         return [NewProduct(**item) for item in data]
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=f"Failed to load products: {str(e)}")


# part 1 query ( final properly working for part 1 query)

# @app.get("/api/search", response_model=List[NewProduct])
# async def get_search_products(
#     query: str = Query(..., min_length=1),
#     offset: int = Query(0, ge=0),
#     limit: int = Query(12, ge=1)
# ):
    
#     query = query.strip().lower()

#     matched_category = None

#     for cat_key, synonyms in dict2.items():
#         if query in synonyms:
#             matched_category = cat_key
#             break

#     if not matched_category:
#         raise HTTPException(status_code=404, detail="No matching category found.")

#     parent_folder = None
#     for folder, categories in dict1.items():
#         if matched_category in categories:
#             parent_folder = folder
#             break

#     if not parent_folder:
#         raise HTTPException(status_code=404, detail="Matching folder not found.")

#     json_file_path = os.path.join(os.path.dirname(__file__), parent_folder, f"{matched_category}.json")

#     if not os.path.exists(json_file_path):
#         raise HTTPException(status_code=404, detail="Product file not found.")

#     try:
#         async with aiofiles.open(json_file_path, "r", encoding="utf-8") as f:
#             content = await f.read()
#             data = json.loads(content)

#         random.shuffle(data)

#         # Cyclic pagination function
#         def cyclic_slice(data, offset, limit):
#             n = len(data)
#             result = []
#             for i in range(limit):
#                 index = (offset + i) % n  # Wrap around using modulo
#                 result.append(data[index])
#             return result

#         paginated = cyclic_slice(data, offset, limit)

#         return [NewProduct(**item) for item in paginated]
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=f"Failed to load products: {str(e)}")



from fastapi import FastAPI, Query, HTTPException
from typing import List
import aiofiles, json, os, random
import google.generativeai as genai
# from latest import scrape_flipkart_category, seasonal_categories
from playwright.async_api import async_playwright
import asyncio
import re


seasonal_categories = {
    "evergreen_categories" : {
        "mobiles": {"url": "https://www.flipkart.com/search?q=mobiles","selector_type": "class","selector_value": "jIjQ8S"},
        "laptops": {"url": "https://www.flipkart.com/search?q=laptops","selector_type": "class","selector_value": "jIjQ8S"},
        "earbuds": {"url": "https://www.flipkart.com/search?q=earbuds","selector_type": "class","selector_value": "RGLWAk"},
        "smartwatches": {"url": "https://www.flipkart.com/search?q=smartwatches","selector_type": "data-id","selector_value": "SMW"},
        "jeans": {"url": "https://www.flipkart.com/search?q=jeans","selector_type": "data-id","selector_value": "JEA"},
        "casual_shoes": {"url": "https://www.flipkart.com/search?q=casual+shoes","selector_type": "data-id","selector_value": "SHO"},
        "kitchen_appliances": {"url": "https://www.flipkart.com/search?q=kitchen+appliances","selector_type": "class","selector_value": "RGLWAk"},
        "face_wash": {"url": "https://www.flipkart.com/search?q=face+wash","selector_type": "class","selector_value": "RGLWAk"},
        "bedsheets": {"url": "https://www.flipkart.com/search?q=bedsheets","selector_type": "class","selector_value": "RGLWAk"},
        "headphones": {"url": "https://www.flipkart.com/search?q=headphones","selector_type": "class","selector_value": "RGLWAk"},
        "powerbanks": {"url": "https://www.flipkart.com/search?q=powerbanks","selector_type": "class","selector_value": "RGLWAk"},
        "Chargers & Cables": {"url": "https://www.flipkart.com/search?q=Chargers&Cables","selector_type": "class","selector_value": "RGLWAk"},
        "trimmers": {"url": "https://www.flipkart.com/search?q=trimmers","selector_type": "class","selector_value": "RGLWAk"},
        "backpacks": {"url": "https://www.flipkart.com/search?q=backpacks","selector_type": "data-id","selector_value": "BKP"},
        "office_bags": {"url": "https://www.flipkart.com/search?q=office+bags","selector_type": "data-id","selector_value": "BKP"},
        "smart_tvs": {"url": "https://www.flipkart.com/search?q=smart+tv","selector_type": "class","selector_value": "jIjQ8S"}
    },
    "summer_categories":{
        "tshirts": {"url": "https://www.flipkart.com/search?q=tshirts", "selector_type": "data-id", "selector_value": "TSH"},
        "shorts": {"url": "https://www.flipkart.com/search?q=shorts+men+women", "selector_type": "data-id", "selector_value": "SRT"},
        "cotton_kurtas": {"url": "https://www.flipkart.com/search?q=cotton+kurtas", "selector_type": "data-id", "selector_value": "KTA"},
        "cooler_bags": {"url": "https://www.flipkart.com/search?q=cooler+bags", "selector_type": "class", "selector_value": "RGLWAk"},
        "sunglasses": {"url": "https://www.flipkart.com/search?q=sunglasses", "selector_type": "data-id", "selector_value": "SGL"},
        "flip_flops": {"url": "https://www.flipkart.com/search?q=flip+flops", "selector_type": "data-id", "selector_value": "SFF"},
        "air_conditioners": {"url": "https://www.flipkart.com/search?q=air+conditioners", "selector_type": "class", "selector_value": "jIjQ8S"},
        "air_coolers": {"url": "https://www.flipkart.com/search?q=air+coolers", "selector_type": "class", "selector_value": "RGLWAk"},
        "usb_fans": {"url": "https://www.flipkart.com/search?q=mini+usb+fans", "selector_type": "class", "selector_value": "RGLWAk"},
        "sunscreen": {"url": "https://www.flipkart.com/search?q=sunscreen", "selector_type": "class", "selector_value": "RGLWAk"},
        "face_mist": {"url": "https://www.flipkart.com/search?q=face+mist", "selector_type": "class", "selector_value": "RGLWAk"},
        "moisturizers": {"url": "https://www.flipkart.com/search?q=non+greasy+moisturizer", "selector_type": "class", "selector_value": "RGLWAk"},
        "cooling_bedsheets": {"url": "https://www.flipkart.com/search?q=cooling+bedsheets", "selector_type": "class", "selector_value": "RGLWAk"},
        "cotton_curtains": {"url": "https://www.flipkart.com/search?q=cotton+curtains", "selector_type": "class", "selector_value": "RGLWAk"},
        "water_bottles": {"url": "https://www.flipkart.com/search?q=insulated+water+bottle", "selector_type": "class", "selector_value": "RGLWAk"},
        "baby_clothes": {"url": "https://www.flipkart.com/search?q=summer+baby+clothes", "selector_type": "data-id", "selector_value": "KPB"},
        "mini_fans": {"url": "https://www.flipkart.com/search?q=portable+mini+fans", "selector_type": "class", "selector_value": "RGLWAk"}
    },
    "winter_categories": {
        "jackets": {"url": "https://www.flipkart.com/search?q=jackets", "selector_type": "data-id", "selector_value": "JCK"},
        "hoodies": {"url": "https://www.flipkart.com/search?q=hoodies", "selector_type": "data-id", "selector_value": "SWS"},
        "sweaters": {"url": "https://www.flipkart.com/search?q=sweaters", "selector_type": "data-id", "selector_value": "SWT"},
        "blankets": {"url": "https://www.flipkart.com/search?q=blankets", "selector_type": "class", "selector_value": "RGLWAk"},
        "room_heaters": {"url": "https://www.flipkart.com/search?q=room+heater", "selector_type": "class", "selector_value": "RGLWAk"},
        "winter_skin_care": {"url": "https://www.flipkart.com/search?q=winter+skin+care", "selector_type": "class", "selector_value": "RGLWAk"}
    },
    "rainy_categories": {
        "umbrellas":{"url":"https://www.flipkart.com/search?q=umbrellas","selector_type":"class","selector_value":"RGLWAk"},
        "raincoats":{"url":"https://www.flipkart.com/search?q=raincoats","selector_type":"data-id","selector_value":"RNC"},
        "waterproof_shoes":{"url":"https://www.flipkart.com/search?q=waterproof+shoes","selector_type":"data-id","selector_value":"SHO"},
        "waterproof_backpacks":{"url":"https://www.flipkart.com/search?q=waterproof+backpacks","selector_type":"data-id","selector_value":"BKP"}
    }
}

from google import genai
import json
import re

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
    client = genai.Client(api_key="AIzaSyChQDO_sYumn_j-EQXR1ZHoxnpFo5yNZ3U")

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

# Usage example (inside an async function)
# category_info = await detect_query_category("latest iPhone 15 Pro Max")
# print(category_info)


## earlier compatible
# async def detect_query_category(query: str) -> dict:
#     dict1 = {
#         "evergreen_categories": list(seasonal_categories["evergreen_categories"].keys()),
#         "summer_categories": list(seasonal_categories["summer_categories"].keys())
#     }

#     genai.configure(api_key="AIzaSyCa_R2iEN8HRkSsB72wuV5tKQqwmxMeYhc")
#     model = genai.GenerativeModel("gemini-1.5-flash")

#     evergreen_list = "\n".join(f"- {item}" for item in dict1["evergreen_categories"])
#     summer_list = "\n".join(f"- {item}" for item in dict1["summer_categories"])

#     prompt = f"""
# You are a category detection system for an AI-powered e-commerce platform.

# Your task is to:
# 1. Decide the parent category: either "evergreen_categories" or "summer_categories"
# 2. Choose the correct sub-category from the list provided.
# 3. Return ONLY a JSON object in the following format (without explanations or markdown): 
# {{ "parent_category": "...", "sub_category": "..." }}

# Sub-categories you can choose from:

# Evergreen Categories:
# {evergreen_list}

# Summer Categories:
# {summer_list}

# Query: "{query.strip()}"

# If the query doesn't clearly match anything, return:
# {{ "parent_category": "unknown", "sub_category": "unknown" }}
# """

#     try:
#         response = model.generate_content(prompt) 
#         category_info = response.text.strip()

#         # Extract JSON block safely
#         match = re.search(r'\{[\s\S]*?\}', category_info)
#         if match:
#             category_info = match.group(0)
#             return json.loads(category_info)
#         else:
#             raise ValueError("No valid JSON returned by Gemini")

#     except Exception as e:
#         print("❌ Error from Gemini category detection:", e)
#         return {"parent_category": "unknown", "sub_category": "unknown"}
    


async def scrape_flipkart_query(query, category_name, selector_type, selector_value, max_items=30, folder="."):
    all_items = []

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context()
        page = await context.new_page()

        await page.goto("https://www.flipkart.com", timeout=60000)
        await asyncio.sleep(3)

        try:
            close_button = await page.query_selector("button._2KpZ6l._2doB4z")
            if close_button:
                await close_button.click()
                await asyncio.sleep(2)
        except:
            pass

        try:
            search_box = await page.query_selector("input[name='q']")
            if search_box:
                await search_box.fill(query)
                await search_box.press("Enter")
                await page.wait_for_load_state("load")
                await asyncio.sleep(2)
        except Exception as e:
            print(f"❌ Search error: {e}")
            await browser.close()
            return []

        print("⏳ Waiting 2 seconds after initial search...")
        await asyncio.sleep(2)

        print("🔁 Refreshing the page to ensure full content load...")
        await page.reload()
        await asyncio.sleep(2)

        selector = f"div[data-id^='{selector_value}']" if selector_type == "data-id" else f"div.{selector_value}"
        await page.wait_for_selector(selector, timeout=60000)
        product_cards = await page.query_selector_all(selector)

        print(f"\n🔍 Found {len(product_cards)} products for query: '{query}'")

        count = 0
        for card in product_cards:
            if count >= max_items:
                break

            try:
                title = "N/A"
                product_url = "N/A"

                a_tags = await card.query_selector_all("a[href]")
                for a in a_tags:
                    maybe_title = await a.get_attribute("title")
                    maybe_href = await a.get_attribute("href")
                    if maybe_title:
                        title = maybe_title
                    if maybe_href:
                        product_url = "https://www.flipkart.com" + maybe_href if not maybe_href.startswith("http") else maybe_href
                    if title != "N/A" and product_url != "N/A":
                        break

                img_tag = await card.query_selector("img")
                image_link = await img_tag.get_attribute("src") if img_tag else "N/A"

                all_divs = await card.query_selector_all("div")
                price = "N/A"
                discount = "N/A"

                for div in all_divs:
                    try:
                        text = await div.inner_text()
                        if price == "N/A" and "₹" in text:
                            match = re.search(r"₹[\d,]+", text)
                            if match:
                                price = match.group(0)
                        if discount == "N/A" and "%" in text:
                            match = re.search(r"(\d+)%", text)
                            if match:
                                full = match.group(1)
                                discount = full[-2:] if len(full) >= 2 else full
                    except:
                        continue

                description = title  # Fallback
                rating = "3"
                detail_page = None
                try:
                    detail_page = await context.new_page()
                    await detail_page.goto(product_url, timeout=20000)

                    # ⛏️ Extract full title from span with class VU-ZEz
                    try:
                        await detail_page.wait_for_selector("span.LMizgS", timeout=3000)
                        full_title_element = await detail_page.query_selector("span.LMizgS")
                        if full_title_element:
                            title = await full_title_element.inner_text()
                    except:
                        print(f"Could not extract full title from product page!!!")

                    # 📝 Extract description
                    try:
                        await detail_page.wait_for_selector("div.tUTk_J", timeout=3000)
                        desc_element = await detail_page.query_selector("div.tUTk_J")
                        if desc_element:
                            description = await desc_element.inner_text()
                            description = re.sub(r"^Description\s*\n*", "", description).strip()
                    except:
                        print(f"Using title as description for {title}")

                    # ⭐ Extract rating XQDdHH
                    try:
                        rating_element = await detail_page.query_selector("div[class^='MKiFS6']")
                        if rating_element:
                            rating = await rating_element.inner_text()
                    except:
                        print(f"No rating found for {title}!!")

                except Exception as e:
                    print(f"❗ Error in fetching details for {title}: {e}")
                finally:
                    if detail_page:
                        await detail_page.close()

                print(f"✔ {title} | {price} | ⬇{discount}% | ⭐ {rating} | 📝 Description handled")
                print("")

                all_items.append({
                    "title": title,
                    "price": price,
                    "discount": discount,
                    "product_url": product_url,
                    "image_link": image_link,
                    "description": description,
                    "rating": rating,
                    "source": "flipkart",
                    "category": category_name
                })

                count += 1

            except Exception as e:
                print(f"⚠️ Error processing product: {e}")
                continue

        await browser.close()

        filename = os.path.join(os.path.dirname(__file__), "new_products.json")
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(all_items, f, indent=4, ensure_ascii=False)

        print(f"\n✅ Saved {len(all_items)} items to {filename}")
        return all_items


LAST_QUERY_FILE = os.path.join(os.path.dirname(__file__), "last_query.json")
SCRAPED_FILE = os.path.join(os.path.dirname(__file__), "new_products.json")


@app.get("/api/search", response_model=List[NewProduct])
async def get_search_products(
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

        json_file_path = os.path.join(os.path.dirname(__file__), "database" ,parent_folder, f"{matched_category}.json")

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
                    last_query = ""
                    if os.path.exists(LAST_QUERY_FILE):
                        async with aiofiles.open(LAST_QUERY_FILE, "r", encoding="utf-8") as f:
                            try:
                                content = await f.read()
                                last_query = json.loads(content).get("query", "").strip().lower()
                            except:
                                pass

                    # 🧠 Only scrape if query is different
                    if query != last_query or not os.path.exists(SCRAPED_FILE):
                        print(f"📡 Scraping because query is new: '{query}'")
                        await scrape_flipkart_query(
                            query=query,
                            category_name=category_key,
                            selector_type=category_details["selector_type"],
                            selector_value=category_details["selector_value"],
                            max_items=15
                        )
                        # Save last query
                        async with aiofiles.open(LAST_QUERY_FILE, "w", encoding="utf-8") as f:
                            await f.write(json.dumps({"query": query}))

                    else:
                        print(f"✅ Using cached data for query: '{query}'")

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


from typing import List
from datetime import datetime
from fastapi import FastAPI
from pydantic import BaseModel
import json
import os
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient

# 🧠 Adjustable weights
ALPHA = 0.7 # for time spent 
BETA = 0.5  # for click_count
GAMMA = 0.3  # for scroll depth

EMBEDDING_SIZE = 384
COLLECTION_NAME = "Smartcart_products"
USER_EMBEDDING_FILE = "user_embedding.json"
USER_INTEREST_FILE = "user_interest.json"
LOG_FILE = "user_behavior_log.json"
PAST_EMBEDDING_FILE = "past_user_embedding.json"

model = SentenceTransformer("all-MiniLM-L6-v2")
qdrant = QdrantClient(host="localhost", port=6333)

class UserBehavior(BaseModel):
    query: str
    timeSpent: int  # in seconds
    scrollDepth: int  # percentage
    clickCount: int


# generating the embedding of the "query" provided.
def get_query_embedding(query: str) -> List[float]:
    return model.encode(query).tolist()


def compute_weight(time_spent: int, click_count: int, scroll_depth: int) -> float:
    raw_weight = ALPHA * time_spent + BETA * click_count + GAMMA * scroll_depth
    sig = 1 / (1 + np.exp(-raw_weight))  # sigmoid normalization
    updated_weight = max(1.0, 1 + sig - 0.5)       # boosting: baseline = 1.0, max ≈ 1.5
    return updated_weight


def get_past_embedding() -> List[float]:
    if os.path.exists(PAST_EMBEDDING_FILE):
        with open(PAST_EMBEDDING_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return [0.0] * EMBEDDING_SIZE


def save_past_embedding(embedding: List[float]):
    with open(PAST_EMBEDDING_FILE, "w", encoding="utf-8") as f:
        json.dump(embedding, f)


def search_similar_items(vector: List[float], top_k: int = 30):
    search_result = qdrant.search(
        collection_name=COLLECTION_NAME,
        query_vector=vector,
        limit=top_k,
        with_payload=True
    )
    return [hit.payload for hit in search_result]


@app.post("/api/track_user_behavior")
async def track_user_behavior(data: UserBehavior):
    # 1. Save user behavior
    log_entry = {
        "query": data.query,
        "timeSpent": data.timeSpent,
        "scrollDepth": data.scrollDepth,
        "clickCount": data.clickCount,
        "timestamp": datetime.now().isoformat()
    }

    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r", encoding="utf-8") as f:
            try:
                log_data = json.load(f)
            except json.JSONDecodeError:
                log_data = []
    else:
        log_data = []

    log_data.append(log_entry)
    with open(LOG_FILE, "w", encoding="utf-8") as f:
        json.dump(log_data, f, indent=2)

    # 2. Embedding for current query
    query_embedding = get_query_embedding(data.query)
    weight = compute_weight(data.timeSpent, data.clickCount, data.scrollDepth)

    # 3. Weighted session embedding
    current_session_embedding = (np.array(query_embedding) * weight).tolist()

    # 4. Get past embedding
    past_embedding = get_past_embedding()
    overall_embedding = (np.array(past_embedding) + np.array(current_session_embedding)).tolist()

    # 5. Save new overall embedding
    save_past_embedding(overall_embedding)

    # 6. Search Qdrant for top recommendations
    recommendations = search_similar_items(overall_embedding)

    # 7. Save to user_interest.json
    with open(USER_INTEREST_FILE, "w", encoding="utf-8") as f:
        json.dump(recommendations, f, indent=2,ensure_ascii=False)

    return {
        "status": "success",
        "message": "User behavior logged, embedding updated, and recommendations saved.",
        "recommendations_count": len(recommendations)
    }







# # Save path
# LOG_FILE = "user_behavior_log.json"

# @app.post("/api/track_user_behavior")
# async def track_user_behavior(data: UserBehavior):
#     # Prepare the entry
#     log_entry = {
#         "query": data.query,
#         "timeSpent": data.timeSpent,
#         "scrollDepth": data.scrollDepth,
#         "clickCount": data.clickCount,
#         "timestamp": datetime.now().isoformat()
#     }

#     # Load existing data
#     if os.path.exists(LOG_FILE):
#         with open(LOG_FILE, "r", encoding="utf-8") as f:
#             try:
#                 log_data = json.load(f)
#             except json.JSONDecodeError:
#                 log_data = []
#     else:
#         log_data = []

#     # Append new entry
#     log_data.append(log_entry)

#     # Save back to JSON
#     with open(LOG_FILE, "w", encoding="utf-8") as f:
#         json.dump(log_data, f, indent=2)

#     return {"status": "success", "message": "User behavior tracked."}


