# Decaying of memory based on session date

import json, math, os
import numpy as np
from datetime import datetime
from  config import (
    PAST_EMBEDDING_FILE,
    SESSION_META_FILE,
    LAMBDA,
    EMBEDDING_SIZE,
    USER_INTEREST_FILE
)
from services.recommendation_service import search_similar_items

def today_str():
    return datetime.now().date().isoformat()

def get_past_embedding():
    if os.path.exists(PAST_EMBEDDING_FILE):
        return json.load(open(PAST_EMBEDDING_FILE))
    return [0.0]*EMBEDDING_SIZE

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
    if(last_session_date is None):
        print("🟡 No session date found → initializing")
        update_session_date()
        return
    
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

