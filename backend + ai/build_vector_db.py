import os
import json
from tqdm import tqdm
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from qdrant_client.http.models import VectorParams, Distance, PointStruct

model = SentenceTransformer("all-MiniLM-L6-v2")
qdrant = QdrantClient(host="localhost", port=6333)

collection_name = "Smartcart_products"

if not qdrant.collection_exists(collection_name):
    qdrant.create_collection(
        collection_name=collection_name,
        vectors_config=VectorParams(size=384, distance=Distance.COSINE)
    )
else:
    print(f"Collection '{collection_name}' already exists — skipping creation.")


point_id_counter = 0

def generate_points_from_file(filepath):
    global point_id_counter
    with open(filepath, 'r', encoding='utf-8') as f:
        products = json.load(f)

    points = []
    for product in products:
        text = f"{product['title']} {product['description']}"
        embedding = model.encode(text).tolist()
        points.append(PointStruct(
            id=point_id_counter,        
            vector=embedding,
            payload=product
        ))
        point_id_counter += 1
    return points

BASE_DIR = os.path.dirname(os.path.abspath(__file__),"database")

all_points = []
for parent in ["evergreen_categories", "summer_categories","rainy_categories","winter_categories"]:
    category_path = os.path.join(BASE_DIR, parent)
    if not os.path.isdir(category_path):
        print(f"⚠️ Directory not found: {category_path}")
        continue

    for file in os.listdir(category_path):
        if file.endswith(".json"):
            filepath = os.path.join(category_path, file)
            print(f"Processing: {filepath}")
            points = generate_points_from_file(filepath)
            all_points.extend(points)

print(f"\n✅ Uploading {len(all_points)} product vectors to Qdrant...")
qdrant.upsert(collection_name=collection_name, points=all_points)

print("🎉 Done! Qdrant vector database populated with all product embeddings.")


  