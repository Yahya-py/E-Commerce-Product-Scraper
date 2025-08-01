from PIL import Image
import pytesseract
import io
import requests

def extract_price_from_image(url):
    try:
        response = requests.get(url, stream=True, timeout=10)
        img = Image.open(io.BytesIO(response.content))
        text = pytesseract.image_to_string(img)
        return next((line for line in text.splitlines() if "$" in line or "Rs" in line), "")
    except Exception:
        return ""