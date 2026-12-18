from pathlib import Path
import json
import httpx
from datetime import date

COLLECTION_URL = (
    "https://iceye-open-data-catalog.s3.amazonaws.com/"
    "collections/iceye-sar.json"
)


def extract_scenes(limit=5):
    today = date.today().isoformat()
    output_dir = Path("data/raw") / today
    output_dir.mkdir(parents=True, exist_ok=True)

    count = 0

    with httpx.Client(timeout=30.0) as client:
        # Get the ICEYE collection document
        response = client.get(COLLECTION_URL)
        response.raise_for_status()
        collection = response.json()

        # Find individual scene links
        item_links = [
            link for link in collection.get("links", [])
            if link.get("rel") == "item"
            and "/stac-items/summary/" not in link.get("href", "")
        ]

        for link in item_links[:limit]:
            scene_url = link.get("href")

            if not scene_url:
                continue

            response = client.get(scene_url)
            response.raise_for_status()
            scene_data = response.json()

            scene_id = scene_data.get("id")

            if not scene_id:
                print("Skipping scene without an ID")
                continue

            output_file = output_dir / f"{scene_id}.json"

            with open(output_file, "w", encoding="utf-8") as file:
                json.dump(scene_data, file, indent=4)

            print(f"Saved: {output_file}")
            count += 1

    print(f"\nIngestion date: {today}")
    print(f"Scenes downloaded: {count}")

    return count


if __name__ == "__main__":
    extract_scenes()
