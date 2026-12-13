import json

for i in range(5):
    with open(f'data/raw/ICEYE_SCENE{i}.json', 'r') as file:
        data=json.load(file)
        #print(data.keys())
        # print(type(data.get('properties')))
        # print(data.get('properties').keys())
        print(f'ICEYE_SCENE{i}.json')
        print("ID: ",data.get('id'))
        print("Datetime: ",data.get('properties').get("datetime"))
        print("Platform: ",data.get('properties').get("platform"))