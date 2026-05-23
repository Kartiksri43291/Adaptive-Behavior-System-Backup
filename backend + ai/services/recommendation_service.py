# Recommendation service for fetching similar items based on user behavior

import math
import os,json,numpy as np
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from config import *

model=SentenceTransformer("all-MiniLM-L6-v2")

qdrant=QdrantClient(host=QDRANT_HOST,port=QDRANT_PORT)

def get_query_embedding(query):
    return model.encode(query).tolist()


def compute_weight(time_spent, click_count, scroll_depth):

    time_norm = 1 - math.exp(-time_spent / 120.0)
    click_norm = 1 - math.exp(-click_count / 5.0)
    scroll_norm = 1 - math.exp(-scroll_depth / 200.0)

    engagement_score = (
        0.45 * time_norm +
        0.45 * click_norm +
        0.10 * scroll_norm
    )

    if time_spent < 10 and click_count == 0:
        engagement_score *= 0.15

    elif time_spent < 20 and click_count <= 1:
        engagement_score *= 0.4

    return float(min(engagement_score, 1.0))


# def compute_weight(time_spent, click_count, scroll_depth):
    
#     # 1. Normalize each signal independently before weighting
#     #    so they operate on comparable scales
    
#     # Time: cap at 300s (5 min), anything beyond is likely idle
#     time_norm = min(time_spent / 180.0, 1.0)
    
#     # Clicks: cap at 10, diminishing returns beyond that
#     click_norm = min(click_count / 10.0, 1.0)
    
#     # Scroll: your instinct was right — cap and reduce weight
#     scroll_norm = min(scroll_depth / 100.0, 1.0) * 0.5  # dampen scroll contribution
    
#     # 2. Weighted combination on normalized [0,1] signals
#     #    Time still leads, but clicks are now meaningful relative to it
#     engagement_score = (
#         0.55 * time_norm +
#         0.35 * click_norm +
#         0.10 * scroll_norm
#     )
#     # engagement_score is now in [0, 1]
    
#     # 3. Suppression on normalized signals — no more arbitrary second thresholds
#     if time_norm < 0.03 and click_count == 0:      # < ~9s, no clicks
#         engagement_score *= 0.15
#     elif time_norm < 0.07 and click_count <= 1:    # < ~21s, at most 1 click
#         engagement_score *= 0.4
    
#     # 4. Boost for high click intentionality
#     #    If user clicked a lot relative to time, trust it more
#     if click_count >= 3 and time_norm > 0.1:
#         engagement_score = min(engagement_score * 1.15, 1.0)
    
#     return float(engagement_score)
#     # Returns cleanly in [0, 1] — no sigmoid needed
#     # because inputs are already normalized


def get_past_embedding():
    if os.path.exists(PAST_EMBEDDING_FILE):
        with open(PAST_EMBEDDING_FILE,"r",encoding="utf-8") as f:
            return json.load(f)

    return [0.0]*EMBEDDING_SIZE

# Saving embedding

def save_past_embedding(embedding):
    with open(PAST_EMBEDDING_FILE,"w",encoding="utf-8") as f:
        json.dump(embedding,f)


def update_user_embedding(query_embedding, past_embedding, weight):
    query_embedding = np.array(query_embedding, dtype=np.float32)
    past_embedding  = np.array(past_embedding,  dtype=np.float32)
    
    updated = past_embedding + weight * query_embedding
    
    return updated.tolist()

# Qdrant Searching

def search_similar_items(embedding):
    results=qdrant.search(
        collection_name=COLLECTION_NAME,
        query_vector=embedding,
        limit=30,
        with_payload=True
    )
    return [
        hit.payload
        for hit in results
    ]




# # Recommendation service for fetching similar items based on user behavior

# import os, json, numpy as np
# from sentence_transformers import SentenceTransformer
# from qdrant_client import QdrantClient
# from datetime import datetime
# from config import *
# from models.schema import UserBehavior

# model = SentenceTransformer("all-MiniLM-L6-v2")
# qdrant = QdrantClient(host=QDRANT_HOST, port=QDRANT_PORT)

# def get_query_embedding(query):
#     return model.encode(query).tolist()

# def compute_weight(t, c, s):
#     raw = ALPHA*t + BETA*c + GAMMA*s
#     sig = 1/(1+np.exp(-raw))
#     return sig - 0.5

# def get_past_embedding():
#     if os.path.exists(PAST_EMBEDDING_FILE):
#         return json.load(open(PAST_EMBEDDING_FILE))
#     return [0.0]*EMBEDDING_SIZE

# def save_past_embedding(v):
#     json.dump(v, open(PAST_EMBEDDING_FILE,"w"))

# def search_similar_items(v):
#     res = qdrant.search(
#         collection_name=COLLECTION_NAME,
#         query_vector=v,
#         limit=30,
#         with_payload=True
#     )
#     return [hit.payload for hit in res]
