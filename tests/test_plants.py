# Tests that plants.json is readable and correctly parsed into a Python structure.

import json

with open("plants.json", "r") as f:
    data = json.load(f)

for plant in data["plants"]:
    print(plant["name"], "- last watered:", plant["last_watered"])