import requests
import time
from bs4 import BeautifulSoup
from selector_memory import load_selectors, save_selectors
from ocr_utils import extract_price_from_image
from playwright.sync_api import sync_playwright
import json
import re
from crawler import get_all_product_links
import json

HEADERS = {'User-Agent': 'Mozilla/5.0'}

def extract_static(url, selectors):
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        soup = BeautifulSoup(response.text, 'html.parser')

        title = soup.select_one(selectors.get("title", "")).get_text(strip=True) if selectors.get("title") else ""
        #price = soup.select_one(selectors.get("price", "")).get_text(strip=True) if selectors.get("price") else ""
        price_text = soup.select_one(selectors.get("price", "")).get_text(separator=" ", strip=True) if selectors.get("price") else ""
        price_text = price_text.replace("\u20a8", "Rs").replace("₨", "Rs")

        # Find all price patterns like Rs 5,999.00 or Rs 4,999
        matches = re.findall(r"Rs[.,\s]?\d{1,3}(?:,\d{3})*(?:\.\d{2})?", price_text)

        # Deduplicate and standardize
        cleaned_prices = list(dict.fromkeys([p.replace("Rs.", "Rs").replace("Rs ", "Rs ").strip() for p in matches]))

# Format final result
        if len(cleaned_prices) >= 2:
            price = f"Original Price: {cleaned_prices[0]}, Reduced Price: {cleaned_prices[1]}"
        elif len(cleaned_prices) == 1:
            price = f"Price: {cleaned_prices[0]}"
        else:
            price = ""
        image = soup.select_one(selectors.get("image", "")).get("src") if selectors.get("image") else ""
        brand = soup.select_one(selectors.get("brand", "")).get_text(strip=True) if selectors.get("brand") else ""

        return {"title": title, "price": price, "image": image, "brand": brand, "method": "static"}
    except Exception:
        return {}

def extract_headless(url):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url, timeout=15000)

        title_el = page.query_selector("h1, .product_title, .product-name")
        price_el = page.query_selector(".price, .woocommerce-Price-amount")
        image_el = page.query_selector("img.wp-post-image, img.attachment-shop_single")
        brand_el = page.query_selector(".product-brand")

        data = {
            "title": title_el.inner_text() if title_el else "",
            "price": price_el.inner_text() if price_el else "",
            "image": image_el.get_attribute("src") if image_el else "",
            "brand": brand_el.inner_text() if brand_el else "",
            "method": "headless"
        }

        selectors = {
            "title": title_el.evaluate("e => e.tagName + (e.className ? '.' + e.className.replace(/\s+/g, '.') : '')") if title_el else "",
            "price": price_el.evaluate("e => e.tagName + (e.className ? '.' + e.className.replace(/\s+/g, '.') : '')") if price_el else "",
            "image": image_el.evaluate("e => e.tagName + (e.className ? '.' + e.className.replace(/\s+/g, '.') : '')") if image_el else "",
            "brand": brand_el.evaluate("e => e.tagName + (e.className ? '.' + e.className.replace(/\s+/g, '.') : '')") if brand_el else ""
        }

        browser.close()
        return data, selectors

def scrape_product(url):
    start = time.perf_counter()
    domain = url.split("/")[2]
    selectors = load_selectors(domain)

    result = extract_static(url, selectors)

    if result.get("title") and not result.get("price"):
        result["price"] = extract_price_from_image(url)
        result["method"] = "ocr"

    if not result.get("title") or not result.get("price"):
        result, new_selectors = extract_headless(url)
        if result.get("title") and result.get("price"):
            save_selectors(domain, new_selectors)

    result["url"] = url
    result["success"] = True if result.get("title") and result.get("price") else False
    result["time_taken"] = round(time.perf_counter() - start, 2)
    return result

if __name__ == "__main__":
    # url = "https://toyswalay.com/product/52-hole-bazooka-bubble-rocket-machine-gun/"
    # data = scrape_product(url)
    # print(json.dumps(data, indent=2))
    urls = get_all_product_links("https://toyswalay.com/shop/")
    results = [scrape_product(url) for url in urls]

    with open("all_products.json", "w") as f:
        json.dump(results, f, indent=2)

    print("✅ All product data saved to all_products.json")