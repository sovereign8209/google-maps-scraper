from playwright.sync_api import sync_playwright
from db import save_lead, init_db

# ── USER CONFIG ────────────────────────────────
# Set max number of leads to scrape per query
def collect_urls(query, max_results=100):  # change 100 to your preferred limit
    results = []
    seen = set()

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        print("Opening Maps...")
        page.goto(f"https://www.google.com/maps/search/{query}")
        page.wait_for_timeout(5000)

        scrollable = page.locator('div[role="feed"]')

        while len(results) < max_results:
            listings = page.locator("div.Nv2PK")
            count = listings.count()

            print(f"Visible: {count} | Collected: {len(results)}")

            # 🔥 collect current visible items
            for i in range(count):
                item = listings.nth(i)

                try:
                    name = item.locator("a.hfpxzc").get_attribute("aria-label")
                    url = item.locator("a.hfpxzc").get_attribute("href")

                    if url and url not in seen:
                        seen.add(url)
                        results.append((name, url))

                        print(f"[{len(results)}] {name}")

                        if len(results) >= max_results:
                            break

                except:
                    continue

            # 🔥 scroll a little (NOT full scroll)
            scrollable.evaluate("el => el.scrollBy(0, 1500)")
            page.wait_for_timeout(1500)

        browser.close()

    return results

def enrich_urls(url_data):
    results = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        for idx, item in enumerate(url_data, start=1):
            name = item[0]
            url = item[1]

            print(f"\n[{idx}] Opening → {name}")

            try:
                page.goto(url)
                page.wait_for_timeout(4000)

                # ⭐ rating
                rating = None
                try:
                    el = page.locator("span.ceNzKf")
                    if el.count():
                        rating = float(el.first.get_attribute("aria-label").split()[0])
                except:
                    pass

                # 📝 reviews
                reviews = None
                try:
                    el = page.locator('span[aria-label*="reviews"]')
                    if el.count():
                        label = el.first.get_attribute("aria-label")
                        reviews = int(label.split()[0].replace(",", ""))
                except:
                    pass

                print(f"→ Rating: {rating} | Reviews: {reviews}")

                # ── USER CONFIG ────────────────────────────────
                # Filter leads by review count before scraping
                # Current: only scrape businesses with 50–300 reviews
                # Change the range to suit your use case
                # 🔥 FILTER FIRST
                if not reviews or not (50 <= reviews <= 300):
                    print("❌ Skipped (out of range)")
                    continue

                print("✅ Passed filter — scraping details...")

                # 📞 phone
                phone = None
                try:
                    el = page.locator('button[data-item-id^="phone:"]')
                    if el.count():
                        phone = el.first.get_attribute("aria-label").replace("Phone: ", "").strip()
                except:
                    pass

                # 🌐 website
                website = None
                try:
                    el = page.locator('a[data-item-id="authority"]')
                    if el.count():
                        website = el.first.get_attribute("href")
                except:
                    pass

                # 📍 address
                address = None
                try:
                    el = page.locator('button[data-item-id="address"]')
                    if el.count():
                        address = el.first.get_attribute("aria-label").replace("Address: ", "").strip()
                except:
                    pass

                data = {
                    "name": name,
                    "rating": rating,
                    "reviews": reviews,
                    "phone": phone,
                    "website": website,
                    "address": address,
                    "url":url,
                }

                print(f"💾 Ready → {name}")
                results.append(data)

            except Exception as e:
                print(f"⚠️ Error: {e}")
                continue

        browser.close()

    return results

def run_pipeline(category, city):
    print("\n🚀 STARTING PIPELINE\n")

     # 🔥 init DB
    init_db()

    # Stage 1 → collect URLs
    query = f"{category} in {city}"
    urls = collect_urls(query)
    print(f"\n✅ Collected {len(urls)} URLs\n")

    # Stage 2 → enrich
    data = enrich_urls(urls)

    print(f"\n🎯 FINAL FILTERED LEADS: {len(data)}\n")

    # 🔥 SAVE TO DB
    for lead in data:
        lead["category"] = category
        lead["city"] = city
        save_lead(lead)

    print("💾 All leads saved to DB\n")

    return data