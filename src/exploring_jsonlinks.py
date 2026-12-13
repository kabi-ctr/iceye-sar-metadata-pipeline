import requests
import json

url = 'https://iceye-open-data-catalog.s3.amazonaws.com/collections/iceye-sar.json'

response = requests.get(url)
response.raise_for_status()

data = response.json()
# print(data.keys())
#print(data.get('links')[6])
# print(len(data.get('links')))
# print(type(data.get('links')))
count = 0
for i in range(len(data.get('links'))):

    
    if count<5:
        if data.get('links')[i].get('rel')=='item':     
            print(data.get('links')[i].get('href'))
            count= count + 1
    else:
        break

# print(data.get('links')[731])