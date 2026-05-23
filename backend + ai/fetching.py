

# import asyncio
# from playwright.async_api import async_playwright
# from datetime import datetime
# import json

# async def scrape_category(category_name, category_url, max_items=10):
#     all_items = []

#     async with async_playwright() as p:
#         browser = await p.chromium.launch(headless=False)  # Change to True for headless mode
#         page = await browser.new_page()
#         await page.set_extra_http_headers({
#             "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
#         })

#         print(f"Navigating to Flipkart category: {category_name} ...")
#         await page.goto(category_url, timeout=60000)

#         print("Waiting for product containers: div.tUxRFH")
#         try:
#             await page.wait_for_selector("div.tUxRFH", timeout=15000)
#         except Exception as e:
#             print(f"Page load or selector wait failed: {e}")
#             await browser.close()
#             return []

#         product_elements = await page.query_selector_all("div.tUxRFH")

#         count = 0
#         for element in product_elements:
#             if count >= max_items:
#                 break
#             try:
#                 a_tag = await element.query_selector('a[href]')
#                 if not a_tag:
#                     print("❌ No <a> tag with href found inside tUxRFH div.")
#                     continue

#                 link = await a_tag.get_attribute('href')
#                 if not link.startswith('http'):
#                     link = 'https://www.flipkart.com' + link

#                 title = await element.inner_text()

#                 parent = await element.evaluate_handle("el => el.parentElement")
#                 image_link = None
#                 if parent:
#                     image_div = await parent.query_selector('div._4WELSP')
#                     if image_div:
#                         img_tag = await image_div.query_selector('img')
#                         if img_tag:
#                             image_link = await img_tag.get_attribute('src')

#                 price_element = await element.query_selector("div._30jeq3")
#                 if not price_element and parent:
#                     price_element = await parent.query_selector("div._30jeq3")

#                 price = await price_element.inner_text() if price_element else "N/A"

#                 print(f"✔ Found product: {title.strip()} | Price: {price.strip()} | Link: {link} | Image: {image_link}")

#                 all_items.append({
#                     "title": title.strip(),
#                     "price": price.strip(),
#                     "link": link.strip(),
#                     "image_link": image_link,
#                     "timestamp": datetime.utcnow().isoformat(),
#                     "source": "flipkart",
#                     "category": category_name
#                 })

#                 count += 1

#             except Exception as e:
#                 print(f"⚠️ Exception during product extraction: {e}")
#                 continue

#         await browser.close()

#     # Save to JSON
#     filename = f"{category_name}_data.json"
#     with open(filename, "w", encoding='utf-8') as f:
#         json.dump(all_items, f, indent=4, ensure_ascii=False)

#     print(f"\n✅ Scraped {len(all_items)} products for category '{category_name}' and saved to {filename}")
#     return all_items

# async def main():
#     summer_category_urls = {
#         "air_conditioners": "https://www.flipkart.com/search?q=air+conditioners"
#     }


#     max_items_per_category = 15  # Adjust as needed

#     # Loop through categories and scrape each
#     for category, url in summer_category_urls.items():
#         await scrape_category(category, url, max_items=max_items_per_category)

# if __name__ == "__main__":
#     asyncio.run(main())


# import asyncio
# from playwright.async_api import async_playwright
# from datetime import datetime
# import json

# async def scrape_category(category_name, category_url, max_items=10):
#     all_items = []

#     async with async_playwright() as p:
#         browser = await p.chromium.launch(headless=False)  # Set to True for headless
#         page = await browser.new_page()
#         await page.set_extra_http_headers({
#             "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
#         })

#         print(f"\n🔗 Navigating to Flipkart category: {category_name} ...")
#         await page.goto(category_url, timeout=60000)

#         product_selectors = ["div.tUxRFH", "div.gqcSqV.YGE0gZ"]
#         product_elements = []

#         for selector in product_selectors:
#             try:
#                 print(f"🔍 Trying selector: {selector}")
#                 await page.wait_for_selector(selector, timeout=10000)
#                 product_elements = await page.query_selector_all(selector)
#                 if product_elements:
#                     print(f"✅ Found {len(product_elements)} elements using selector: {selector}")
#                     break
#             except Exception as e:
#                 print(f"❌ Selector {selector} failed or not found: {e}")

#         if not product_elements:
#             print(f"⚠️ No product containers found for category '{category_name}'. Skipping...")
#             await browser.close()
#             return []

#         count = 0
#         for element in product_elements:
#             if count >= max_items:
#                 break
#             try:
#                 a_tag = await element.query_selector('a[href]')
#                 if not a_tag:
#                     print("❌ No <a> tag with href found inside product container.")
#                     continue

#                 link = await a_tag.get_attribute('href')
#                 if not link.startswith('http'):
#                     link = 'https://www.flipkart.com' + link

#                 title = await element.inner_text()

#                 parent = await element.evaluate_handle("el => el.parentElement")
#                 image_link = None
#                 if parent:
#                     image_div = await parent.query_selector('div._4WELSP')
#                     if image_div:
#                         img_tag = await image_div.query_selector('img')
#                         if img_tag:
#                             image_link = await img_tag.get_attribute('src')

#                 price_element = await element.query_selector("div._30jeq3")
#                 if not price_element and parent:
#                     price_element = await parent.query_selector("div._30jeq3")

#                 price = await price_element.inner_text() if price_element else "N/A"

#                 print(f"✔ Found: {title.strip()} | Price: {price.strip()} | Link: {link} | Image: {image_link}")

#                 all_items.append({
#                     "title": title.strip(),
#                     "price": price.strip(),
#                     "link": link.strip(),
#                     "image_link": image_link,
#                     "timestamp": datetime.utcnow().isoformat(),
#                     "source": "flipkart",
#                     "category": category_name
#                 })

#                 count += 1

#             except Exception as e:
#                 print(f"⚠️ Exception during product extraction: {e}")
#                 continue

#         await browser.close()

#     # Save to JSON
#     filename = f"{category_name}_data.json"
#     with open(filename, "w", encoding='utf-8') as f:
#         json.dump(all_items, f, indent=4, ensure_ascii=False)

#     print(f"\n✅ Scraped {len(all_items)} products for category '{category_name}' and saved to {filename}")
#     return all_items


# async def main():
#     summer_category_urls = {
#         "tshirts": "https://www.flipkart.com/search?q=tshirts",
#         "shorts": "https://www.flipkart.com/search?q=shorts+men+women",
#         "cotton_kurtas": "https://www.flipkart.com/search?q=cotton+kurtas",
#         "sunglasses": "https://www.flipkart.com/search?q=sunglasses",
#         "flip_flops": "https://www.flipkart.com/search?q=flip+flops",
#         "sun_hats": "https://www.flipkart.com/search?q=sun+hats",
#         "crocs": "https://www.flipkart.com/search?q=crocs",

#         "air_conditioners": "https://www.flipkart.com/search?q=air+conditioners",
#         "air_coolers": "https://www.flipkart.com/search?q=air+coolers",
#         "fans": "https://www.flipkart.com/search?q=portable+fans",
#         "usb_fans": "https://www.flipkart.com/search?q=mini+usb+fans",

#         "sunscreen": "https://www.flipkart.com/search?q=sunscreen",
#         "face_mist": "https://www.flipkart.com/search?q=face+mist",
#         "moisturizers": "https://www.flipkart.com/search?q=non+greasy+moisturizer",

#         "cooling_bedsheets": "https://www.flipkart.com/search?q=cooling+bedsheets",
#         "cotton_curtains": "https://www.flipkart.com/search?q=cotton+curtains",

#         "water_bottles": "https://www.flipkart.com/search?q=insulated+water+bottle",
#         "cooler_bags": "https://www.flipkart.com/search?q=cooler+bags",

#         "cold_juice_bottles": "https://www.flipkart.com/search?q=cold+press+juice",

#         "baby_clothes": "https://www.flipkart.com/search?q=summer+baby+clothes",
#         "mini_fans": "https://www.flipkart.com/search?q=portable+mini+fans",

#         "summer_fashion_combos": "https://www.flipkart.com/search?q=summer+fashion+combo",
#         "vacation_kits": "https://www.flipkart.com/search?q=vacation+travel+kit",
#         "cooling_skin_care_bundles": "https://www.flipkart.com/search?q=cooling+skin+care+bundle",
#     }

#     max_items_per_category = 15  # You can increase or decrease this

#     for category, url in summer_category_urls.items():
#         await scrape_category(category, url, max_items=max_items_per_category)


# if __name__ == "__main__":
#     asyncio.run(main())


# import asyncio
# from playwright.async_api import async_playwright
# from datetime import datetime
# import json

# async def scrape_category(category_name, category_url, max_items=10):
#     all_items = []

#     async with async_playwright() as p:
#         browser = await p.chromium.launch(headless=False)  # Set headless=True to run in background
#         page = await browser.new_page()
#         await page.set_extra_http_headers({
#             "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
#         })

#         print(f"\n🔗 Navigating to Flipkart category: {category_name} ...")
#         await page.goto(category_url, timeout=60000)

#         try:
#             await page.wait_for_selector("div.gqcSqV.YGE0gZ", timeout=15000)
#             product_elements = await page.query_selector_all("div.gqcSqV.YGE0gZ")
#             print(f"✅ Found {len(product_elements)} product containers for {category_name}")
#         except Exception as e:
#             print(f"❌ Could not find products for {category_name}: {e}")
#             await browser.close()
#             return []

#         count = 0
#         for element in product_elements:
#             if count >= max_items:
#                 break
#             try:
#                 a_tag = await element.query_selector('a[href]')
#                 if not a_tag:
#                     continue

#                 link = await a_tag.get_attribute('href')
#                 if link and not link.startswith("http"):
#                     link = 'https://www.flipkart.com' + link

#                 title = await element.inner_text()

#                 parent = await element.evaluate_handle("el => el.parentElement")
#                 image_link = None
#                 if parent:
#                     image_div = await parent.query_selector('div._4WELSP')
#                     if image_div:
#                         img_tag = await image_div.query_selector('img')
#                         if img_tag:
#                             image_link = await img_tag.get_attribute('src')

#                 price_element = await element.query_selector("div._30jeq3")
#                 if not price_element and parent:
#                     price_element = await parent.query_selector("div._30jeq3")

#                 price = await price_element.inner_text() if price_element else "N/A"

#                 print(f"✔ {title.strip()} | ₹{price.strip()}")

#                 all_items.append({
#                     "title": title.strip(),
#                     "price": price.strip(),
#                     "link": link.strip(),
#                     "image_link": image_link,
#                     "timestamp": datetime.utcnow().isoformat(),
#                     "source": "flipkart",
#                     "category": category_name
#                 })

#                 count += 1

#             except Exception as e:
#                 print(f"⚠️ Skipping item due to error: {e}")
#                 continue

#         await browser.close()

#     # Save to JSON
#     filename = f"{category_name}_data.json"
#     with open(filename, "w", encoding='utf-8') as f:
#         json.dump(all_items, f, indent=4, ensure_ascii=False)

#     print(f"\n✅ Scraped {len(all_items)} products for '{category_name}' and saved to {filename}")
#     return all_items


# async def main():
#     summer_category_urls = {
#         "tshirts": "https://www.flipkart.com/search?q=tshirts"
#     }

#     max_items_per_category = 15

#     for category, url in summer_category_urls.items():
#         await scrape_category(category, url, max_items=max_items_per_category)


# if __name__ == "__main__":
#     asyncio.run(main())


# "shorts": "https://www.flipkart.com/search?q=shorts+men+women",
#         "cotton_kurtas": "https://www.flipkart.com/search?q=cotton+kurtas",
#         "sunglasses": "https://www.flipkart.com/search?q=sunglasses",
#         "flip_flops": "https://www.flipkart.com/search?q=flip+flops",
#         "air_conditioners": "https://www.flipkart.com/search?q=air+conditioners",
#         "air_coolers": "https://www.flipkart.com/search?q=air+coolers",
#         "usb_fans": "https://www.flipkart.com/search?q=mini+usb+fans",
#         "sunscreen": "https://www.flipkart.com/search?q=sunscreen",
#         "face_mist": "https://www.flipkart.com/search?q=face+mist",
#         "moisturizers": "https://www.flipkart.com/search?q=non+greasy+moisturizer",
#         "cooling_bedsheets": "https://www.flipkart.com/search?q=cooling+bedsheets",
#         "cotton_curtains": "https://www.flipkart.com/search?q=cotton+curtains",
#         "water_bottles": "https://www.flipkart.com/search?q=insulated+water+bottle",
#         "cooler_bags": "https://www.flipkart.com/search?q=cooler+bags",
#         "cold_juice_bottles": "https://www.flipkart.com/search?q=cold+press+juice",
#         "baby_clothes": "https://www.flipkart.com/search?q=summer+baby+clothes",
#         "mini_fans": "https://www.flipkart.com/search?q=portable+mini+fans",
#         "summer_fashion_combos": "https://www.flipkart.com/search?q=summer+fashion+combo",
#         "vacation_kits": "https://www.flipkart.com/search?q=vacation+travel+kit",
#         "cooling_skin_care_bundles": "https://www.flipkart.com/search?q=cooling+skin+care+bundle",






# import asyncio
# from playwright.async_api import async_playwright
# from datetime import datetime
# import json

# async def scrape_category(category_name, category_url, max_items=10):
#     all_items = []

#     async with async_playwright() as p:
#         browser = await p.chromium.launch(headless=False)
#         page = await browser.new_page()
#         await page.set_extra_http_headers({
#             "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
#         })

#         print(f"\n🔗 Navigating to Flipkart category: {category_name} ...")
#         await page.goto(category_url, timeout=60000)

#         try:
#             await page.wait_for_selector("div.gqcSqV.YGE0gZ", timeout=15000)
#             product_elements = await page.query_selector_all("div.gqcSqV.YGE0gZ")
#             print(f"✅ Found {len(product_elements)} product containers for {category_name}")
#         except Exception as e:
#             print(f"❌ Could not find products for {category_name}: {e}")
#             await browser.close()
#             return []

#         count = 0
#         for element in product_elements:
#             if count >= max_items:
#                 break
#             try:
#                 # Get link
#                 link_tag = await element.query_selector("a")
#                 link = await link_tag.get_attribute("href") if link_tag else None
#                 if link and not link.startswith("http"):
#                     link = "https://www.flipkart.com" + link

#                 # Get image
#                 image_tag = await element.query_selector("img")
#                 image_link = await image_tag.get_attribute("src") if image_tag else None

#                 # Get title
#                 title_tag = await element.query_selector("a > div > div:nth-child(2) > div")
#                 title = await title_tag.inner_text() if title_tag else "N/A"

#                 # Get price
#                 price_tag = await element.query_selector("div._30jeq3")
#                 price = await price_tag.inner_text() if price_tag else "N/A"

#                 print(f"✔ {title.strip()} | ₹{price.strip()}")

#                 all_items.append({
#                     "title": title.strip(),
#                     "price": price.strip(),
#                     "link": link.strip() if link else None,
#                     "image_link": image_link,
#                     "timestamp": datetime.utcnow().isoformat(),
#                     "source": "flipkart",
#                     "category": category_name
#                 })

#                 count += 1

#             except Exception as e:
#                 print(f"⚠️ Skipping item due to error: {e}")
#                 continue

#         await browser.close()

#     # Save to JSON
#     filename = f"{category_name}_data.json"
#     with open(filename, "w", encoding='utf-8') as f:
#         json.dump(all_items, f, indent=4, ensure_ascii=False)

#     print(f"\n✅ Scraped {len(all_items)} products for '{category_name}' and saved to {filename}")
#     return all_items


# async def main():
#     summer_category_urls = {
#         "tshirts": "https://www.flipkart.com/search?q=tshirts"
#     }

#     max_items_per_category = 15

#     for category, url in summer_category_urls.items():
#         await scrape_category(category, url, max_items=max_items_per_category)


# if __name__ == "__main__":
#     asyncio.run(main())



import asyncio
from playwright.async_api import async_playwright

async def extract_product_info(page, max_items=10):
    await page.wait_for_selector("a[title], img", timeout=15000)
    product_elements = await page.query_selector_all("div")  # Generic div container search

    products = []
    count = 0

    for element in product_elements:
        if count >= max_items:
            break

        try:
            # Get first anchor tag with title
            a_tag = await element.query_selector("a[title]")
            title = await a_tag.get_attribute("title") if a_tag else None

            # Get first image tag inside the same container
            img_tag = await element.query_selector("img")
            image_link = await img_tag.get_attribute("src") if img_tag else None

            # Add to list if valid
            if title and image_link:
                print(f"✔ {title.strip()} | Image: {image_link}")
                products.append({
                    "title": title.strip(),
                    "image": image_link.strip()
                })
                count += 1

        except Exception as e:
            print(f"⚠️ Error extracting product: {e}")
            continue

    return products


async def main():
    url = "https://www.flipkart.com/search?q=winter+jackets"
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()
        await page.goto(url, timeout=60000)

        results = await extract_product_info(page, max_items=10)
        print("\n✅ Final Results:")
        for r in results:
            print(r)

        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())
