import json
from pathlib import Path


def get_cleaned_data():
    source_dir = Path("data/raw")
    files = list(source_dir.rglob("*.json"))

    cleaned_data = []

    for file in files:
        with open(file, "r", encoding="utf-8") as f:
            data = json.load(f)

        properties = data.get("properties") or {}
        assets = data.get("assets") or {}
        centroid = properties.get("proj:centroid") or {}

        item_id = data.get("id")

        # Skip records without a scene ID
        if not item_id:
            print(f"Skipping file without scene ID: {file}")
            continue

        available_products = [
            key.split("-")[0].upper()
            for key in assets
            if key.endswith("-cog")
        ]

        cleaned_data.append({
            "id": item_id,
            "acquisition_datetime": properties.get("datetime"),
            "created_datetime": properties.get("created"),
            "platform": properties.get("platform"),
            "constellation": properties.get("constellation"),
            "instrument_mode": properties.get("sar:instrument_mode"),
            "frequency_band": properties.get("sar:frequency_band"),
            "available_products": available_products,
            "polarization": properties.get("sar:polarizations"),
            "orbit_state": properties.get("sat:orbit_state"),
            "latitude": centroid.get("lat"),
            "longitude": centroid.get("lon")
        })

    print(f"Total JSON files found: {len(files)}")
    print(f"Total cleaned records: {len(cleaned_data)}")

    return cleaned_data
