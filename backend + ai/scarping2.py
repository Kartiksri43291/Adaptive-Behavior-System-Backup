# import asyncio
# import json
# import re
# import os
# from playwright.async_api import async_playwright

# # Define the list of categories
# CATEGORIES = [
#     "mobiles", "laptops", "earbuds", "smartwatches", "jeans",
#     "casual_shoes", "kitchen_appliances", "face_wash", "bedsheets",
#     "headphones", "powerbanks"
# ]

# # Function to determine the category from the user query
# def get_query_category(user_query):
#     query_words = user_query.lower().split()
#     for category in CATEGORIES:
#         if category in query_words:
#             return category
#     return None

# # Load product list from product.json
# with open("product.json", "r") as f:
#     product_list = json.load(f)

# # Define selector data for each category
# selector_data = {
#     "mobiles": {"selector_type": "class", "selector_value": "tUxRFH"},
#     "laptops": {"selector_type": "class", "selector_value": "tUxRFH"},
#     "earbuds": {"selector_type": "class", "selector_value": "slAVV4"},
#     "smartwatches": {"selector_type": "data-id", "selector_value": "SMW"},
#     "jeans": {"selector_type": "data-id", "selector_value": "JEA"},
#     "casual_shoes": {"selector_type": "data-id", "selector_value": "SHO"},
#     "kitchen_appliances": {"selector_type": "class", "selector_value": "slAVV4"},
#     "face_wash": {"selector_type": "class", "selector_value": "slAVV4"},
#     "bedsheets": {"selector_type": "class", "selector_value": "slAVV4"},
#     "headphones": {"selector_type": "class", "selector_value": "slAVV4"},
#     "powerbanks": {"selector_type": "class", "selector_value": "slAVV4"}
# }

# # Function to scrape product details from Flipkart
# async def scrape_flipkart_products(query_category, product_list):
#     query_info = selector_data[query_category]
#     selector_type = query_info["selector_type"]
#     selector_value = query_info["selector_value"]

#     scraped_results = []

#     async with async_playwright() as p:
#         browser = await p.chromium.launch(headless=False)
#         context = await browser.new_context()
#         page = await context.new_page()

#         for product_name in product_list:
#             search_url = "https://www.flipkart.com"
#             await page.goto(search_url)

#             # Close login popup if it appears
#             try:
#                 close_btn = await page.query_selector("button._2KpZ6l._2doB4z")
#                 if close_btn:
#                     await close_btn.click()
#             except:
#                 pass

#             # Type in search bar
#             await page.fill("input[name='q']", product_name)
#             await page.keyboard.press("Enter")
#             await page.wait_for_load_state("load")
#             await asyncio.sleep(5)

#             # Build selector
#             if selector_type == "data-id":
#                 selector = f"div[data-id^='{selector_value}']"
#             else:
#                 selector = f"div.{selector_value}"

#             await page.wait_for_selector(selector, timeout=15000)
#             product_cards = await page.query_selector_all(selector)

#             for card in product_cards[:5]:  # limit to 5
#                 try:
#                     title, product_url, image_link, price, discount, description, rating = "N/A", "N/A", "N/A", "N/A", "N/A", "N/A", "3"

#                     # Title and URL
#                     a_tags = await card.query_selector_all("a[href]")
#                     for a in a_tags:
#                         maybe_title = await a.get_attribute("title")
#                         maybe_href = await a.get_attribute("href")
#                         if maybe_title:
#                             title = maybe_title
#                         if maybe_href:
#                             product_url = "https://www.flipkart.com" + maybe_href
#                         if title != "N/A" and product_url != "N/A":
#                             break

#                     # Image
#                     img_tag = await card.query_selector("img")
#                     image_link = await img_tag.get_attribute("src") if img_tag else "N/A"

#                     # Price and Discount
#                     all_divs = await card.query_selector_all("div")
#                     for div in all_divs:
#                         try:
#                             text = await div.inner_text()
#                             if price == "N/A" and "₹" in text:
#                                 match = re.search(r"₹[\d,]+", text)
#                                 if match:
#                                     price = match.group(0)
#                             if discount == "N/A" and "%" in text:
#                                 match = re.search(r"(\d+)%", text)
#                                 if match:
#                                     discount = match.group(1)
#                         except:
#                             continue

#                     # Visit detail page for description and rating
#                     detail_page = await context.new_page()
#                     try:
#                         await detail_page.goto(product_url)
#                         await asyncio.sleep(2)
#                         try:
#                             desc_element = await detail_page.query_selector("div.Xbd0Sd")
#                             if desc_element:
#                                 description = await desc_element.inner_text()
#                                 description = re.sub(r"^Description\s*\n*", "", description).strip()
#                         except:
#                             description = title

#                         try:
#                             rating_element = await detail_page.query_selector("div[class^='XQDdHH']")
#                             if rating_element:
#                                 rating = await rating_element.inner_text()
#                         except:
#                             pass

#                     except Exception as e:
#                         print("Error opening product detail:", e)
#                     finally:
#                         await detail_page.close()

#                     scraped_results.append({
#                         "title": title,
#                         "price": price,
#                         "discount": discount,
#                         "product_url": product_url,
#                         "image_link": image_link,
#                         "description": description,
#                         "rating": rating,
#                         "source": "flipkart",
#                         "category": query_category
#                     })

#                 except Exception as e:
#                     print("❗ Product parse error:", e)
#                     continue

#         await browser.close()

#     # Save results to new.json
#     with open("new.json", "w", encoding="utf-8") as f:
#         json.dump(scraped_results, f, indent=4, ensure_ascii=False)
#     print("✅ All products saved to new.json")

# # Main function to execute the scraping process
# async def main():
#     user_query = "I want some headphones that cancel noise well, have good bass, and are wireless, but not too expensive—say under ₹3000."
#     query_category = get_query_category(user_query)
#     if query_category:
#         await scrape_flipkart_products(query_category, product_list)
#     else:
#         print("No matching category found in the user query.")

# # Run the main function
# asyncio.run(main())



# import asyncio
# import json
# import re
# import os
# from playwright.async_api import async_playwright

# # Define the list of categories
# CATEGORIES = [
#     "mobiles", "laptops", "earbuds", "smartwatches", "jeans",
#     "casual_shoes", "kitchen_appliances", "face_wash", "bedsheets",
#     "headphones", "powerbanks"
# ]

# # Determine category from query
# def get_query_category(user_query):
#     query_words = user_query.lower().split()
#     for category in CATEGORIES:
#         if category in query_words:
#             return category
#     return None

# # Load product list from product.json
# with open("product.json", "r") as f:
#     product_data = json.load(f)

# product_names = product_data["product_names"]  # ✅ Access list properly

# # Selector mapping
# selector_data = {
#     "mobiles": {"selector_type": "class", "selector_value": "tUxRFH"},
#     "laptops": {"selector_type": "class", "selector_value": "tUxRFH"},
#     "earbuds": {"selector_type": "class", "selector_value": "slAVV4"},
#     "smartwatches": {"selector_type": "data-id", "selector_value": "SMW"},
#     "jeans": {"selector_type": "data-id", "selector_value": "JEA"},
#     "casual_shoes": {"selector_type": "data-id", "selector_value": "SHO"},
#     "kitchen_appliances": {"selector_type": "class", "selector_value": "slAVV4"},
#     "face_wash": {"selector_type": "class", "selector_value": "slAVV4"},
#     "bedsheets": {"selector_type": "class", "selector_value": "slAVV4"},
#     "headphones": {"selector_type": "class", "selector_value": "slAVV4"},
#     "powerbanks": {"selector_type": "class", "selector_value": "slAVV4"}
# }

# # Scrape Flipkart
# async def scrape_flipkart_products(query_category, product_names):
#     query_info = selector_data[query_category]
#     selector_type = query_info["selector_type"]
#     selector_value = query_info["selector_value"]

#     scraped_results = []

#     async with async_playwright() as p:
#         browser = await p.chromium.launch(headless=False)
#         context = await browser.new_context()
#         page = await context.new_page()

#         for product_name in product_names:
#             search_query = f"{product_name} {query_category.replace('_', ' ')}"
#             print(f"🔍 Searching: {search_query}")
#             search_url = "https://www.flipkart.com"
#             await page.goto(search_url)

#             try:
#                 close_btn = await page.query_selector("button._2KpZ6l._2doB4z")
#                 if close_btn:
#                     await close_btn.click()
#             except:
#                 pass

#             await page.fill("input[name='q']", search_query)
#             await page.keyboard.press("Enter")
#             await page.wait_for_load_state("load")
#             await asyncio.sleep(5)

#             if selector_type == "data-id":
#                 selector = f"div[data-id^='{selector_value}']"
#             else:
#                 selector = f"div.{selector_value}"

#             try:
#                 await page.wait_for_selector(selector, timeout=15000)
#                 product_cards = await page.query_selector_all(selector)
#             except:
#                 print(f"❌ No products found for: {search_query}")
#                 continue

#             for card in product_cards[:5]:
#                 try:
#                     title, product_url, image_link, price, discount, description, rating = "N/A", "N/A", "N/A", "N/A", "N/A", "N/A", "3"

#                     a_tags = await card.query_selector_all("a[href]")
#                     for a in a_tags:
#                         maybe_title = await a.get_attribute("title")
#                         maybe_href = await a.get_attribute("href")
#                         if maybe_title:
#                             title = maybe_title
#                         if maybe_href:
#                             product_url = "https://www.flipkart.com" + maybe_href
#                         if title != "N/A" and product_url != "N/A":
#                             break

#                     img_tag = await card.query_selector("img")
#                     image_link = await img_tag.get_attribute("src") if img_tag else "N/A"

#                     all_divs = await card.query_selector_all("div")
#                     for div in all_divs:
#                         try:
#                             text = await div.inner_text()
#                             if price == "N/A" and "₹" in text:
#                                 match = re.search(r"₹[\d,]+", text)
#                                 if match:
#                                     price = match.group(0)
#                             if discount == "N/A" and "%" in text:
#                                 match = re.search(r"(\d+)%", text)
#                                 if match:
#                                     discount = match.group(1)
#                         except:
#                             continue

#                     detail_page = await context.new_page()
#                     try:
#                         await detail_page.goto(product_url)
#                         await asyncio.sleep(2)

#                         try:
#                             desc_element = await detail_page.query_selector("div.Xbd0Sd")
#                             if desc_element:
#                                 description = await desc_element.inner_text()
#                                 description = re.sub(r"^Description\s*\n*", "", description).strip()
#                         except:
#                             description = title

#                         try:
#                             rating_element = await detail_page.query_selector("div[class^='XQDdHH']")
#                             if rating_element:
#                                 rating = await rating_element.inner_text()
#                         except:
#                             pass

#                     except Exception as e:
#                         print("❗ Detail page error:", e)
#                     finally:
#                         await detail_page.close()

#                     scraped_results.append({
#                         "title": title,
#                         "price": price,
#                         "discount": discount,
#                         "product_url": product_url,
#                         "image_link": image_link,
#                         "description": description,
#                         "rating": rating,
#                         "source": "flipkart",
#                         "category": query_category
#                     })

#                 except Exception as e:
#                     print("❗ Card parse error:", e)
#                     continue

#             await asyncio.sleep(2)  # ✅ delay before next search

#         await browser.close()

#     with open("new.json", "w", encoding="utf-8") as f:
#         json.dump(scraped_results, f, indent=4, ensure_ascii=False)
#     print("✅ All products saved to new.json")

# # Main
# async def main():
#     user_query = "I want some headphones that cancel noise well, have good bass, and are wireless, but not too expensive—say under ₹3000."
#     query_category = get_query_category(user_query)
#     if query_category:
#         await scrape_flipkart_products(query_category, product_names)
#     else:
#         print("❗ No matching category found in the user query.")

# # Run
# asyncio.run(main())



import asyncio
import json
import re
from playwright.async_api import async_playwright

# Define the list of categories
CATEGORIES = [
    "mobiles", "laptops", "earbuds", "smartwatches", "jeans",
    "casual_shoes", "kitchen_appliances", "face_wash", "bedsheets",
    "headphones", "powerbanks"
]

# Function to determine the category from the user query
def get_query_category(user_query):
    query_words = user_query.lower().split()
    for category in CATEGORIES:
        if category in query_words:
            return category
    return None

# Load product list from product.json
with open("product.json", "r") as f:
    product_list = json.load(f)["product_names"]

# Define selector data for each category
selector_data = {
    "mobiles": {"selector_type": "class", "selector_value": "tUxRFH"},
    "laptops": {"selector_type": "class", "selector_value": "tUxRFH"},
    "earbuds": {"selector_type": "class", "selector_value": "slAVV4"},
    "smartwatches": {"selector_type": "data-id", "selector_value": "SMW"},
    "jeans": {"selector_type": "data-id", "selector_value": "JEA"},
    "casual_shoes": {"selector_type": "data-id", "selector_value": "SHO"},
    "kitchen_appliances": {"selector_type": "class", "selector_value": "slAVV4"},
    "face_wash": {"selector_type": "class", "selector_value": "slAVV4"},
    "bedsheets": {"selector_type": "class", "selector_value": "slAVV4"},
    "headphones": {"selector_type": "class", "selector_value": "slAVV4"},
    "powerbanks": {"selector_type": "class", "selector_value": "slAVV4"}
}

# Function to scrape product details from Flipkart
async def scrape_flipkart_products(query_category, product_names):
    query_info = selector_data[query_category]
    selector_type = query_info["selector_type"]
    selector_value = query_info["selector_value"]

    scraped_results = []

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context()
        page = await context.new_page()

        for product_name in product_names:
            # Append category as keyword to search for better results
            search_query = f"{product_name} {query_category.replace('_', ' ')}"
            print(f"🔍 Searching: {search_query}")

            await page.goto("https://www.flipkart.com")

            # Close login popup if present
            try:
                close_btn = await page.query_selector("button._2KpZ6l._2doB4z")
                if close_btn:
                    await close_btn.click()
            except:
                pass

            # Wait 3 seconds and reload page before typing search
            await asyncio.sleep(3)
            await page.reload()
            await page.wait_for_load_state("load")

            # Type search query and submit
            await page.fill("input[name='q']", search_query)
            await page.keyboard.press("Enter")
            await page.wait_for_load_state("load")
            await asyncio.sleep(5)

            # Build selector for product cards
            if selector_type == "data-id":
                selector = f"div[data-id^='{selector_value}']"
            else:
                selector = f"div.{selector_value}"

            try:
                await page.wait_for_selector(selector, timeout=15000)
                product_cards = await page.query_selector_all(selector)
            except:
                print(f"❌ No products found for: {search_query}")
                continue

            # Scrape only top 5 products per product_name
            for card in product_cards[:5]:
                try:
                    title = "N/A"
                    product_url = "N/A"
                    image_link = "N/A"
                    price = "N/A"
                    discount = "N/A"
                    description = "N/A"
                    rating = "3"

                    # Extract title and product url
                    a_tags = await card.query_selector_all("a[href]")
                    for a in a_tags:
                        maybe_title = await a.get_attribute("title")
                        maybe_href = await a.get_attribute("href")
                        if maybe_title:
                            title = maybe_title
                        if maybe_href:
                            product_url = "https://www.flipkart.com" + maybe_href
                        if title != "N/A" and product_url != "N/A":
                            break

                    # Extract image link
                    img_tag = await card.query_selector("img")
                    image_link = await img_tag.get_attribute("src") if img_tag else "N/A"

                    # Extract price and discount
                    all_divs = await card.query_selector_all("div")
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
                                    discount = match.group(1)
                        except:
                            continue

                    # Open detail page to fetch description and rating
                    detail_page = await context.new_page()
                    try:
                        await detail_page.goto(product_url)
                        await asyncio.sleep(2)

                        try:
                            desc_element = await detail_page.query_selector("div.Xbd0Sd")
                            if desc_element:
                                description = await desc_element.inner_text()
                                description = re.sub(r"^Description\s*\n*", "", description).strip()
                        except:
                            description = title

                        try:
                            rating_element = await detail_page.query_selector("div[class^='XQDdHH']")
                            if rating_element:
                                rating = await rating_element.inner_text()
                        except:
                            pass

                    except Exception as e:
                        print("❗ Detail page error:", e)
                    finally:
                        await detail_page.close()

                    scraped_results.append({
                        "title": title,
                        "price": price,
                        "discount": discount,
                        "product_url": product_url,
                        "image_link": image_link,
                        "description": description,
                        "rating": rating,
                        "source": "flipkart",
                        "category": query_category
                    })

                except Exception as e:
                    print("❗ Card parse error:", e)
                    continue

            # Wait a bit before next product search
            await asyncio.sleep(2)

        await browser.close()

    # Save results to new.json
    with open("new.json", "w", encoding="utf-8") as f:
        json.dump(scraped_results, f, indent=4, ensure_ascii=False)
    print("✅ All products saved to new.json")

# Main function to execute the scraping process
async def main():
    user_query = "I want some headphones that cancel noise well, have good bass, and are wireless, but not too expensive—say under ₹3000."
    query_category = get_query_category(user_query)
    if query_category:
        await scrape_flipkart_products(query_category, product_list)
    else:
        print("No matching category found in the user query.")

# Run the main function
if __name__ == "__main__":
    asyncio.run(main())
