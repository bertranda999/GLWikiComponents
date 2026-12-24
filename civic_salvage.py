import json


artifacts = []

with open("config/artifacts.json", "r") as file:
    artifacts = json.load(file)

for artifact in artifacts:
    if 'scrap' in artifact and artifact['scrap']['type'] == 'ctp' and 'cost' in artifact and 'influence' in artifact['cost']:
        print(f'{artifact["name"]}')