# from langchain.prompts import PromptTemplate
# from langchain.chains import LLMChain
# from langchain_ollama import OllamaLLM
# from duckduckgo_search import DDGS

# # Initialize Ollama LLM
# llm = OllamaLLM(model="llama3.2:1b")

# # Prompt template with input variable
# prompt_template = """
# You are an AI assistant that converts informal user product search queries
# into refined, concise, and optimized web search queries for finding products online.
# Please convert the following informal query into a refined, concise, and optimized web search query:
# Also add more feature keywords to the query to make it more specific and relevant to the user's needs but the refined query should in one line.

# Now Take the query provided by the user and refine the query  to get the best search results .
# Only provide the refined query in the response.
# User: "{user_query}"
# Search Query:
# """

# prompt = PromptTemplate(input_variables=["user_query"], template=prompt_template)

# # Create LLMChain connecting prompt and LLM
# chain = LLMChain(llm=llm, prompt=prompt)

# def get_refined_query(user_query: str) -> str:
#     # Use the old .run() method (compatible with your version)
#     return chain.run(user_query).strip()

# def search_duckduckgo(query: str, max_results: int = 5):
#     results = []
#     with DDGS() as ddgs:
#         for r in ddgs.text(query, region='in-en', safesearch='moderate', max_results=max_results):
#             results.append({
#                 "title": r.get("title"),
#                 "href": r.get("href"),
#                 "body": r.get("body")
#             })
#     return results

# if __name__ == "__main__":
#     test_query = "I want some headphones that cancel noise well, have good bass, and are wireless, but not too expensive—say under ₹3000."
#     refined_query = get_refined_query(test_query)
#     print("Refined Query:", refined_query)
#     search_results = search_duckduckgo(refined_query)

#     for i, result in enumerate(search_results, 1):
#         print(f"\nResult {i}:")
#         print("Title :", result["title"])
#         print("Link  :", result["href"])
#         print("Snippet:", result["body"])




# # 🔁 Test it with a refined query
# if __name__ == "__main__":
#     refined_query = "best wireless headphones under ₹3000 with noise cancellation and deep bass"
#     search_results = search_duckduckgo(refined_query)

#     for i, result in enumerate(search_results, 1):
#         print(f"\nResult {i}:")
#         print("Title :", result["title"])
#         print("Link  :", result["href"])
#         print("Snippet:", result["body"])

# Examples:
# User: "I want a phone with best camera under 30000"
# Search Query: "best smartphones under ₹30000 with top camera quality"

# User: "Give me gaming laptops for under 50k that can run games like Valorant smoothly"
# Search Query: "best gaming laptops under ₹50000 for Valorant with SSD and 120Hz screen"



from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain_ollama import OllamaLLM
from duckduckgo_search import DDGS

# Initialize Ollama LLM
llm = OllamaLLM(model="llama3.2:1b")


prompt_template = """
You are a helpful AI assistant.

Your task: Convert the user's informal product search query into a refined, concise, and optimized web search query.

**Important:**

- Output ONLY the refined query.
- Output EXACTLY one line.
- DO NOT add any explanations, comments, or extra text.
- DO NOT add quotation marks or punctuation unless part of the search query.
- Your output must be the final search query ONLY.

User's informal query:
"{user_query}"

Refined Query:
"""


prompt = PromptTemplate(input_variables=["user_query"], template=prompt_template)

chain = LLMChain(llm=llm, prompt=prompt)


def clean_query(query: str) -> str:
    # Remove wrapping quotes if present
    if query.startswith('"') and query.endswith('"'):
        query = query[1:-1]
    # Optional: Replace ₹ with INR (DuckDuckGo might not handle ₹ well)
    query = query.replace('₹', 'INR')
    # Remove or encode other problematic chars if needed here
    return query.strip()


def get_refined_query(user_query: str) -> str:
    raw_output = chain.run(user_query)
    refined_query = clean_query(raw_output)
    return refined_query

def search_duckduckgo(query: str, max_results: int = 5):
    results = []
    with DDGS() as ddgs:
        for r in ddgs.text(query, region='in-en', safesearch='moderate', max_results=max_results):
            results.append({
                "title": r.get("title"),
                "href": r.get("href"),
                "body": r.get("body")
            })
    return results

if __name__ == "__main__":
    test_query = "I want some headphones that cancel noise well, have good bass, and are wireless, but not too expensive—say under ₹3000."
    refined_query = get_refined_query(test_query)
    print("Refined Query:", refined_query)
    search_results = search_duckduckgo(refined_query)

    for i, result in enumerate(search_results, 1):
        print(f"\nResult {i}:")
        print("Title :", result["title"])
        print("Link  :", result["href"])
        print("Snippet:", result["body"])



# prompt_template = """
# You are an AI assistant that converts informal user product search queries
# into refined, concise, and optimized web search queries for finding products online.
# Please convert the following informal query into a refined, concise, and optimized web search query:
# Also add more feature keywords to the query to make it more specific and relevant to the user's needs but the refined query should in one line.

# Now Take the query provided by the user and refine the query  to get the best search results .
# Only provide the refined query in the response.
# User: "{user_query}"
# Search Query:
# """




from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
import json
from langchain_ollama import OllamaLLM
from duckduckgo_search import DDGS
import json

# Initialize Ollama LLM
llm = OllamaLLM(model="llama3.2:1b")

prompt_template = """
You are a highly intelligent AI assistant that specializes in enhancing user search queries for product discovery.

Your goal is to:
- Convert the user's informal query into a refined, optimized web search query.
- Understand the true intent behind the user's words.
- Add relevant and useful search keywords that improve results, such as:
  - Best-rated
  - Top-reviewed
  - Budget-specific phrases (e.g., "under 3000 INR")
  - Feature-specific terms (e.g., "wireless", "noise cancelling", "Bluetooth")
  - Year or version hints (e.g., "2024", "latest model")
- Do **not** simply rewrite — enrich the query to give the best web search results.
- Avoid unnecessary brand names unless implied.

**Instructions:**
- Output ONLY the refined query.
- Output EXACTLY one line.
- DO NOT include any explanation or comment.
- DO NOT use quotation marks unless required inside the query.

User's informal query:
"{user_query}"

Refined Query:
"""



prompt = PromptTemplate(input_variables=["user_query"], template=prompt_template)
chain = LLMChain(llm=llm, prompt=prompt)

def clean_query(query: str) -> str:
    # Remove wrapping quotes if present
    if query.startswith('"') and query.endswith('"'):
        query = query[1:-1]
    query = query.replace('₹', 'INR')
    return query.strip()

def get_refined_query(user_query: str) -> str:
    raw_output = chain.run(user_query)
    refined_query = clean_query(raw_output)
    return refined_query



CATEGORIES = [
    "headphones","mobiles", "laptops", "earbuds", "smartwatches", "jeans", "casual_shoes",
    "kitchen_appliances", "face_wash", "bedsheets", "powerbanks", "Chargers & Cables"
]

# category_prompt_template = f"""
# You are an intelligent AI assistant that classifies user queries into specific categories provided.
# Only choose one category which is highly simillar with the context of query.

# Available categories:
# {', '.join(CATEGORIES)}

# Instructions:
# - Choose the **most relevant category** that best fits the user's query.
# - Output ONLY one category from the list above.
# - DO NOT explain or add any extra text.
# - DO NOT return anything outside the category list.

# User's product query:
# {{user_query}}

# Category:
# """

category_prompt_template = f"""
You are a highly intelligent AI trained to classify user queries into **product categories**.

Here is the list of valid product categories:
{', '.join(CATEGORIES)}

Instructions:
- Read the user's **entire query carefully**.
- Thens searches the individual category list whether its a match or not.If there is suppose mobile in it but the category list contain the "mobiles" then it is it match , that is the category you have to choose.
- Choose ONLY the **most appropriate single category** from the list.
- DO NOT explain your reasoning.
- Return ONLY one word from the category list — no punctuation, no explanation, no quotes.

User query:
{{user_query}}

Category:
"""


category_prompt = PromptTemplate(input_variables=["user_query"], template=category_prompt_template)
category_chain = LLMChain(llm=llm, prompt=category_prompt)

def detect_category(user_query: str) -> str:
    category_raw = category_chain.run(user_query)
    return category_raw.strip().strip('"').strip("'")


def search_duckduckgo(query: str, max_results: int = 10):
    results = []
    with DDGS() as ddgs:
        for r in ddgs.text(query, region='in-en', safesearch='moderate', max_results=max_results):
            results.append({
                "title": r.get("title"),
                "href": r.get("href"),
                "body": r.get("body")
            })
    return results

# --- New: Prompt and chain to extract product names from snippets ---

# product_name_prompt_template = """
# You are an AI assistant specialized in extracting product names.

# Given the following snippets from web search results related to products, extract ONLY the product names separated by commas.

# Snippets:
# {snippets}

# Product names (comma-separated):
# """

product_name_prompt_template = """
You are an AI assistant that extracts only product names from web snippets.

Instructions:
- Return ONLY the product names.
- The product names should be COMMA-SEPARATED.
- DO NOT return any explanation, introduction, or closing statement.
- DO NOT include descriptions, specifications, or brand slogans.
- DO NOT use line breaks, bullets, or extra formatting.
- Your response must be a single line containing ONLY product names.

Snippets:
{snippets}

Product names:
"""


product_name_prompt = PromptTemplate(
    input_variables=["snippets"], 
    template=product_name_prompt_template
)

product_name_chain = LLMChain(llm=llm, prompt=product_name_prompt)

def extract_product_names_from_snippets(snippets_list):
    combined_snippets = "\n".join(snippets_list)
    product_names = product_name_chain.run(combined_snippets)
    # Clean up output by stripping whitespace and ensuring no quotes
    return product_names.strip().strip('"').strip("'")

# --- Main execution ---

if __name__ == "__main__":
    user_query = "I want some headphones that cancel noise well, have good bass, and are wireless, but not too expensive—say under ₹3000."

    # Step 1: Refine the user query
    refined_query = get_refined_query(user_query)
    print("Refined Query:", refined_query)

    # Step 2: Detect category from original user query
    query_category = detect_category(user_query)
    print("Detected Category:", query_category)

    # Step 3: Perform search with refined query
    search_results = search_duckduckgo(refined_query)
    snippets = [result["body"] for result in search_results if result.get("body")]

    # Step 4: Extract product names from search result snippets
    product_names_raw = extract_product_names_from_snippets(snippets)
    product_names_list = [name.strip() for name in product_names_raw.replace("\n", ",").split(",") if name.strip()]

    print("\nExtracted Product Names:")
    print(product_names_list)

    # Step 5: Save to product.json
    with open("product.json", "w", encoding="utf-8") as f:
        json.dump({
            "product_names": product_names_list,
            "refined_query": refined_query,
            "query_category": query_category
        }, f, ensure_ascii=False, indent=4)


# ... [rest of your code above remains unchanged]

# if __name__ == "__main__":
#     test_query = "I want some headphones that cancel noise well, have good bass, and are wireless, but not too expensive—say under ₹3000."
    
#     # Step 1: Get refined query
#     refined_query = get_refined_query(test_query)
#     print("Refined Query:", refined_query)
    
#     # Step 2: Search DuckDuckGo with refined query
#     search_results = search_duckduckgo(refined_query)
    
#     # Step 3: Extract snippets from results
#     snippets = [result["body"] for result in search_results if result.get("body")]
    
#     # Step 4: Use LLM to extract product names from snippets
#     product_names_raw = extract_product_names_from_snippets(snippets)

#     # Step 5: Clean and split the names into a list
#     # Normalize the output: replace \n with commas, then split
#     normalized_output = product_names_raw.replace("\n", ",")
#     product_names_list = [name.strip() for name in normalized_output.split(",") if name.strip()]

#     print("\nExtracted Product Names:")
#     print(product_names_list)

#     # Step 6: Save product names to product.json as a proper list
#     with open("product.json", "w", encoding="utf-8") as f:
#         json.dump({"product_names": product_names_list}, f, ensure_ascii=False, indent=4)




# from langchain.prompts import PromptTemplate
# from langchain.chains import LLMChain
# from langchain_ollama import OllamaLLM
# from duckduckgo_search import DDGS
# import json

# # Initialize Ollama LLM
# llm = OllamaLLM(model="llama3.2:1b")

# # Prompt for refining user query
# refine_prompt_template = """
# You are a helpful AI assistant.

# Your task: Convert the user's informal product search query into a refined, concise, and optimized web search query.

# **Important:**

# - Output ONLY the refined query.
# - Output EXACTLY one line.
# - DO NOT add any explanations, comments, or extra text.
# - DO NOT add quotation marks or punctuation unless part of the search query.
# - Your output must be the final search query ONLY.

# User's informal query:
# "{user_query}"

# Refined Query:
# """

# refine_prompt = PromptTemplate(input_variables=["user_query"], template=refine_prompt_template)
# refine_chain = LLMChain(llm=llm, prompt=refine_prompt)

# def clean_query(query: str) -> str:
#     if query.startswith('"') and query.endswith('"'):
#         query = query[1:-1]
#     query = query.replace('₹', 'INR')
#     return query.strip()

# def get_refined_query(user_query: str) -> str:
#     raw_output = refine_chain.run(user_query)
#     refined_query = clean_query(raw_output)
#     return refined_query

# def search_duckduckgo(query: str, max_results: int = 5):
#     results = []
#     with DDGS() as ddgs:
#         for r in ddgs.text(query, region='in-en', safesearch='moderate', max_results=max_results):
#             results.append({
#                 "title": r.get("title"),
#                 "href": r.get("href"),
#                 "body": r.get("body")
#             })
#     return results

# # Prompt for extracting product names
# product_name_prompt_template = """
# You are an AI assistant specialized in extracting product names.

# Given the following web search snippets, extract only product names mentioned.

# Output ONLY a valid Python list of strings — do not explain anything.

# Snippets:
# {snippets}

# Product names list:
# """

# product_name_prompt = PromptTemplate(
#     input_variables=["snippets"],
#     template=product_name_prompt_template
# )
# product_name_chain = LLMChain(llm=llm, prompt=product_name_prompt)

# def extract_product_names_from_snippets(snippets_list):
#     combined_snippets = "\n".join(snippets_list)
#     llm_response = product_name_chain.run(combined_snippets)

#     # Try to safely parse it into a Python list
#     try:
#         product_list = eval(llm_response.strip())
#         if isinstance(product_list, list):
#             return [item.strip() for item in product_list if isinstance(item, str)]
#     except Exception:
#         pass

#     # Fallback in case LLM gives newline-separated text
#     return [line.strip() for line in llm_response.splitlines() if line.strip() and not line.lower().startswith("note")]

# # --- Main Execution ---
# if __name__ == "__main__":
#     test_query = "I want some headphones that cancel noise well, have good bass, and are wireless, but not too expensive—say under ₹3000."

#     # Step 1: Refine query
#     refined_query = get_refined_query(test_query)
#     print("Refined Query:", refined_query)

#     # Step 2: Get search results
#     search_results = search_duckduckgo(refined_query)

#     # Step 3: Extract snippets
#     snippets = [result["body"] for result in search_results if result.get("body")]

#     # Step 4: Extract product names from snippets
#     product_names = extract_product_names_from_snippets(snippets)

#     print("\nExtracted Product Names:")
#     print(product_names)

#     # Step 5: Save to product.json
#     with open("product.json", "w", encoding="utf-8") as f:
#         json.dump({"product_names": product_names}, f, ensure_ascii=False, indent=4)
