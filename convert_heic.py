from pathlib import Path

from PIL import Image, ImageOps
from pillow_heif import register_heif_opener

register_heif_opener()

BASE_DIR = Path(__file__).resolve().parent
TARGET_FILES = [
    BASE_DIR / "images" / "2026-27" / "aluminimeet1.HEIC",
    BASE_DIR / "images" / "2026-27" / "aluminimeet2.HEIC",
]

for src in TARGET_FILES:
    dst = src.with_suffix(".jpg")
    if dst.exists():
        print(f"SKIP (already exists): {dst}")
        continue
    if not src.exists():
        raise FileNotFoundError(f"Missing source file: {src}")
    with Image.open(src) as img:
        img = ImageOps.exif_transpose(img)
        if img.mode != "RGB":
            img = img.convert("RGB")
        img.save(dst, format="JPEG", quality=90)
    print(f"CONVERTED: {src.name} -> {dst.name} ({dst.stat().st_size} bytes)")
