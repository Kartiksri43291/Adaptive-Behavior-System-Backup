

# import asyncio
# from playwright.async_api import async_playwright
# from datetime import datetime
# import json
# import re

# async def scrape_flipkart_category(category_name, category_url, product_card_class, max_items=10):
#     all_items = []

#     async with async_playwright() as p:
#         browser = await p.chromium.launch(headless=False)
#         page = await browser.new_page()
#         await page.goto(category_url, timeout=60000)

#         selector = f"div.{product_card_class}"
#         await page.wait_for_selector(selector, timeout=15000)
#         product_cards = await page.query_selector_all(selector)

#         print(f"\n🔍 Found {len(product_cards)} products in '{category_name}'")

#         count = 0
#         for card in product_cards:
#             if count >= max_items:
#                 break

#             try:
#                 # Find all anchor tags in the product card
#                 a_tags = await card.query_selector_all("a[href]")
#                 title = "N/A"
#                 product_url = "N/A"

#                 if a_tags:
#                     title = await a_tags[0].get_attribute("title") or "N/A"
#                     product_url = await a_tags[0].get_attribute("href") or "N/A"
#                     if title == "N/A" and len(a_tags) > 1:
#                         title = await a_tags[1].get_attribute("title") or "N/A"
#                         product_url = await a_tags[1].get_attribute("href") or product_url

#                     if product_url and not product_url.startswith("http"):
#                         product_url = "https://www.flipkart.com" + product_url

#                 # Image link from <img>
#                 img_tag = await card.query_selector("img")
#                 image_link = await img_tag.get_attribute("src") if img_tag else "N/A"

#                 # Initialize values
#                 price = "N/A"
#                 rating = "N/A"
#                 discount = "N/A"

#                 # Loop through all divs to find ₹, ★, and % values
#                 all_divs = await card.query_selector_all("div")
#                 for div in all_divs:
#                     text = await div.inner_text()

#                     if "₹" in text and price == "N/A":
#                         price_match = re.search(r"₹[\d,]+", text)
#                         if price_match:
#                             price = price_match.group()

#                     if "★" in text and rating == "N/A":
#                         rating_match = re.search(r"[\d.]+(?=★)", text)
#                         if rating_match:
#                             rating = rating_match.group()

#                     if "%" in text and discount == "N/A":
#                         discount_match = re.search(r"\d+%", text)
#                         if discount_match:
#                             discount = discount_match.group()

#                     if price != "N/A" and rating != "N/A" and discount != "N/A":
#                         break

#                 print(f"✔ {title or 'No Title'} | ₹{price} | ⭐{rating} | 🔻{discount}")

#                 all_items.append({
#                     "title": title or "N/A",
#                     "price": price,
#                     "rating": rating,
#                     "discount": discount,
#                     "product_url": product_url,
#                     "image_link": image_link,
#                     "timestamp": datetime.utcnow().isoformat(),
#                     "source": "flipkart",
#                     "category": category_name
#                 })

#                 count += 1

#             except Exception as e:
#                 print(f"⚠️ Error parsing product: {e}")
#                 continue

#         await browser.close()

#         # Save to JSON
#         filename = f"{category_name}_products.json"
#         with open(filename, "w", encoding='utf-8') as f:
#             json.dump(all_items, f, indent=4, ensure_ascii=False)

#         print(f"\n✅ Saved {len(all_items)} products to {filename}")
#         return all_items


# # Example usage
# async def main():
#     await scrape_flipkart_category(
#         category_name="cooler_bags",
#         category_url="https://www.flipkart.com/search?q=cooler+bags",
#         product_card_class="slAVV4",
#         max_items=15
#     )

# if __name__ == "__main__":
#     asyncio.run(main())



# import asyncio
# from playwright.async_api import async_playwright
# from datetime import datetime
# import json
# import re

# async def scrape_flipkart_category(category_name, category_url, product_card_class, max_items=10):
#     all_items = []

#     async with async_playwright() as p:
#         browser = await p.chromium.launch(headless=False)
#         page = await browser.new_page()
#         await page.goto(category_url, timeout=60000)

#         selector = f"div.{product_card_class}"
#         await page.wait_for_selector(selector, timeout=15000)
#         product_cards = await page.query_selector_all(selector)

#         print(f"\n🔍 Found {len(product_cards)} products in '{category_name}'")

#         count = 0
#         for card in product_cards:
#             if count >= max_items:
#                 break

#             try:
#                 # Title and URL
#                 a_tags = await card.query_selector_all("a[href]")
#                 title = "N/A"
#                 product_url = "N/A"

#                 if a_tags:
#                     title = await a_tags[0].get_attribute("title") or "N/A"
#                     product_url = await a_tags[0].get_attribute("href") or "N/A"

#                     if title == "N/A" and len(a_tags) > 1:
#                         title = await a_tags[1].get_attribute("title") or "N/A"
#                         product_url = await a_tags[1].get_attribute("href") or product_url

#                     if product_url and not product_url.startswith("http"):
#                         product_url = "https://www.flipkart.com" + product_url

#                 # Image
#                 img_tag = await card.query_selector("img")
#                 image_link = await img_tag.get_attribute("src") if img_tag else "N/A"

#                 # Get all divs
#                 all_divs = await card.query_selector_all("div")

#                 price = "N/A"
#                 rating = "N/A"
#                 discount = "N/A"

#                 for div in all_divs:
#                     text = await div.inner_text()

#                     # Extract price (first ₹)
#                     if price == "N/A" and "₹" in text:
#                         price_match = re.search(r"₹[\d,]+", text)
#                         if price_match:
#                             price = price_match.group(0)

#                     # Extract rating (x.y⭐)
#                     if rating == "N/A" and "⭐" in text:
#                         rating_match = re.search(r"(\d\.\d)⭐", text)
#                         if rating_match:
#                             rating = rating_match.group(1)

#                     # Extract discount (last two digits of y%)
#                     if discount == "N/A" and "%" in text:
#                         discount_match = re.search(r"(\d+)%", text)
#                         if discount_match:
#                             discount_full = discount_match.group(1)
#                             if len(discount_full) >= 2:
#                                 discount = discount_full[-2:]  # last 2 digits
#                             else:
#                                 discount = discount_full

#                 print(f"✔ {title or 'No Title'} | ₹{price} | ⭐{rating} | ⬇{discount}%")

#                 all_items.append({
#                     "title": title or "N/A",
#                     "price": price,
#                     "rating": rating,
#                     "discount": discount,
#                     "product_url": product_url,
#                     "image_link": image_link,
#                     "timestamp": datetime.utcnow().isoformat(),
#                     "source": "flipkart",
#                     "category": category_name
#                 })

#                 count += 1

#             except Exception as e:
#                 print(f"⚠️ Error parsing product: {e}")
#                 continue

#         await browser.close()

#         filename = f"{category_name}_products.json"
#         with open(filename, "w", encoding='utf-8') as f:
#             json.dump(all_items, f, indent=4, ensure_ascii=False)

#         print(f"\n✅ Saved {len(all_items)} products to {filename}")
#         return all_items


# # Example usage
# async def main():
#     await scrape_flipkart_category(
#         category_name="cooler_bags",
#         category_url="https://www.flipkart.com/search?q=cooler+bags",
#         product_card_class="slAVV4",
#         max_items=15
#     )

# if __name__ == "__main__":
#     asyncio.run(main())



import asyncio
from playwright.async_api import async_playwright
from datetime import datetime
import json
import re

async def scrape_flipkart_category(category_name, category_url, product_card_class, max_items=10):
    all_items = []

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()
        await page.goto(category_url, timeout=60000)

        selector = f"div.{product_card_class}"
        await page.wait_for_selector(selector, timeout=15000)
        product_cards = await page.query_selector_all(selector)

        print(f"\n🔍 Found {len(product_cards)} products in '{category_name}'")

        count = 0
        for card in product_cards:
            if count >= max_items:
                break

            try:
                # Title and URL
                a_tags = await card.query_selector_all("a[href]")
                title = "N/A"
                product_url = "N/A"

                if a_tags:
                    title = await a_tags[0].get_attribute("title") or "N/A"
                    product_url = await a_tags[0].get_attribute("href") or "N/A"

                    if title == "N/A" and len(a_tags) > 1:
                        title = await a_tags[1].get_attribute("title") or "N/A"
                        product_url = await a_tags[1].get_attribute("href") or product_url

                    if product_url and not product_url.startswith("http"):
                        product_url = "https://www.flipkart.com" + product_url

                # Image
                img_tag = await card.query_selector("img")
                image_link = await img_tag.get_attribute("src") if img_tag else "N/A"

                # Get all divs
                all_divs = await card.query_selector_all("div")

                price = "N/A"
                discount = "N/A"

                for div in all_divs:
                    text = await div.inner_text()

                    # Extract price (first ₹)
                    if price == "N/A" and "₹" in text:
                        price_match = re.search(r"₹[\d,]+", text)
                        if price_match:
                            price = price_match.group(0)

                    # Extract discount (last two digits of y%)
                    if discount == "N/A" and "%" in text:
                        discount_match = re.search(r"(\d+)%", text)
                        if discount_match:
                            discount_full = discount_match.group(1)
                            if len(discount_full) >= 2:
                                discount = discount_full[-2:]  # last 2 digits
                            else:
                                discount = discount_full

                print(f"✔ {title or 'No Title'} | ₹{price} | ⬇{discount}%")

                all_items.append({
                    "title": title or "N/A",
                    "price": price,
                    "discount": discount,
                    "product_url": product_url,
                    "image_link": image_link,
                    "timestamp": datetime.utcnow().isoformat(),
                    "source": "flipkart",
                    "category": category_name
                })

                count += 1

            except Exception as e:
                print(f"⚠️ Error parsing product: {e}")
                continue

        await browser.close()

        filename = f"{category_name}.json"
        with open(filename, "w", encoding='utf-8') as f:
            json.dump(all_items, f, indent=4, ensure_ascii=False)

        print(f"\n✅ Saved {len(all_items)} products to {filename}")
        return all_items


# Example usage
async def main():
    await scrape_flipkart_category(
        category_name="tshirts",
        category_url="https://www.flipkart.com/search?q=tshirts",
        product_card_class="gqcSqV YGE0gZ",
        max_items=15
    )

if __name__ == "__main__":
    asyncio.run(main())

# summer
#         "tshirts": "https://www.flipkart.com/search?q=tshirts",data_id = "TSH",
#         "shorts": "https://www.flipkart.com/search?q=shorts+men+women",data_id = "SRT",
#         "cotton_kurtas": "https://www.flipkart.com/search?q=cotton+kurtas",data_id = "KTA",
#         "cooler_bags": "https://www.flipkart.com/search?q=cooler+bags",class = "slAVV4",
#         "sunglasses": "https://www.flipkart.com/search?q=sunglasses",data_id = "SGL"
#         "flip_flops": "https://www.flipkart.com/search?q=flip+flops",data_id = "SFF"
#         "air_conditioners": "https://www.flipkart.com/search?q=air+conditioners",class = "tUxRFH"
#         "air_coolers": "https://www.flipkart.com/search?q=air+coolers",class = "slAVV4"
#         "usb_fans": "https://www.flipkart.com/search?q=mini+usb+fans",class = "slAVV4"
#         "sunscreen": "https://www.flipkart.com/search?q=sunscreen",class = "slAVV4"
#         "face_mist": "https://www.flipkart.com/search?q=face+mist",class = "slAVV4"
#         "moisturizers": "https://www.flipkart.com/search?q=non+greasy+moisturizer",class = "slAVV4"
#         "cooling_bedsheets": "https://www.flipkart.com/search?q=cooling+bedsheets",class = "slAVV4"
#         "cotton_curtains": "https://www.flipkart.com/search?q=cotton+curtains",class = "slAVV4"
#         "water_bottles": "https://www.flipkart.com/search?q=insulated+water+bottle",class = "slAVV4"
#         "cooler_bags": "https://www.flipkart.com/search?q=cooler+bags",class = "slAVV4"
#         "cold_juice_bottles": "https://www.flipkart.com/search?q=cold+press+juice",class = "tUxRFH"
#         "baby_clothes": "https://www.flipkart.com/search?q=summer+baby+clothes",data_id = "KPB"
#         "mini_fans": "https://www.flipkart.com/search?q=portable+mini+fans",class = "slAVV4"

# winter


