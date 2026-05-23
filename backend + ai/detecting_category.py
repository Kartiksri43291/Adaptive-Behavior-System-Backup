import re

CATEGORIES = [
    "mobiles", "laptops", "earbuds", "smartwatches", "jeans",
    "casual_shoes", "kitchen_appliances", "face_wash",
    "bedsheets", "headphones", "powerbanks"
]

def detect_query_category(user_query: str) -> str:
    user_query = user_query.lower()
    words = re.findall(r'\b\w+\b', user_query)  # split into words
    for word in words:
        for category in CATEGORIES:
            if word == category:
                return category
    return "unknown"

def get_query_category(user_query):
    query_words = user_query.lower().split()
    for category in CATEGORIES:
        if category in query_words:
            return category
    return None

# Example usage
user_query = "I want some headphones that cancel noise well, have good bass, and are wireless, but not too expensive—say under ₹3000."
query_category = get_query_category(user_query)
print("Detected Category:", query_category)
