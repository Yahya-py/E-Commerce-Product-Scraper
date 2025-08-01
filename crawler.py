# crawler.py
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

HEADERS = {'User-Agent': 'Mozilla/5.0'}

def get_all_product_links(start_url):
    product_links = set()
    next_page = start_url

    while next_page:
        print(f"Scraping page: {next_page}")
        response = requests.get(next_page, headers=HEADERS)
        soup = BeautifulSoup(response.text, 'html.parser')

        # Extract all product links on this page
        for a in soup.select("a.woocommerce-LoopProduct-link"):
            link = urljoin(start_url, a.get("href"))
            product_links.add(link)

        # Find "Next" pagination link
        next_btn = soup.select_one("a.next")
        next_page = urljoin(start_url, next_btn['href']) if next_btn else None

    return list(product_links)

if __name__ == "__main__":
    base_url = "https://toyswalay.com/shop/"
    product_urls = get_all_product_links(base_url)
    print(f"\nFound {len(product_urls)} product URLs")
