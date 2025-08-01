# 🛍️ E-Commerce Product Scraper

This is a focused, lightweight product data extractor built in Python. It scrapes product details such as **title**, **price**, **image URL**, and **brand** from e-commerce product pages. Designed with reliability in mind, it uses a **3-tier fallback system** to extract data from dynamic and static product pages.

---

## ✅ Key Features

- **Tier 1 – Static scraping** using `requests` and `BeautifulSoup`
- **Tier 2 – OCR fallback** using `pytesseract` when prices are rendered dynamically
- **Tier 3 – Headless scraping** via `Playwright` if static + OCR fails
- **Selector memory**: remembers and reuses successful CSS selectors by domain to avoid unnecessary browser loads
- **Clean output**: title, formatted price, image, brand, method used, and timing

---

## 📁 Project Structure

```
E-Commerce Product Scraper/
├── extractor.py           # Main script for scraping a product page
├── selector_memory.py     # Loads and saves working selectors
├── ocr_utils.py           # Fallback OCR method to extract prices from screenshots
├── selectors.json         # Auto-generated selector memory (do not edit manually)
├── requirements.txt       # Python dependencies
└── README.md              # Project documentation
```

---

## 🔄 Clone This Repository

You can clone this project directly using Git:

```bash
git clone https://github.com/Yahya-py/ecommerce-product-scraper.git
cd ecommerce-product-scraper
```

Then install the required packages:

```bash
pip install -r requirements.txt
playwright install
```

---

## 🚀 Usage

```bash
python extractor.py
```

By default, the script loads a sample product URL inside `extractor.py`. Replace it with your own product link to extract new data.

---

## 🧾 Output Example

```json
{
  "title": "Police Blocks Constructive Play Set",
  "price": "Original Price: USD/Rs.  5,999, Reduced Price: USD/ Rs. 4,999",
  "image": "https://example.com/image.jpg",
  "brand": "ToysWalay",
  "method": "headless",
  "url": "https://toyswalay.com/product/...",
  "success": true,
  "time_taken": 2.8
}
```

---

## 👨‍💻 Author

Developed by [Yahya-py](https://github.com/Yahya-py)

---

## 📃 License

MIT License — Free to use, modify, and distribute.