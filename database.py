import json
from pathlib import Path

DB_PATH = Path(__file__).parent / "data" / "brands.json"

def load_brands():
    DB_PATH.parent.mkdir(exist_ok=True)
    if not DB_PATH.exists():
        return []
    try:
        return json.loads(DB_PATH.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return []

def save_brand(brand):
    brands = load_brands()
    brands = [b for b in brands if b.get("name") != brand.get("name")]
    brands.insert(0, brand)
    DB_PATH.write_text(json.dumps(brands, ensure_ascii=False, indent=2), encoding="utf-8")

def delete_brand(name):
    brands = [b for b in load_brands() if b.get("name") != name]
    DB_PATH.write_text(json.dumps(brands, ensure_ascii=False, indent=2), encoding="utf-8")
