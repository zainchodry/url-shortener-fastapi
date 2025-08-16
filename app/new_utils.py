import random
import string
import os
import qrcode
from pathlib import Path

STATIC_DIR = Path(__file__).resolve().parents[1] / "static" / "qrcodes"
STATIC_DIR.mkdir(parents=True, exist_ok=True)

ALPHABET = string.ascii_letters + string.digits

def generate_short_code(length: int = 7) -> str:
    return ''.join(random.choices(ALPHABET, k=length))

def generate_qr_code_png(url: str, filename: str) -> str:
    """Generate a QR PNG and return absolute file path."""
    file_path = STATIC_DIR / f"{filename}.png"
    img = qrcode.make(url)
    img.save(file_path)
    return str(file_path)