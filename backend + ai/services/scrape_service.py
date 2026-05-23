# Scrape Flipkart for products based on a search query

import asyncio
import json
import re
from playwright.async_api import async_playwright
from config import SCRAPED_FILE


async def scrape_flipkart_query(query, category_name, selector_type, selector_value, max_items=30, folder="."):
    all_items = []

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context()
        page = await context.new_page()

        print("⏳Starting the url loading !!!!")
        await page.goto("https://www.flipkart.com", timeout=60000)
        await asyncio.sleep(2)
        print("⏳Completed the url loading after 2 second of sleep")

        try:
            close_button = await page.query_selector("button._2KpZ6l._2doB4z") #
            if close_button:
                print("Starting to close the close button!!!")
                await close_button.click()
                await asyncio.sleep(2)
                print("⏳Completed close button after 2 sec")
        except:
            pass

        # The above try-except block is to close the login popup if it appears

        try:
            search_box = await page.query_selector("input[name='q']")
            if search_box:
                print("Started the closing of login popup!!!!")
                await search_box.fill(query)
                await search_box.press("Enter")
                await page.wait_for_load_state("load")
                await asyncio.sleep(2)
                print("⏳Completed the login popup after 2 sec")
        except Exception as e:
            print(f"❌ Search error: {e}")
            await browser.close()
            return []

        print("⏳ Waiting 2 seconds after initial search...")
        await asyncio.sleep(2)
        print("⏳ Completed 2 seconds ")

        print("🔁 Refreshing the page to ensure full content load...")
        await page.reload()
        await asyncio.sleep(2)
        print("🔁 Completed Refreshing the page to ensure full content load...")

        selector = f"div[data-id^='{selector_value}']" if selector_type == "data-id" else f"div.{selector_value}"
        await page.wait_for_selector(selector, timeout=60000)
        product_cards = await page.query_selector_all(selector)

        print(f"\n🔍 Found {len(product_cards)} products for query: '{query}'")

        count = 0
        for card in product_cards:
            if count >= max_items:
                break

            try:
                title = "N/A"
                product_url = "N/A"

                # For title
                try:
                    a_tags = await card.query_selector_all("a[href]")

                    if len(a_tags) > 1:
                        target_a = a_tags[1]   # ✅ second anchor (actual title)
                    elif len(a_tags) == 1:
                        target_a = a_tags[0]   # fallback
                    else:
                        target_a = None

                    if target_a:
                        # ✅ title attribute (best)
                        title_attr = await target_a.get_attribute("title")
                        
                        if title_attr and title_attr.strip():
                            title = title_attr.strip()
                        else:
                            text = await target_a.inner_text()
                            if text and text.strip():
                                title = text.strip()

                        href = await target_a.get_attribute("href")
                        if href:
                            product_url = "https://www.flipkart.com" + href if not href.startswith("http") else href

                except:
                    pass


                # ✅ SECOND FALLBACK → div.RG5S1k (smart cleaning + join with comma)
                if title == "N/A":
                    try:
                        title_div = await card.query_selector("div.RG5S1k")
                        if title_div:
                            text = await title_div.inner_text()

                            if text and text.strip():
                                lines = [l.strip() for l in text.split("\n") if l.strip()]

                                clean_lines = []

                                for line in lines:
                                    # ❌ remove unwanted / already extracted info
                                    if (
                                        "Add to Compare" in line or
                                        "Ratings" in line or
                                        "Reviews" in line or
                                        "₹" in line or
                                        "%" in line or
                                        "Deal" in line
                                    ):
                                        continue

                                    clean_lines.append(line)

                                # ✅ join with comma
                                if clean_lines:
                                    title = ", ".join(clean_lines)

                    except:
                        pass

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

                description = title  

                # ✅ Additional discount extraction from specific class
                if discount == "N/A":
                    try:
                        discount_div = await card.query_selector("div.HQe8jr")
                        if discount_div:
                            text = await discount_div.inner_text()
                            match = re.search(r"(\d+)%", text)
                            if match:
                                discount = match.group(1)
                    except:
                        pass
                
                # ✅ rating extraction from specific class
                rating = "3"
                try:
                    rating_div = await card.query_selector("div.MKiFS6")
                    if rating_div:
                        rating = (await rating_div.inner_text()).strip()
                except:
                    pass



                # detail_page = None
                # try:
                #     detail_page = await context.new_page()
                #     await detail_page.goto(product_url, timeout=20000)

                #     # ⛏️ Extract full title from span with class VU-ZEz
                #     try:
                #         await detail_page.wait_for_selector("span.LMizgS", timeout=3000)
                #         full_title_element = await detail_page.query_selector("span.LMizgS")
                #         if full_title_element:
                #             title = await full_title_element.inner_text()
                #     except:
                #         print(f"Could not extract full title from product page!!!")

                #     # 📝 Extract description
                #     try:
                #         await detail_page.wait_for_selector("div.tUTk_J", timeout=3000)
                #         desc_element = await detail_page.query_selector("div.tUTk_J")
                #         if desc_element:
                #             description = await desc_element.inner_text()
                #             description = re.sub(r"^Description\s*\n*", "", description).strip()
                #     except:
                #         print(f"Using title as description for {title}")

                #     # ⭐ Extract rating XQDdHH
                #     try:
                #         rating_element = await detail_page.query_selector("div[class^='MKiFS6']")
                #         if rating_element:
                #             rating = await rating_element.inner_text()
                #     except:
                #         print(f"No rating found for {title}!!")

                # except Exception as e:
                #     print(f"❗ Error in fetching details for {title}: {e}")
                # finally:
                #     if detail_page:
                #         await detail_page.close()

                print(f"✔ {title} | {price} | ⬇{discount}% | ⭐ {rating} ")
                print("")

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

        with open(SCRAPED_FILE, "w", encoding="utf-8") as f:
            json.dump(all_items, f, indent=4, ensure_ascii=False)

        print(f"\n✅ Saved {len(all_items)} items to {SCRAPED_FILE}")
        return all_items
