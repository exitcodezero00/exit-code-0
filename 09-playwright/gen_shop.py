import json
import random

random.seed(9)
COLORS = {"Amber": 38, "Cobalt": 220, "Coral": 12, "Forest": 130, "Indigo": 250,
          "Lime": 85, "Plum": 300, "Ruby": 350, "Sky": 200, "Sand": 45,
          "Teal": 175, "Violet": 275}
TYPES = {"Headphones": 60, "Lamps": 35, "Mugs": 12, "Backpacks": 55, "Keyboards": 70}
SALES = ["Cobalt Headphones", "Plum Headphones", "Amber Lamps", "Teal Lamps",
         "Coral Mugs", "Forest Backpacks", "Sky Keyboards"]
DAYS = ["11-16", "11-23", "11-30", "12-07", "12-14", "12-21", "12-28"]
products = []
for category, base in TYPES.items():
    for color, hue in COLORS.items():
        name = f"{color} {category}"
        price = round(base * random.uniform(0.8, 1.5)) - 0.1
        stock = random.choices(["In stock", "Low stock", "Out of stock"], [8, 2, 1])[0]
        was, history = None, [price] * 7
        if name in SALES:
            was = round(price * random.uniform(1.25, 1.6)) - 0.1
            stock, history = "In stock", [was] * 5 + [price] * 2
        if name == "Amber Lamps":  # raised just before the "sale"
            usual = round(price * 0.95, 1)
            history = [usual] * 4 + [was, price, price]
        units = 0 if stock == "Out of stock" or name == "Forest Backpacks" else 25
        products.append({"name": name, "category": category, "hue": hue,
                         "price": price, "was": was, "stock": stock, "units": units,
                         "history": [[f"2026-{d}", p] for d, p in zip(DAYS, history)]})
random.shuffle(products)
with open("shop/products.json", "w") as f:
    json.dump(products, f, indent=1)
sales = sum(p["was"] is not None for p in products)
print(f"shop/products.json: {len(products)} products, {sales} on sale")
