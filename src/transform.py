import json
from pathlib import Path
from datetime import date

# today = date.today().isoformat()
# source_dir = Path('data/raw')/today
def get_cleaned_data():
    source_dir = Path("data/raw")
    files = list(source_dir.rglob("*.json"))

    cleaned_data = []

    for file in files:
        with open(file, 'r') as f:
            data = json.load(f)
            item_id = data.get('id')
            acquisition_datetime = data.get('properties').get('datetime')
            created_datetime = data.get('properties').get('created')
            platform = data.get('properties').get('platform')
            constellation = data.get('properties').get('constellation')
            instrument_mode = data.get('properties').get('sar:instrument_mode')
            frequency_band = data.get('properties').get('sar:frequency_band')
            #product_type = data.get('type')
            available_products = [ key.split('-')[0].upper() for key in data.get('assets') if key.endswith('-cog')]
            polarization = data.get('properties').get('sar:polarizations')
            orbit_state = data.get('properties').get('sat:orbit_state')
            latitude = data.get('properties').get('proj:centroid').get('lat')
            longitude = data.get('properties').get('proj:centroid').get('lon')

            cleaned_data.append({
                'id': item_id,
                'acquisition_datetime': acquisition_datetime,
                'created_datetime': created_datetime,
                'platform': platform,
                'constellation': constellation,
                'instrument_mode': instrument_mode,
                'frequency_band': frequency_band,
                #'product_type': product_type,
                'available_products': available_products,
                'polarization': polarization,
                'orbit_state': orbit_state,
                'latitude': latitude,
                'longitude': longitude
            })
    return cleaned_data

    # print(json.dumps(cleaned_data, indent=4))

    # print(f"Total number of cleaned data items: {len(cleaned_data)}")
    # ids = [record['id'] for record in cleaned_data]

    # print("Unique scene IDs:", len(set(ids)))
    # print("Duplicate records:", len(ids) - len(set(ids)))