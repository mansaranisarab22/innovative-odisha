"""Put photos in a 'product_images' folder, named after the product title
(e.g. "oil painting.jpg"), then run:  python add_images.py
"""
import base64
import io
import os
from pathlib import Path

import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from PIL import Image, ImageOps
from marketplace.models import Product

folder = Path(__file__).resolve().parent / "product_images"
folder.mkdir(exist_ok=True)

files = [f for f in folder.iterdir() if f.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp")]
if not files:
    print(f"No photos found. Put photos in: {folder}")

for f in files:
    products = Product.objects.filter(title__iexact=f.stem.strip())
    if not products.exists():
        print(f"No product named '{f.stem}'. Titles: {list(Product.objects.values_list('title', flat=True))}")
        continue
    img = ImageOps.exif_transpose(Image.open(f)).convert("RGB")
    img.thumbnail((900, 900))
    buf = io.BytesIO()
    img.save(buf, "JPEG", quality=82)
    data = "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
    print(f"Added photo to {products.update(image_data_url=data)} product(s): {f.stem}")