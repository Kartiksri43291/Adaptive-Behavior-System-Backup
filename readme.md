# Adaptive AI Commerce Behaviourial System

> An AI-powered product discovery engine that evolves with every interaction — combining semantic embeddings, behavioral signal intelligence, adaptive preference memory, and temporal decay to surface products that genuinely match who you are right now.

<br/>

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)
![Qdrant](https://img.shields.io/badge/Qdrant-DC244C?style=for-the-badge&logo=qdrant&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-2EAD33?style=for-the-badge&logo=playwright&logoColor=white)
![Sentence Transformers](https://img.shields.io/badge/Sentence--Transformers-FFB000?style=for-the-badge&logo=huggingface&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini_2.5_Flash-4285F4?style=for-the-badge&logo=google&logoColor=white)
![JSON](https://img.shields.io/badge/JSON_Storage-000000?style=for-the-badge&logo=json&logoColor=white)

<br/>

---

## What Makes This Different

Most recommendation systems treat every search equally. This system does not.

It tracks **how long** you look, **what you click**, and **how deep you scroll** — then weights each signal differently based on what actually signals genuine intent. A 3-second scroll means nothing. 148 seconds and 6 clicks on wireless earbuds means the system should remember that — and adapt.

Behavioral memory is preserved across sessions and decays exponentially over time, mimicking how human interest naturally evolves. Old preferences fade. New interactions take over. Recommendations stay current without manual resets.

---

## System Architecture

```
User Search Query
       │
       ▼
┌─────────────────────────────┐
│   Behavioral Tracking Layer  │
│  Time Spent · Clicks · Scroll│
└────────────┬────────────────┘
             │
             ▼
┌─────────────────────────────┐
│  Query Embedding Generation  │
│   (Sentence Transformers)    │
│     all-MiniLM-L6-v2         │
└────────────┬────────────────┘
             │
             ▼
┌─────────────────────────────┐
│  Adaptive Preference Memory  │
│  Weighted Accumulation       │
│  + Normalized Signal Blend   │
└────────────┬────────────────┘
             │
             ▼
┌─────────────────────────────┐
│   Temporal Memory Decay      │
│   Exponential decay across   │
│   session gaps (day-level)   │
└────────────┬────────────────┘
             │
             ▼
┌─────────────────────────────┐
│   Qdrant Vector Retrieval    │
│   Cosine Similarity Search   │
└────────────┬────────────────┘
             │
             ▼
  Personalized Products Surfaced
```

---

## Core Intelligence Modules

### 1 · Behavioral Signal Engine

The system captures three interaction signals and treats them with independent normalized weights — not a flat formula.

| Signal | Weight | Why |
|---|---|---|
| Time Spent | `0.55` (normalized, 300s cap) | Sustained attention is the most honest intent signal |
| Click Count | `0.35` (normalized, 10-click cap) | Direct interaction — high intentionality |
| Scroll Depth | `0.10` (dampened, capped) | Noisy signal — suppressed to reduce false positives |

**Weak interaction suppression** ensures brief, passive sessions don't pollute the preference profile:

```python
# Interactions below engagement threshold are suppressed
if time_norm < 0.03 and click_count == 0:
    engagement_score *= 0.15      # near-zero contribution

elif time_norm < 0.07 and click_count <= 1:
    engagement_score *= 0.40      # partial contribution

# High-click intentionality boost
if click_count >= 3 and time_norm > 0.1:
    engagement_score = min(engagement_score * 1.15, 1.0)
```

The output is a clean `[0, 1]` engagement weight — no sigmoid distortion, no raw-scale dominance from unbounded time values.

---

### 2 · Adaptive Preference Memory

User preference is stored as a continuously evolving embedding vector. Each session blends the new query embedding into historical preference using weighted accumulation.

```python
# alpha = how much the current session contributes

updated = past_direction + alpha * query_direction
```

Key design decisions:
- Past and query embeddings are **direction-normalized before blending** — preventing magnitude distortion from accumulated decay
- The saved embedding retains magnitude (not unit-normalized) so temporal decay has a real value to shrink
- Strong sessions shift preferences more. Weak sessions barely move them.

---

### 3 · Temporal Memory Decay

Interest evolves. The system mimics this using exponential decay applied to the past embedding at session boundaries.

```
decay_factor = max(0.05, e^(−λ × Δdays))
```

- Decay triggers **only when a new calendar day begins**
- A minimum floor of `0.05` preserves memory essence — preferences never fully erase
- After decay, `user_interest.json` is immediately regenerated using the decayed embedding so recommendations reflect the updated memory state instantly

```
λ = 0.05  →  7-day gap retains ~70% of preference strength
λ = 0.10  →  7-day gap retains ~50% of preference strength
```

Tune `LAMBDA` in `config.py` based on your category interest cycle. Audio and accessories decay faster than laptops and phones.

---

### 4 · Semantic Retrieval via Qdrant

All products are embedded using `all-MiniLM-L6-v2` and stored as dense vectors in Qdrant.

At query time:
- The updated user preference embedding is used as the search vector
- Qdrant performs cosine similarity nearest-neighbor retrieval
- Top-N semantically similar products are returned

Because cosine similarity is magnitude-independent, decayed embeddings search correctly without requiring renormalization before querying.

---

### 5 · Intelligent Scraping Pipeline

A Playwright-based async scraping pipeline generates structured product databases from Flipkart.

**Two scraping modes:**

| Mode | Trigger | Source |
|---|---|---|
| Category-based | Generic query (`mobiles`, `laptops`) | Local prebuilt JSON database |
| Product-specific | Specific query (`Redmi Note 13 Pro`) | Live Flipkart scrape via Playwright |

**Extracted attributes per product:**

`title` · `price` · `discount` · `rating` · `description` · `image` · `product_url`

**Database structure:**
```
database/
├── evergreen_categories/
├── summer_categories/
├── winter_categories/
└── rainy_categories/
```

Each seasonal folder contains ~20–30 category JSON files, each with ~20 products.

---

### 6 · Seasonal + Personalized Recommendation Blending

The recommendation engine surfaces products that are both personally relevant and contextually timely by blending:

- **Personalized semantic similarity** — driven by the adaptive user embedding
- **Seasonal relevance** — from the appropriate seasonal product database

Recommendations adapt to both user behavior and real-world temporal context.

---

## Project Structure

```
backend/
├── database/                   # Prebuilt seasonal + evergreen product JSONs
├── domain/                     # Core domain models
├── services/                   # Recommendation, embedding, scraping services
├── storage/                    # JSON-based persistence layer
│   ├── user_behaviour_log.json     # Accumulated interaction history
│   ├── past_user_embedding.json    # Evolving user preference vector
│   ├── user_interest.json          # Latest AI-generated recommendations
│   └── session_meta.json           # Session date for decay logic
├── vector_db/                  # Qdrant setup and search logic
├── backend.py                  # FastAPI entry point
└── build_vector_db.py          # Product embedding + Qdrant ingestion
```

---

## Storage Layer

All user intelligence is stored locally in JSON during the current testing phase.

| File | Contents |
|---|---|
| `user_behaviour_log.json` | Accumulated query history with `timeSpent`, `clickCount`, `scrollDepth`, `timestamp` |
| `past_user_embedding.json` | Single evolving preference vector — updated each session |
| `session_meta.json` | Last session date used to trigger decay |
| `user_interest.json` | Latest personalized recommendations |
| `last_scraped_query.json` | Cache of previously scraped query data |

**Example log entry:**
```json
{
  "query": "wireless earbuds under 2000",
  "timeSpent": 148,
  "scrollDepth": 24,
  "clickCount": 6,
  "timestamp": "2026-05-04T20:14:31.482193"
}
```

---

## Recommendation Workflow

```
1. User searches a query
2. Query embedding generated             (Sentence Transformers)
3. Behavioral signals tracked            (time, clicks, scroll)
4. Engagement score computed             (normalized weighted formula)
5. User preference embedding updated     (weighted accumulation)
6. Session boundary check                (new day → decay applied)
7. Qdrant cosine similarity search       (with updated embedding)
8. Personalized products surfaced        (frontend)
```

---

## Frontend

Built with **React · TypeScript · Tailwind CSS**.

**Recommendation sections:**
- `Top AI Picks For You` — cosine similarity against current user embedding
- `You Might Like` — secondary personalized surface
- `Popular Products` — catalogue-level trending

**Active Signals Panel** — behavioral transparency layer showing real interaction data:

```
Query          →  "wireless earbuds under 2000"
Time Spent     →  148s
Click Activity →  6 interactions
Scroll Depth   →  24%
Timestamp      →  2026-05-04 · 20:14
```

---

## Demo

> Screenshots and demo recording will be added post-deployment.

<!-- Uncomment and replace paths when ready -->
<!--
### Search Results
![Search Results](./assets/search-results.png)

### Top AI Picks
![AI Picks](./assets/ai-picks.png)

### Active Signals Panel
![Active Signals](./assets/active-signals.png)
-->

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python · FastAPI · NumPy |
| Frontend | React · TypeScript · Tailwind CSS |
| AI / Embeddings | Sentence Transformers `all-MiniLM-L6-v2` |
| Vector Database | Qdrant |
| LLM | Gemini 2.5 Flash |
| Scraping | Playwright (async) |
| Storage | Local JSON (testing phase) |

---

## Engineering Highlights

- **Normalized behavioral weighting** — each signal scaled to `[0, 1]` independently before combination; eliminates raw-scale dominance
- **Weak interaction suppression** — passive sessions do not pollute preference memory
- **High-click intentionality boost** — deliberate engagement is explicitly rewarded
- **Adaptive weighted accumulation** — preference evolution is proportional to actual engagement strength
- **Exponential temporal decay** — memory fades naturally across session gaps with configurable `LAMBDA`
- **Magnitude-aware embedding blending** — direction-normalized blend prevents decay distortion in weighted arithmetic
- **Cosine-safe Qdrant retrieval** — magnitude-independent search works correctly with decayed vectors without renormalization
- **Dual scraping modes** — prebuilt catalogue for categories, live scrape for product-specific queries
- **Seasonal context integration** — recommendations are both personally relevant and contextually timely

---

## Configuration

Key constants in `config.py`:

```python
LAMBDA          = 0.05    # Decay rate — higher = faster forgetting
EMBEDDING_SIZE  = 384     # all-MiniLM-L6-v2 output dimension
```

**Tuning `LAMBDA` by category type:**

```
Fast-cycle  (audio, accessories, fashion)  →  0.07 – 0.10
Slow-cycle  (laptops, phones, appliances)  →  0.03 – 0.05
```

---

## Future Improvements

- [ ] Cloud deployment — backend + Qdrant
- [ ] Multi-user profile support
- [ ] Distributed vector retrieval
- [ ] Real-time streaming recommendation updates
- [ ] AI interpretation + explainability layer
- [ ] Hybrid ranking pipelines (semantic + collaborative)
- [ ] Session-level personalization analytics


*Built to demonstrate how semantic retrieval, behavioral learning, adaptive preference memory, and vector databases combine into a commerce intelligence system that genuinely evolves with user behavior over time.*
