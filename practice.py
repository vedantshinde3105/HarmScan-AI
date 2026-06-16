import json

with open("ingredients_db.json", "r") as file:
    data = json.load(file)

for ingredient_name, details in data.items():
    risk = details.get("risk")
    print(ingredient_name, "->", risk)