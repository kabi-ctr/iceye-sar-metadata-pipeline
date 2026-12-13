from pathlib import Path
import json
import httpx
from datetime import date

today = date.today().isoformat()  # Get the current date in ISO format
url = "https://iceye-open-data-catalog.s3.amazonaws.com/collections/iceye-sar.json"

response = httpx.get(url)
response.raise_for_status()  # Check for request errors

output_dir = Path('data/raw')/today
output_dir.mkdir(parents=True, exist_ok=True)  # Create the directory if it doesn't exist

data = response.json()
count = 0
for i in range(len(data.get('links'))):
    #only print the first 5 links with rel='item' there are first few links with rel='self' and rel='collection' which are not needed
    if count < 5:
        if data.get('links')[i].get('rel') == 'item' and '/stac-items/summary/' not in data.get('links')[i].get('href'):
            a = data.get('links')[i].get('href')
            response = httpx.get(a)
            response.raise_for_status()  # Check for request errors
            new_data = response.json()
            with open(f'{output_dir}/ICEYE_SCENE{count}.json', 'w', encoding ='utf-8') as f:
                json.dump(new_data, f, indent=4)
                print(f'ICEYE_SCENE{count}.json')
    
            
            count = count + 1
    else:
        print("Ingestion data: ",today)
        break

