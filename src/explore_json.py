import json
import requests

# url ='https://iceye-open-data-catalog.s3.amazonaws.com/data/dwell-fine/ICEYE_4EKGVZ_20251110T124428Z_7004635_X42_SLEDF/ICEYE_4EKGVZ_20251110T124428Z_7004635_X42_SLEDF_CSI.json'

# response = requests.get(url)
# response.raise_for_status()  # Check for request errors

# data = response.json()

# if response.status_code == 200:
#     with open('data/raw/ICEYE_test.json', 'wb') as f:
#         f.write(response.content)

# else:
#     print('failed to download the file')

with open('data/raw/ICEYE_test.json', 'r') as f:
    data = json.load(f)
    # print(json.dumps(data, indent=4))  # Pretty-print the JSON data
    # print(data.keys())
    #print(type(data))
    #print(data.get('id'))
    #print(data.get('properties'))
    #print(data.get('type'))
    #print(data.get('geometry'))
    # print(type(data.get('properties')))
    # print(data.get('properties').keys())
    print(data.get('properties').get("proj:centroid"))
    lat = data.get('properties').get('proj:centroid').get("lat")
    lon = data.get('properties').get('proj:centroid').get("lon")
    print(f"Latitude: {lat}, Longitude: {lon}")

