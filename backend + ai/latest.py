
###  SOLID WORKING

# part 1(for those whose title is in anchor tag)

# import asyncio
# from playwright.async_api import async_playwright
# from datetime import datetime
# import json
# import re

# categories = {
#     "tshirts": {"url": "https://www.flipkart.com/search?q=tshirts", "selector_type": "data-id", "selector_value": "TSH"},
#     "shorts": {"url": "https://www.flipkart.com/search?q=shorts+men+women", "selector_type": "data-id", "selector_value": "SRT"},
#     "cotton_kurtas": {"url": "https://www.flipkart.com/search?q=cotton+kurtas", "selector_type": "data-id", "selector_value": "KTA"},
#     "cooler_bags": {"url": "https://www.flipkart.com/search?q=cooler+bags", "selector_type": "class", "selector_value": "slAVV4"},
#     "sunglasses": {"url": "https://www.flipkart.com/search?q=sunglasses", "selector_type": "data-id", "selector_value": "SGL"},
#     "flip_flops": {"url": "https://www.flipkart.com/search?q=flip+flops", "selector_type": "data-id", "selector_value": "SFF"},
#     "air_conditioners": {"url": "https://www.flipkart.com/search?q=air+conditioners", "selector_type": "class", "selector_value": "tUxRFH"},
#     "air_coolers": {"url": "https://www.flipkart.com/search?q=air+coolers", "selector_type": "class", "selector_value": "slAVV4"},
#     "usb_fans": {"url": "https://www.flipkart.com/search?q=mini+usb+fans", "selector_type": "class", "selector_value": "slAVV4"},
#     "sunscreen": {"url": "https://www.flipkart.com/search?q=sunscreen", "selector_type": "class", "selector_value": "slAVV4"},
#     "face_mist": {"url": "https://www.flipkart.com/search?q=face+mist", "selector_type": "class", "selector_value": "slAVV4"},
#     "moisturizers": {"url": "https://www.flipkart.com/search?q=non+greasy+moisturizer", "selector_type": "class", "selector_value": "slAVV4"},
#     "cooling_bedsheets": {"url": "https://www.flipkart.com/search?q=cooling+bedsheets", "selector_type": "class", "selector_value": "slAVV4"},
#     "cotton_curtains": {"url": "https://www.flipkart.com/search?q=cotton+curtains", "selector_type": "class", "selector_value": "slAVV4"},
#     "water_bottles": {"url": "https://www.flipkart.com/search?q=insulated+water+bottle", "selector_type": "class", "selector_value": "slAVV4"},
#     "baby_clothes": {"url": "https://www.flipkart.com/search?q=summer+baby+clothes", "selector_type": "data-id", "selector_value": "KPB"},
#     "mini_fans": {"url": "https://www.flipkart.com/search?q=portable+mini+fans", "selector_type": "class", "selector_value": "slAVV4"}
# }

# async def scrape_flipkart_category(category_name, category_info, max_items=10):
#     url = category_info["url"]
#     selector_type = category_info["selector_type"]
#     selector_value = category_info["selector_value"]

#     all_items = []

#     async with async_playwright() as p:
#         browser = await p.chromium.launch(headless=False)
#         page = await browser.new_page()
#         await page.goto(url, timeout=60000)

#         # Wait before refreshing
#         print("⏳ Waiting 10 seconds after initial load...")
#         await asyncio.sleep(10)

#         # Refresh the page
#         print("🔁 Refreshing the page to ensure full content load...")
#         await page.reload()
#         await asyncio.sleep(5)  # Give some buffer after refresh

#         # Choose selector
#         selector = f"div[data-id^='{selector_value}']" if selector_type == "data-id" else f"div.{selector_value}"
#         await page.wait_for_selector(selector, timeout=15000)
#         product_cards = await page.query_selector_all(selector)

#         print(f"\n🔍 Found {len(product_cards)} products in '{category_name}'")

#         count = 0
#         for card in product_cards:
#             if count >= max_items:
#                 break

#             try:
#                 a_tags = await card.query_selector_all("a[href]")
#                 title = "N/A"
#                 product_url = "N/A"

#                 for a in a_tags:
#                     maybe_title = await a.get_attribute("title")
#                     maybe_href = await a.get_attribute("href")

#                     if maybe_title:
#                         title = maybe_title
#                     if maybe_href:
#                         product_url = "https://www.flipkart.com" + maybe_href if not maybe_href.startswith("http") else maybe_href

#                     if title != "N/A" and product_url != "N/A":
#                         break

#                 img_tag = await card.query_selector("img")
#                 image_link = await img_tag.get_attribute("src") if img_tag else "N/A"

#                 all_divs = await card.query_selector_all("div")
#                 price = "N/A"
#                 discount = "N/A"

#                 for div in all_divs:
#                     try:
#                         text = await div.inner_text()

#                         if price == "N/A" and "₹" in text:
#                             match = re.search(r"₹[\d,]+", text)
#                             if match:
#                                 price = match.group(0)

#                         if discount == "N/A" and "%" in text:
#                             match = re.search(r"(\d+)%", text)
#                             if match:
#                                 full = match.group(1)
#                                 discount = full[-2:] if len(full) >= 2 else full
#                     except:
#                         continue

#                 print(f"✔ {title} | ₹{price} | ⬇{discount}%")

#                 all_items.append({
#                     "title": title,
#                     "price": price,
#                     "discount": discount,
#                     "product_url": product_url,
#                     "image_link": image_link,
#                     "timestamp": datetime.utcnow().isoformat(),
#                     "source": "flipkart",
#                     "category": category_name
#                 })

#                 count += 1

#             except Exception as e:
#                 print(f"⚠️ Error: {e}")
#                 continue

#         await browser.close()

#         filename = f"{category_name}.json"
#         with open(filename, "w", encoding="utf-8") as f:
#             json.dump(all_items, f, indent=4, ensure_ascii=False)

#         print(f"\n✅ Saved {len(all_items)} items to {filename}")
#         return all_items


# # Batch runner with refresh logic
# async def main():
#     max_items = 15
#     delay_between_requests = 10  # seconds

#     for category_name, category_info in categories.items():
#         try:
#             await scrape_flipkart_category(category_name, category_info, max_items=max_items)
#         except Exception as e:
#             print(f"❌ Failed to scrape {category_name}: {e}")
#         print(f"⏳ Waiting for {delay_between_requests} seconds before next category...\n")
#         await asyncio.sleep(delay_between_requests)

# if __name__ == "__main__":
#     asyncio.run(main())


# part 2 (for those whose title is in div block)

# import asyncio
# from playwright.async_api import async_playwright
# from datetime import datetime
# import json
# import re

# categories = {
#     "tshirts": {"url": "https://www.flipkart.com/search?q=tshirts", "selector_type": "data-id", "selector_value": "TSH"},
#     "shorts": {"url": "https://www.flipkart.com/search?q=shorts+men+women", "selector_type": "data-id", "selector_value": "SRT"},
#     "cotton_kurtas": {"url": "https://www.flipkart.com/search?q=cotton+kurtas", "selector_type": "data-id", "selector_value": "KTA"},
#     "cooler_bags": {"url": "https://www.flipkart.com/search?q=cooler+bags", "selector_type": "class", "selector_value": "slAVV4"},
#     "sunglasses": {"url": "https://www.flipkart.com/search?q=sunglasses", "selector_type": "data-id", "selector_value": "SGL"},
#     "flip_flops": {"url": "https://www.flipkart.com/search?q=flip+flops", "selector_type": "data-id", "selector_value": "SFF"},
#     "air_conditioners": {"url": "https://www.flipkart.com/search?q=air+conditioners", "selector_type": "class", "selector_value": "tUxRFH"},
#     "air_coolers": {"url": "https://www.flipkart.com/search?q=air+coolers", "selector_type": "class", "selector_value": "slAVV4"},
#     "usb_fans": {"url": "https://www.flipkart.com/search?q=mini+usb+fans", "selector_type": "class", "selector_value": "slAVV4"},
#     "sunscreen": {"url": "https://www.flipkart.com/search?q=sunscreen", "selector_type": "class", "selector_value": "slAVV4"},
#     "face_mist": {"url": "https://www.flipkart.com/search?q=face+mist", "selector_type": "class", "selector_value": "slAVV4"},
#     "moisturizers": {"url": "https://www.flipkart.com/search?q=non+greasy+moisturizer", "selector_type": "class", "selector_value": "slAVV4"},
#     "cooling_bedsheets": {"url": "https://www.flipkart.com/search?q=cooling+bedsheets", "selector_type": "class", "selector_value": "slAVV4"},
#     "cotton_curtains": {"url": "https://www.flipkart.com/search?q=cotton+curtains", "selector_type": "class", "selector_value": "slAVV4"},
#     "water_bottles": {"url": "https://www.flipkart.com/search?q=insulated+water+bottle", "selector_type": "class", "selector_value": "slAVV4"},
#     "baby_clothes": {"url": "https://www.flipkart.com/search?q=summer+baby+clothes", "selector_type": "data-id", "selector_value": "KPB"},
#     "mini_fans": {"url": "https://www.flipkart.com/search?q=portable+mini+fans", "selector_type": "class", "selector_value": "slAVV4"}
# }

# async def scrape_flipkart_category(category_name, category_info, max_items=10):
#     url = category_info["url"]
#     selector_type = category_info["selector_type"]
#     selector_value = category_info["selector_value"]

#     all_items = []

#     async with async_playwright() as p:
#         browser = await p.chromium.launch(headless=False)
#         page = await browser.new_page()
#         await page.goto(url, timeout=60000)

#         # Wait before refreshing
#         print("⏳ Waiting 5 seconds after initial load...")
#         await asyncio.sleep(10)

#         # Refresh the page
#         print("🔁 Refreshing the page to ensure full content load...")
#         await page.reload()
#         await asyncio.sleep(5)  # Give some buffer after refresh

#         # Choose selector
#         selector = f"div[data-id^='{selector_value}']" if selector_type == "data-id" else f"div.{selector_value}"
#         await page.wait_for_selector(selector, timeout=15000)
#         product_cards = await page.query_selector_all(selector)

#         print(f"\n🔍 Found {len(product_cards)} products in '{category_name}'")

#         count = 0
#         for card in product_cards:
#             if count >= max_items:
#                 break

#             try:
#                 # === UPDATED PART: Extract product headline from nested div 'KzDlHZ' ===
#                 title_div = await card.query_selector("div.KzDlHZ")
#                 title = await title_div.inner_text() if title_div else "N/A"

#                 # Extract product URL from first anchor tag with href
#                 product_url = "N/A"
#                 a_tag = await card.query_selector("a[href]")
#                 if a_tag:
#                     href = await a_tag.get_attribute("href")
#                     if href:
#                         product_url = "https://www.flipkart.com" + href if not href.startswith("http") else href
#                 # === END UPDATED PART ===

#                 img_tag = await card.query_selector("img")
#                 image_link = await img_tag.get_attribute("src") if img_tag else "N/A"

#                 all_divs = await card.query_selector_all("div")
#                 price = "N/A"
#                 discount = "N/A"

#                 for div in all_divs:
#                     try:
#                         text = await div.inner_text()

#                         if price == "N/A" and "₹" in text:
#                             match = re.search(r"₹[\d,]+", text)
#                             if match:
#                                 price = match.group(0)

#                         if discount == "N/A" and "%" in text:
#                             match = re.search(r"(\d+)%", text)
#                             if match:
#                                 full = match.group(1)
#                                 discount = full[-2:] if len(full) >= 2 else full
#                     except:
#                         continue

#                 print(f"✔ {title} | ₹{price} | ⬇{discount}%")

#                 all_items.append({
#                     "title": title,
#                     "price": price,
#                     "discount": discount,
#                     "product_url": product_url,
#                     "image_link": image_link,
#                     "timestamp": datetime.utcnow().isoformat(),
#                     "source": "flipkart",
#                     "category": category_name
#                 })

#                 count += 1

#             except Exception as e:
#                 print(f"⚠️ Error: {e}")
#                 continue

#         await browser.close()

#         filename = f"{category_name}.json"
#         with open(filename, "w", encoding="utf-8") as f:
#             json.dump(all_items, f, indent=4, ensure_ascii=False)

#         print(f"\n✅ Saved {len(all_items)} items to {filename}")
#         return all_items


# # Batch runner with refresh logic
# async def main():
#     max_items = 15
#     delay_between_requests = 10  # seconds

#     for category_name, category_info in categories.items():
#         try:
#             await scrape_flipkart_category(category_name, category_info, max_items=max_items)
#         except Exception as e:
#             print(f"❌ Failed to scrape {category_name}: {e}")
#         print(f"⏳ Waiting for {delay_between_requests} seconds before next category...\n")
#         await asyncio.sleep(delay_between_requests)

# if __name__ == "__main__":
#     asyncio.run(main())




# full working code

# import asyncio
# from playwright.async_api import async_playwright
# from datetime import datetime
# import json
# import re

# categories = {
#     "tshirts": {"url": "https://www.flipkart.com/search?q=tshirts", "selector_type": "data-id", "selector_value": "TSH"},
#     "shorts": {"url": "https://www.flipkart.com/search?q=shorts+men+women", "selector_type": "data-id", "selector_value": "SRT"},
#     "cotton_kurtas": {"url": "https://www.flipkart.com/search?q=cotton+kurtas", "selector_type": "data-id", "selector_value": "KTA"},
#     "cooler_bags": {"url": "https://www.flipkart.com/search?q=cooler+bags", "selector_type": "class", "selector_value": "slAVV4"},
#     "sunglasses": {"url": "https://www.flipkart.com/search?q=sunglasses", "selector_type": "data-id", "selector_value": "SGL"},
#     "flip_flops": {"url": "https://www.flipkart.com/search?q=flip+flops", "selector_type": "data-id", "selector_value": "SFF"},
#     "air_conditioners": {"url": "https://www.flipkart.com/search?q=air+conditioners", "selector_type": "class", "selector_value": "tUxRFH"},
#     "air_coolers": {"url": "https://www.flipkart.com/search?q=air+coolers", "selector_type": "class", "selector_value": "slAVV4"},
#     "usb_fans": {"url": "https://www.flipkart.com/search?q=mini+usb+fans", "selector_type": "class", "selector_value": "slAVV4"},
#     "sunscreen": {"url": "https://www.flipkart.com/search?q=sunscreen", "selector_type": "class", "selector_value": "slAVV4"},
#     "face_mist": {"url": "https://www.flipkart.com/search?q=face+mist", "selector_type": "class", "selector_value": "slAVV4"},
#     "moisturizers": {"url": "https://www.flipkart.com/search?q=non+greasy+moisturizer", "selector_type": "class", "selector_value": "slAVV4"},
#     "cooling_bedsheets": {"url": "https://www.flipkart.com/search?q=cooling+bedsheets", "selector_type": "class", "selector_value": "slAVV4"},
#     "cotton_curtains": {"url": "https://www.flipkart.com/search?q=cotton+curtains", "selector_type": "class", "selector_value": "slAVV4"},
#     "water_bottles": {"url": "https://www.flipkart.com/search?q=insulated+water+bottle", "selector_type": "class", "selector_value": "slAVV4"},
#     "baby_clothes": {"url": "https://www.flipkart.com/search?q=summer+baby+clothes", "selector_type": "data-id", "selector_value": "KPB"},
#     "mini_fans": {"url": "https://www.flipkart.com/search?q=portable+mini+fans", "selector_type": "class", "selector_value": "slAVV4"}
# }

winter_categories = {
    # Clothing & Accessories
    "jackets": {
        "url": "https://www.flipkart.com/search?q=jackets+men+women",
        "selector_type": "data-id",
        "selector_value": "JCK"
    },
    "thermal_wear": {
        "url": "https://www.flipkart.com/search?q=thermal+wear",
        "selector_type": "data-id",
        "selector_value": "TML"
    },
    "winter_gloves": {
        "url": "https://www.flipkart.com/search?q=winter+gloves",
        "selector_type": "data-id",
        "selector_value": "GVE"
    },
    # Footwear
    "winter_boots": {
        "url": "https://www.flipkart.com/search?q=winter+boots",
        "selector_type": "data-id",
        "selector_value": "SHO"
    },
    "snow_boots": {
        "url": "https://www.flipkart.com/search?q=snow+boots",
        "selector_type": "data-id",
        "selector_value": "SHO"
    },
    # Home & Heating
    "space_heaters": {
        "url": "https://www.flipkart.com/search?q=space+heaters",
        "selector_type": "class",
        "selector_value": "slAVV4"
    },
    "electric_blankets": {
        "url": "https://www.flipkart.com/search?q=electric+blankets",
        "selector_type": "class",
        "selector_value": "slAVV4"
    },
    "heated_blankets": {
        "url": "https://www.flipkart.com/search?q=heated+blankets",
        "selector_type": "class",
        "selector_value": "slAVV4"
    },
    
    # Winter Sports & Outdoor Gear
    "snowboarding_gear": {
        "url": "https://www.flipkart.com/search?q=snowboarding+gear",
        "selector_type": "class",
        "selector_value": "slAVV4"
    },
    "ski_equipment": {
        "url": "https://www.flipkart.com/search?q=ski+equipment",
        "selector_type": "class",
        "selector_value": "slAVV4"
    },
    "sleds": {
        "url": "https://www.flipkart.com/search?q=sleds",
        "selector_type": "class",
        "selector_value": "slAVV4"
    },
    
    # Skincare & Health
    "moisturizers": {
        "url": "https://www.flipkart.com/search?q=moisturizers",
        "selector_type": "class",
        "selector_value": "slAVV4"
    },
    "lip_balms": {
        "url": "https://www.flipkart.com/search?q=lip+balms",
        "selector_type": "class",
        "selector_value": "slAVV4"
    },
    "hand_creams": {
        "url": "https://www.flipkart.com/search?q=hand+cream",
        "selector_type": "class",
        "selector_value": "slAVV4"
    },
    "cold_and_flu_medicines": {
        "url": "https://www.flipkart.com/search?q=cold+and+flu+medicines",
        "selector_type": "class",
        "selector_value": "slAVV4"
    },
    
    # Kitchen & Food
    "electric_kettles": {
        "url": "https://www.flipkart.com/search?q=electric+kettles",
        "selector_type": "class",
        "selector_value": "slAVV4"
    },
    
    # Miscellaneous
    "warm_bedsheets": {
        "url": "https://www.flipkart.com/search?q=warm+bedsheets",
        "selector_type": "class",
        "selector_value": "slAVV4"
    },
    "thermal_cups": {
        "url": "https://www.flipkart.com/search?q=thermal+cups",
        "selector_type": "class",
        "selector_value": "slAVV4"
    }
}

# fully working 

# async def scrape_flipkart_category(category_name, category_info, max_items=10):
#     url = category_info["url"]
#     selector_type = category_info["selector_type"]
#     selector_value = category_info["selector_value"]

#     all_items = []

#     async with async_playwright() as p:
#         browser = await p.chromium.launch(headless=False)
#         page = await browser.new_page()
#         await page.goto(url, timeout=60000)

#         print("⏳ Waiting 10 seconds after initial load...")
#         await asyncio.sleep(10)

#         print("🔁 Refreshing the page to ensure full content load...")
#         await page.reload()
#         await asyncio.sleep(5)  # Buffer after refresh

#         # Determine selector for product cards
#         selector = f"div[data-id^='{selector_value}']" if selector_type == "data-id" else f"div.{selector_value}"
#         await page.wait_for_selector(selector, timeout=15000)
#         product_cards = await page.query_selector_all(selector)

#         print(f"\n🔍 Found {len(product_cards)} products in '{category_name}'")

#         count = 0
#         for card in product_cards:
#             if count >= max_items:
#                 break

#             try:
#                 # Try getting title from anchor tag's title attribute
#                 title = "N/A"
#                 product_url = "N/A"

#                 a_tags = await card.query_selector_all("a[href]")
#                 for a in a_tags:
#                     maybe_title = await a.get_attribute("title")
#                     maybe_href = await a.get_attribute("href")

#                     if maybe_title:
#                         title = maybe_title
#                     if maybe_href:
#                         product_url = "https://www.flipkart.com" + maybe_href if not maybe_href.startswith("http") else maybe_href

#                     if title != "N/A" and product_url != "N/A":
#                         break

#                 # If title not found in anchor, fallback to div with class 'KzDlHZ'
#                 if title == "N/A":
#                     title_div = await card.query_selector("div.KzDlHZ")
#                     if title_div:
#                         title = await title_div.inner_text()

#                 # If product_url still "N/A", fallback to first anchor href
#                 if product_url == "N/A":
#                     a_tag = await card.query_selector("a[href]")
#                     if a_tag:
#                         href = await a_tag.get_attribute("href")
#                         if href:
#                             product_url = "https://www.flipkart.com" + href if not href.startswith("http") else href

#                 img_tag = await card.query_selector("img")
#                 image_link = await img_tag.get_attribute("src") if img_tag else "N/A"

#                 all_divs = await card.query_selector_all("div")
#                 price = "N/A"
#                 discount = "N/A"

#                 for div in all_divs:
#                     try:
#                         text = await div.inner_text()

#                         if price == "N/A" and "₹" in text:
#                             match = re.search(r"₹[\d,]+", text)
#                             if match:
#                                 price = match.group(0)

#                         if discount == "N/A" and "%" in text:
#                             match = re.search(r"(\d+)%", text)
#                             if match:
#                                 full = match.group(1)
#                                 discount = full[-2:] if len(full) >= 2 else full
#                     except:
#                         continue

#                 print(f"✔ {title} | {price} | ⬇{discount}%")

#                 all_items.append({
#                     "title": title,
#                     "price": price,
#                     "discount": discount,
#                     "product_url": product_url,
#                     "image_link": image_link,
#                     "timestamp": datetime.utcnow().isoformat(),
#                     "source": "flipkart",
#                     "category": category_name
#                 })

#                 count += 1

#             except Exception as e:
#                 print(f"⚠️ Error processing product: {e}")
#                 continue

#         await browser.close()

#         filename = f"{category_name}.json"
#         with open(filename, "w", encoding="utf-8") as f:
#             json.dump(all_items, f, indent=4, ensure_ascii=False)

#         print(f"\n✅ Saved {len(all_items)} items to {filename}")
#         return all_items

# async def scrape_flipkart_category(category_name, category_info, max_items=10):
#     url = category_info["url"]
#     selector_type = category_info["selector_type"]
#     selector_value = category_info["selector_value"]

#     all_items = []

#     async with async_playwright() as p:
#         browser = await p.chromium.launch(headless=False)
#         context = await browser.new_context()
#         page = await context.new_page()
#         await page.goto(url, timeout=60000)

#         print("⏳ Waiting 10 seconds after initial load...")
#         await asyncio.sleep(10)

#         print("🔁 Refreshing the page to ensure full content load...")
#         await page.reload()
#         await asyncio.sleep(5)

#         selector = f"div[data-id^='{selector_value}']" if selector_type == "data-id" else f"div.{selector_value}"
#         await page.wait_for_selector(selector, timeout=15000)
#         product_cards = await page.query_selector_all(selector)

#         print(f"\n🔍 Found {len(product_cards)} products in '{category_name}'")

#         count = 0
#         for card in product_cards:
#             if count >= max_items:
#                 break

#             try:
#                 title = "N/A"
#                 product_url = "N/A"

#                 a_tags = await card.query_selector_all("a[href]")
#                 for a in a_tags:
#                     maybe_title = await a.get_attribute("title")
#                     maybe_href = await a.get_attribute("href")

#                     if maybe_title:
#                         title = maybe_title
#                     if maybe_href:
#                         product_url = "https://www.flipkart.com" + maybe_href if not maybe_href.startswith("http") else maybe_href

#                     if title != "N/A" and product_url != "N/A":
#                         break

#                 if title == "N/A":
#                     title_div = await card.query_selector("div.KzDlHZ")
#                     if title_div:
#                         title = await title_div.inner_text()

#                 if product_url == "N/A":
#                     a_tag = await card.query_selector("a[href]")
#                     if a_tag:
#                         href = await a_tag.get_attribute("href")
#                         if href:
#                             product_url = "https://www.flipkart.com" + href if not href.startswith("http") else href

#                 img_tag = await card.query_selector("img")
#                 image_link = await img_tag.get_attribute("src") if img_tag else "N/A"

#                 all_divs = await card.query_selector_all("div")
#                 price = "N/A"
#                 discount = "N/A"

#                 for div in all_divs:
#                     try:
#                         text = await div.inner_text()

#                         if price == "N/A" and "₹" in text:
#                             match = re.search(r"₹[\d,]+", text)
#                             if match:
#                                 price = match.group(0)

#                         if discount == "N/A" and "%" in text:
#                             match = re.search(r"(\d+)%", text)
#                             if match:
#                                 full = match.group(1)
#                                 discount = full[-2:] if len(full) >= 2 else full
#                     except:
#                         continue

#                 # 🆕 Get Description from product page
#                 description = "N/A"
#                 try:
#                     detail_page = await context.new_page()
#                     await detail_page.goto(product_url, timeout=20000)
#                     await detail_page.wait_for_selector("div.Xbd0Sd", timeout=20000)
#                     desc_element = await detail_page.query_selector("div.Xbd0Sd")
#                     if desc_element:
#                         description = await desc_element.inner_text()
#                     await detail_page.close()
#                 except Exception as e:
#                     print(f"⚠️ Could not fetch description for '{title}': {e}")

#                 print(f"✔ {title} | {price} | ⬇{discount}% | 📝 Description fetched")

#                 all_items.append({
#                     "title": title,
#                     "price": price,
#                     "discount": discount,
#                     "product_url": product_url,
#                     "image_link": image_link,
#                     "description": description,
#                     "timestamp": datetime.utcnow().isoformat(),
#                     "source": "flipkart",
#                     "category": category_name
#                 })

#                 count += 1

#             except Exception as e:
#                 print(f"⚠️ Error processing product: {e}")
#                 continue

#         await browser.close()

#         filename = f"new_{category_name}.json"
#         with open(filename, "w", encoding="utf-8") as f:
#             json.dump(all_items, f, indent=4, ensure_ascii=False)

#         print(f"\n✅ Saved {len(all_items)} items to {filename}")
#         return all_items


# async def main():
#     max_items = 15
#     delay_between_requests = 10  # seconds

#     for category_name, category_info in categories.items():
#         try:
#             await scrape_flipkart_category(category_name, category_info, max_items=max_items)
#         except Exception as e:
#             print(f"❌ Failed to scrape {category_name}: {e}")
#         print(f"⏳ Waiting for {delay_between_requests} seconds before next category...\n")
#         await asyncio.sleep(delay_between_requests)

# if __name__ == "__main__":
#     asyncio.run(main())
    


# full working (updated)

# import asyncio
# from playwright.async_api import async_playwright
# from datetime import datetime
# import json
# import re
# import os

# seasonal_categories = {
    # "summer":{
    #     "tshirts": {"url": "https://www.flipkart.com/search?q=tshirts", "selector_type": "data-id", "selector_value": "TSH"},
    #     "shorts": {"url": "https://www.flipkart.com/search?q=shorts+men+women", "selector_type": "data-id", "selector_value": "SRT"},
    #     "cotton_kurtas": {"url": "https://www.flipkart.com/search?q=cotton+kurtas", "selector_type": "data-id", "selector_value": "KTA"},
    #     "cooler_bags": {"url": "https://www.flipkart.com/search?q=cooler+bags", "selector_type": "class", "selector_value": "slAVV4"},
    #     "sunglasses": {"url": "https://www.flipkart.com/search?q=sunglasses", "selector_type": "data-id", "selector_value": "SGL"},
    #     "flip_flops": {"url": "https://www.flipkart.com/search?q=flip+flops", "selector_type": "data-id", "selector_value": "SFF"},
    #     "air_conditioners": {"url": "https://www.flipkart.com/search?q=air+conditioners", "selector_type": "class", "selector_value": "tUxRFH"},
    #     "air_coolers": {"url": "https://www.flipkart.com/search?q=air+coolers", "selector_type": "class", "selector_value": "slAVV4"},
    #     "usb_fans": {"url": "https://www.flipkart.com/search?q=mini+usb+fans", "selector_type": "class", "selector_value": "slAVV4"},
    #     "sunscreen": {"url": "https://www.flipkart.com/search?q=sunscreen", "selector_type": "class", "selector_value": "slAVV4"},
    #     "face_mist": {"url": "https://www.flipkart.com/search?q=face+mist", "selector_type": "class", "selector_value": "slAVV4"},
    #     "moisturizers": {"url": "https://www.flipkart.com/search?q=non+greasy+moisturizer", "selector_type": "class", "selector_value": "slAVV4"},
    #     "cooling_bedsheets": {"url": "https://www.flipkart.com/search?q=cooling+bedsheets", "selector_type": "class", "selector_value": "slAVV4"},
    #     "cotton_curtains": {"url": "https://www.flipkart.com/search?q=cotton+curtains", "selector_type": "class", "selector_value": "slAVV4"},
    #     "water_bottles": {"url": "https://www.flipkart.com/search?q=insulated+water+bottle", "selector_type": "class", "selector_value": "slAVV4"},
    #     "baby_clothes": {"url": "https://www.flipkart.com/search?q=summer+baby+clothes", "selector_type": "data-id", "selector_value": "KPB"},
    #     "mini_fans": {"url": "https://www.flipkart.com/search?q=portable+mini+fans", "selector_type": "class", "selector_value": "slAVV4"}
    # },
#     "electronics":{
#         "laptop":{"url":"https://www.flipkart.com/search?q=laptops", "selector_type": "class", "selector_value": "tUxRFH"}
#     }
# }

# async def scrape_flipkart_category(category_name, category_info, max_items=10,folder="."):
#     url = category_info["url"]
#     selector_type = category_info["selector_type"]
#     selector_value = category_info["selector_value"]

#     all_items = []

#     async with async_playwright() as p:
#         browser = await p.chromium.launch(headless=False)
#         context = await browser.new_context()
#         page = await context.new_page()
#         await page.goto(url, timeout=60000)

#         print("⏳ Waiting 10 seconds after initial load...")
#         await asyncio.sleep(10)

#         print("🔁 Refreshing the page to ensure full content load...")
#         await page.reload()
#         await asyncio.sleep(5)

#         selector = f"div[data-id^='{selector_value}']" if selector_type == "data-id" else f"div.{selector_value}"
#         await page.wait_for_selector(selector, timeout=15000)
#         product_cards = await page.query_selector_all(selector)

#         print(f"\n🔍 Found {len(product_cards)} products in '{category_name}'")

#         count = 0
#         for card in product_cards:
#             if count >= max_items:
#                 break

#             try:
#                 title = "N/A"
#                 product_url = "N/A"

#                 # Try to get title and product URL
#                 a_tags = await card.query_selector_all("a[href]")
#                 for a in a_tags:
#                     maybe_title = await a.get_attribute("title")
#                     maybe_href = await a.get_attribute("href")

#                     if maybe_title:
#                         title = maybe_title
#                     if maybe_href:
#                         product_url = "https://www.flipkart.com" + maybe_href if not maybe_href.startswith("http") else maybe_href

#                     if title != "N/A" and product_url != "N/A":
#                         break

#                 if title == "N/A":
#                     title_div = await card.query_selector("div.KzDlHZ")
#                     if title_div:
#                         title = await title_div.inner_text()

#                 if product_url == "N/A":
#                     a_tag = await card.query_selector("a[href]")
#                     if a_tag:
#                         href = await a_tag.get_attribute("href")
#                         if href:
#                             product_url = "https://www.flipkart.com" + href if not href.startswith("http") else href

#                 img_tag = await card.query_selector("img")
#                 image_link = await img_tag.get_attribute("src") if img_tag else "N/A"

#                 all_divs = await card.query_selector_all("div")
#                 price = "N/A"
#                 discount = "N/A"

#                 for div in all_divs:
#                     try:
#                         text = await div.inner_text()

#                         if price == "N/A" and "₹" in text:
#                             match = re.search(r"₹[\d,]+", text)
#                             if match:
#                                 price = match.group(0)

#                         if discount == "N/A" and "%" in text:
#                             match = re.search(r"(\d+)%", text)
#                             if match:
#                                 full = match.group(1)
#                                 discount = full[-2:] if len(full) >= 2 else full
#                     except:
#                         continue

#                 # 🆕 Fetch description from product page or fallback to title

#                 description = title  # Default fallback
#                 rating = "3"
#                 detail_page = None
#                 try:
#                     detail_page = await context.new_page()
#                     await detail_page.goto(product_url, timeout=20000)

#                     # Description
#                     try:
#                         await detail_page.wait_for_selector("div.Xbd0Sd", timeout=3000)
#                         desc_element = await detail_page.query_selector("div.Xbd0Sd")
#                         if desc_element:
#                             description = await desc_element.inner_text()
#                             description = re.sub(r"^Description\s*\n*", "", description).strip()
#                     except:
#                         print(f"Title is taken as Description for product {title}!!")
                
#                     # Rating
#                     try:
#                         rating_element = await detail_page.query_selector("div[class^='XQDdHH']")
#                         if rating_element:
#                             rating = await rating_element.inner_text()
#                     except:
#                             print(f"No rating found for product {title}!!")

#                 except Exception as e:
#                     print(f"❗ Error in fetching description or rating for {title}: {e}")

#                 finally:
#                     if detail_page:
#                         await detail_page.close()

#                 print(f"✔ {title} | {price} | ⬇{discount}% | ⭐ {rating} | 📝 Description handled")

#                 all_items.append({
#                     "title": title,
#                     "price": price,
#                     "discount": discount,
#                     "product_url": product_url,
#                     "image_link": image_link,
#                     "description": description,
#                     "rating": rating,
#                     "source": "flipkart",
#                     "category": category_name
#                 })

#                 count += 1

#             except Exception as e:
#                 print(f"⚠️ Error processing product: {e}")
#                 continue

#         await browser.close()


#         filename = os.path.join(folder, f"{category_name}.json")
#         with open(filename, "w", encoding="utf-8") as f:
#             json.dump(all_items, f, indent=4, ensure_ascii=False)

#         print(f"\n✅ Saved {len(all_items)} items to {filename}")
#         return all_items



# async def main():
#     max_items = 20
#     delay_between_requests = 10  # seconds

#     for season, categories in seasonal_categories.items():
#         # Create folder for the season if it doesn't exist
#         os.makedirs(season, exist_ok=True)

#         for category_name, category_info in categories.items():
#             try:
#                 await scrape_flipkart_category(category_name, category_info, max_items=max_items, folder=season)
#             except Exception as e:
#                 print(f"❌ Failed to scrape {category_name}: {e}")
#             print(f"⏳ Waiting for {delay_between_requests} seconds before next category...\n")
#             await asyncio.sleep(delay_between_requests)


# if __name__ == "__main__":
#     asyncio.run(main())



# Totally full final working 

import asyncio
from playwright.async_api import async_playwright
import json
import re
import os

# seasonal_categories = {
#     "evergreen_categories" : {
#         "mobiles": {"url": "https://www.flipkart.com/search?q=mobiles","selector_type": "class","selector_value": "tUxRFH"},
#         "laptops": {"url": "https://www.flipkart.com/search?q=laptops","selector_type": "class","selector_value": "tUxRFH"},
#         "earbuds": {"url": "https://www.flipkart.com/search?q=earbuds","selector_type": "class","selector_value": "slAVV4"},
#         "smartwatches": {"url": "https://www.flipkart.com/search?q=smartwatches","selector_type": "data-id","selector_value": "SMW"},
#         "jeans": {"url": "https://www.flipkart.com/search?q=jeans","selector_type": "data-id","selector_value": "JEA"},
#         "casual_shoes": {"url": "https://www.flipkart.com/search?q=casual+shoes","selector_type": "data-id","selector_value": "SHO"},
#         "kitchen_appliances": {"url": "https://www.flipkart.com/search?q=kitchen+appliances","selector_type": "class","selector_value": "slAVV4"},
#         "face_wash": {"url": "https://www.flipkart.com/search?q=face+wash","selector_type": "class","selector_value": "slAVV4"},
#         "bedsheets": {"url": "https://www.flipkart.com/search?q=bedsheets","selector_type": "class","selector_value": "slAVV4"},
#         "headphones": {"url": "https://www.flipkart.com/search?q=headphones","selector_type": "class","selector_value": "slAVV4"},
#         "powerbanks": {"url": "https://www.flipkart.com/search?q=powerbanks","selector_type": "class","selector_value": "slAVV4"},
#         "Chargers & Cables": {"url": "https://www.flipkart.com/search?q=Chargers&Cables","selector_type": "class","selector_value": "slAVV4"}
#     },
#     "summer_categories":{
#         "tshirts": {"url": "https://www.flipkart.com/search?q=tshirts", "selector_type": "data-id", "selector_value": "TSH"},
#         "shorts": {"url": "https://www.flipkart.com/search?q=shorts+men+women", "selector_type": "data-id", "selector_value": "SRT"},
#         "cotton_kurtas": {"url": "https://www.flipkart.com/search?q=cotton+kurtas", "selector_type": "data-id", "selector_value": "KTA"},
#         "cooler_bags": {"url": "https://www.flipkart.com/search?q=cooler+bags", "selector_type": "class", "selector_value": "slAVV4"},
#         "sunglasses": {"url": "https://www.flipkart.com/search?q=sunglasses", "selector_type": "data-id", "selector_value": "SGL"},
#         "flip_flops": {"url": "https://www.flipkart.com/search?q=flip+flops", "selector_type": "data-id", "selector_value": "SFF"},
#         "air_conditioners": {"url": "https://www.flipkart.com/search?q=air+conditioners", "selector_type": "class", "selector_value": "tUxRFH"},
#         "air_coolers": {"url": "https://www.flipkart.com/search?q=air+coolers", "selector_type": "class", "selector_value": "slAVV4"},
#         "usb_fans": {"url": "https://www.flipkart.com/search?q=mini+usb+fans", "selector_type": "class", "selector_value": "slAVV4"},
#         "sunscreen": {"url": "https://www.flipkart.com/search?q=sunscreen", "selector_type": "class", "selector_value": "slAVV4"},
#         "face_mist": {"url": "https://www.flipkart.com/search?q=face+mist", "selector_type": "class", "selector_value": "slAVV4"},
#         "moisturizers": {"url": "https://www.flipkart.com/search?q=non+greasy+moisturizer", "selector_type": "class", "selector_value": "slAVV4"},
#         "cooling_bedsheets": {"url": "https://www.flipkart.com/search?q=cooling+bedsheets", "selector_type": "class", "selector_value": "slAVV4"},
#         "cotton_curtains": {"url": "https://www.flipkart.com/search?q=cotton+curtains", "selector_type": "class", "selector_value": "slAVV4"},
#         "water_bottles": {"url": "https://www.flipkart.com/search?q=insulated+water+bottle", "selector_type": "class", "selector_value": "slAVV4"},
#         "baby_clothes": {"url": "https://www.flipkart.com/search?q=summer+baby+clothes", "selector_type": "data-id", "selector_value": "KPB"},
#         "mini_fans": {"url": "https://www.flipkart.com/search?q=portable+mini+fans", "selector_type": "class", "selector_value": "slAVV4"}
#     }
# }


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

async def scrape_flipkart_category(category_name, category_info, max_items=10, folder="."): # max_items are taken 10 as default.
    url = category_info["url"]
    selector_type = category_info["selector_type"]
    selector_value = category_info["selector_value"]

    all_items = []

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context()
        page = await context.new_page()
        await page.goto(url, timeout=60000)

        print("⏳ Waiting 10 seconds after initial load...")
        await asyncio.sleep(10)

        print("🔁 Refreshing the page to ensure full content load...")
        await page.reload()
        await asyncio.sleep(5)

        selector = f"div[data-id^='{selector_value}']" if selector_type == "data-id" else f"div.{selector_value}"
        await page.wait_for_selector(selector, timeout=15000)
        product_cards = await page.query_selector_all(selector)

        print(f"\n🔍 Found {len(product_cards)} products in '{category_name}'")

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

                    # ⭐ Extract rating
                    try:
                        rating_element = await detail_page.query_selector("div[class^='MKiFS6']")
                        if rating_element:
                            rating = await rating_element.inner_text()
                    except:
                        print(f"No rating found for {title}!!")

                except Exception as e:
                    print(f"⚠️ Error in fetching details for {title}: {e}")
                finally:
                    if detail_page:
                        await detail_page.close()

                print(f"✔ {title} | {price} | ⬇{discount}% | ⭐ {rating} | 📝 Description handled")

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
        
        filename = os.path.join(folder, f"{category_name}.json")

        # ✅ Ensure folder exists
        os.makedirs(folder, exist_ok=True)

        # 1️⃣ Load existing data if file exists
        existing_items = []
        if os.path.exists(filename):
            with open(filename, "r", encoding="utf-8") as f:
                try:
                    existing_items = json.load(f)
                except json.JSONDecodeError:
                    existing_items = []

        # 2️⃣ Build set of existing product URLs
        existing_urls = {item["product_url"] for item in existing_items if "product_url" in item}

        # 3️⃣ Append only NEW products
        new_items = []
        for item in all_items:
            if item["product_url"] not in existing_urls:
                new_items.append(item)

        # 4️⃣ Merge old + new
        merged_items = existing_items + new_items

        # 5️⃣ Save back
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(merged_items, f, indent=4, ensure_ascii=False)

        print(
            f"\n✅ {category_name}: "
            f"{len(new_items)} new items added | "
            f"Total items now: {len(merged_items)}"
        )

        return all_items

async def main():
    max_items = 20
    delay_between_category = 10  # seconds
    
    for season, categories in seasonal_categories.items():
        os.makedirs(season, exist_ok=True)
        for category_name, category_info in categories.items():
            try:
                await scrape_flipkart_category(category_name, category_info, max_items=max_items, folder=season)
            except Exception as e:
                print(f"❌Failed to scrape {category_name}: {e}")

            # Taking some delay in between category to ensure seamless effect.
            print(f"⏳Waiting for {delay_between_category} seconds before next category...\n")
            await asyncio.sleep(delay_between_category)

if __name__ == "__main__":
    asyncio.run(main())

