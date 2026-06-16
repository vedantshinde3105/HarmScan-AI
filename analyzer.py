import json

def load_database():
    with open("data/ingredients_db.json", "r") as file:
        data = json.load(file)
        return data
    

def analyze_ingredients(ingredients_text):
    database = load_database()
    raw_ingredients = ingredients_text.split(",")
    ingredients = []
    for item in raw_ingredients:
        cleaned_item = item.strip().lower()
        ingredients.append(cleaned_item)
    results = []
    for ingredient in ingredients:
        if ingredient in database:
            results.append({
                "ingredient": ingredient,
                "risk_level": database[ingredient]["risk"],
                "penalty": database[ingredient]["penalty"],
                "category": database[ingredient]["category"],
                "reason": database[ingredient]["reason"]
            })
        else:
            results.append({
                "ingredient": ingredient,
                "risk_level": "unknown",
                "penalty": 0,
                "category": "unknown",
                "reason": "ingredient not found in database"
            })
    return results
        
            
                
                
         

            
    

