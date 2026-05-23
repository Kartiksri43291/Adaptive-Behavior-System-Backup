# cd "backend + ai"
# Activate: .\backend_venv_latest\Scripts\Activate.ps1 (PowerShell)
# Run: uvicorn backend:app --host 127.0.0.1 --port 8000

# for deployment(ngrok tunnel)
# .\ngrok http 8000 


import sys, json, random, os
from fastapi import FastAPI, HTTPException,Query
from fastapi.middleware.cors import CORSMiddleware
from config import *
from typing import Optional, List
from services.search_service import search_products
from datetime import datetime
import numpy as np
from services.memory_service import initialize_session_if_needed
from services.recommendation_service import update_user_embedding
import asyncio

active_queries = {}

from models.schema import NewProduct, UserBehavior
from config import *
from domain.categories import dict1, dict2

from services.recommendation_service import (
    get_query_embedding, compute_weight,
    get_past_embedding, save_past_embedding, search_similar_items
)


if sys.platform.startswith("win"):
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())




app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)



# Load category embeddings

CATEGORY_EMBEDDINGS_PATH = os.path.join("domain","category_embeddings.json")

with open(CATEGORY_EMBEDDINGS_PATH,"r",encoding="utf-8") as f:
    CATEGORY_EMBEDDINGS = json.load(f)


# Cosine similarity

def cosine_similarity(vec1, vec2):
    vec1 = np.array(vec1)
    vec2 = np.array(vec2)

    return np.dot(vec1, vec2) / (
        np.linalg.norm(vec1)
        * np.linalg.norm(vec2)
    )


# Find category folder dynamically

def get_category_folder(category_name):
    for group_name, categories in dict1.items():
        if category_name in categories:
            return group_name
    return None



# Get top similar categories

def get_top_similar_categories(
    overall_embedding,
    top_k=5
):

    category_scores = []

    for category_name, category_data in CATEGORY_EMBEDDINGS.items():

        category_embedding = category_data["embedding"]

        similarity = cosine_similarity(
            overall_embedding,
            category_embedding
        )

        category_scores.append({
            "category": category_name,
            "score": float(similarity),
            "image_url": category_data["image_url"]
        })

    # Sort descending
    category_scores.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    # Save all similarity scores
    similarity_scores_path = os.path.join(
        "storage",
        "category_similarity_scores.json"
    )

    with open(
        similarity_scores_path,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            category_scores,
            f,
            indent=2,
            ensure_ascii=False
        )

    return category_scores[:top_k]


@app.get("/api/user-signals")
async def get_user_signals():

    try:

        if not os.path.exists(LOG_FILE):
            return {
                "signals":[]
            }

        with open(
            LOG_FILE,
            "r",
            encoding="utf-8"
        ) as f:

            try:
                logs=json.load(f)

            except json.JSONDecodeError:
                logs=[]

        formatted_logs=[]

        for item in logs:

            formatted_logs.append({

                "query":item.get("query",""),

                "time_spent":item.get("timeSpent",0),

                "click_count":item.get("clickCount",0),

                "scroll_depth":item.get("scrollDepth",0),

                "timestamp":item.get("timestamp","")

            })

        # latest first
        formatted_logs=formatted_logs[::-1]

        return {
            "signals":formatted_logs
        }

    except Exception as e:

        print("\nFailed to load user signals")
        print(str(e))

        raise HTTPException(
            status_code=500,
            detail="Failed to load user signals"
        )

# Endpoint For " Top Ai picks for you " section

@app.get("/api/ai-recommendations", response_model=List[NewProduct])
async def get_ai_recommendations():
    try:
        # Check if user_interest.json exists and is non-empty
        if os.path.exists(USER_INTEREST_FILE):
            initialize_session_if_needed()  # decay past embedding if needed based on session date
            with open(USER_INTEREST_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                if data:  
                    print("✅ Loaded user_interest.json")
                    return [NewProduct(**item) for item in data]
                else:
                    print("⚠️ User_interest.json is empty. New User logged in !!.Falling back to display.json")

        # Fallback to display.json
        with open(DISPLAY_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            print("🔄 Fallback: Loaded display.json")
            return [NewProduct(**item) for item in data]

    except Exception as e:
        print(f"❌ Error loading recommendations: {e}")
        raise HTTPException(status_code=500, detail=str(e))
    


# Endpoint For "Popular Products" section

# def load_products() -> List[NewProduct]:
#     try:
#         json_path = os.path.join(os.path.dirname(__file__), "storage" ,"popular_products.json")
#         print(f"📁 Loading products from: {json_path}")  # Debug path
#         with open(DISPLAY_FILE, "r", encoding="utf-8") as f:
#             data = json.load(f)
#         print(f"📦 Loaded {len(data)} items")
#         return [NewProduct(**item) for item in data]
#     except Exception as e:
#         print(f"❌ Failed loading products.json: {e}")
#         raise


# @app.get("/products", response_model=List[NewProduct])
# async def get_products():
#     try:
#         products = load_products()
#         random.shuffle(products)
#         return products
#     except Exception as e:
#         print(f"❌ Error in /products: {e}")  # Log full error to terminal
#         raise HTTPException(status_code=500, detail=str(e))


def load_products() -> List[NewProduct]:
    try:
        popular_products_path = os.path.join(os.path.dirname(__file__),
            "storage",
            "popular_products.json"
        )
        fallback_display_path = os.path.join(os.path.dirname(__file__),
            "storage",
            "display.json"
        )
        if os.path.exists(popular_products_path):
            json_path = popular_products_path
            print( f"📁 Loading popular_products.json")
        else:
            json_path = fallback_display_path
            print("📁 Using display.json fallback")

        with open(json_path,"r",encoding="utf-8") as f:
            data = json.load(f)

        return [
            NewProduct(**item)
            for item in data
        ]
    except Exception as e:
        print(f"❌ Failed loading products: {e}")
        raise


@app.get("/products",response_model=List[NewProduct])
async def get_products():
    try:
        products = load_products()
        random.shuffle(products)
        return products
    
    except Exception as e:
        print(f"❌ Error in /products: {e}")
        raise HTTPException(status_code=500,detail=str(e))



# Endpoint For " You might like " section

# def load_products_from_file(filename: str) -> List[dict]:
#     path = os.path.join(os.path.dirname(__file__), "database" ,filename)
#     with open(path, "r", encoding="utf-8") as f:
#         return json.load(f)


# def load_like_products() -> List[NewProduct]:
#     try:
#         summer_data = load_products_from_file("summer_category.json")
#         evergreen_data = load_products_from_file("evergreen_category.json")

#         summer_sample = random.sample(summer_data, min(30, len(summer_data)))
#         evergreen_sample = random.sample(evergreen_data, min(10, len(evergreen_data)))

#         combined = summer_sample + evergreen_sample
#         random.shuffle(combined)

#         return [NewProduct(**item) for item in combined]
#     except Exception as e:
#         print(f"❌ Error in load_like_products: {e}")
#         raise HTTPException(status_code=500, detail="Failed to load 'You Might Like' products")


# @app.get("/api/you-might-like", response_model=List[NewProduct])
# async def get_you_might_like():
#     return load_like_products()




#  Endpoint For " You might like " section

def get_current_season() -> str:
    month = datetime.now().month

    if month in [3, 4, 5, 6]:
        return "summer"
    elif month in [7, 8, 9]:
        return "rainy"
    else:  # 10, 11, 12, 1, 2
        return "winter"


SEASONAL_CATEGORY_MAP = {
    "summer": "summer_category.json",
    "winter": "winter_category.json",
    "rainy": "rainy_category.json"
}

def load_products_from_file(filename: str) -> List[dict]:
    path = os.path.join(os.path.dirname(__file__), "database", filename)
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def load_like_products() -> List[NewProduct]:
    try:
        current_season = get_current_season()
        seasonal_file = SEASONAL_CATEGORY_MAP[current_season]

        seasonal_data = load_products_from_file(seasonal_file)
        evergreen_data = load_products_from_file("evergreen_category.json")

        # You can tune this ratio later if needed
        seasonal_sample = random.sample(seasonal_data, min(30, len(seasonal_data)))
        evergreen_sample = random.sample(evergreen_data, min(10, len(evergreen_data)))

        combined = seasonal_sample + evergreen_sample
        random.shuffle(combined)

        return [NewProduct(**item) for item in combined]

    except Exception as e:
        print(f"❌ Error in load_like_products: {e}")
        raise HTTPException(
            status_code=500,
            detail="Failed to load 'You Might Like' products"
        )

@app.get("/api/you-might-like", response_model=List[NewProduct])
async def get_you_might_like():
    return load_like_products()



# Endpoint for searching

# @app.get("/api/search", response_model=List[NewProduct])
# async def search_api(
#     query: str = Query(..., min_length=1),
#     offset: int = Query(0, ge=0),
#     limit: int = Query(12, ge=1)
# ):
#     results = await search_products(query, offset, limit)

#     if not results:
#         raise HTTPException(status_code=404, detail="No results found")

#     return results


@app.get("/api/search", response_model=List[NewProduct])
async def search_api(
    query: str = Query(..., min_length=1),
    offset: int = Query(0, ge=0),
    limit: int = Query(12, ge=1)
):
    # 🔥 Normalize query (important)
    query_key = query.strip().lower()

    # 🔁 If same query already running → reuse
    if query_key in active_queries:
        print(f"⚡ Reusing ongoing task for query: {query_key}")
        results = await active_queries[query_key]

    else:
        print(f"🚀 Starting new scraping for query: {query_key}")

        loop = asyncio.get_event_loop()
        task = loop.create_task(search_products(query, offset, limit))
        active_queries[query_key] = task

        try:
            results = await task
        finally:
            # Clean up safely
            active_queries.pop(query_key, None)

    # 🔥 Original logic preserved
    if not results:
        raise HTTPException(status_code=404, detail="No results found")

    return results


# Endpoint for tracking the user behaviour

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
    past_embedding = get_past_embedding()
    weight = compute_weight(data.timeSpent, data.clickCount, data.scrollDepth)

    overall_embedding = update_user_embedding(query_embedding,past_embedding,weight)

    # 5. Save new overall embedding
    save_past_embedding(overall_embedding)

    try:
        popular_products = []
        # 1. Top 5 embedding-similar categories
        top_category_objects = get_top_similar_categories(overall_embedding,
            top_k=5
        )

        top_categories = [
            item["category"]
            for item in top_category_objects
        ]
        # 2. Current season categories

        current_season = get_current_season()
        seasonal_key = f"{current_season}_categories"
        seasonal_categories = dict1.get(
            seasonal_key,
            []
        )
        # Random 5 seasonal categories
        seasonal_categories = random.sample(
            seasonal_categories,
            min(5, len(seasonal_categories))
        )
        # 3. Combine categories

        final_categories = (
            top_categories +
            seasonal_categories
        )
        # Remove duplicates
        final_categories = list(
            dict.fromkeys(final_categories)
        )

        print("\nPopular Product Categories:")
        print(final_categories)

        for category_name in final_categories:
            folder_name = get_category_folder(category_name)
            if not folder_name:
                continue
            category_path = os.path.join(
                "database",
                folder_name,
                f"{category_name}.json"
            )
            if not os.path.exists(category_path):
                continue
            category_products = []
            with open(category_path,"r",encoding="utf-8") as f:
                category_products = json.load(f)

            # Take first 2 products
            popular_products.extend(
                category_products[:2]
            )


        popular_products_path = os.path.join("storage","popular_products.json")

        with open(popular_products_path,"w",encoding="utf-8") as f:
            json.dump(
                popular_products,
                f,
                indent=2,
                ensure_ascii=False
            )

        print(f"\nPopular products updated: {len(popular_products)} items")

    except Exception as e:
        print("\nPopular products generation failed")
        print(str(e))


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
