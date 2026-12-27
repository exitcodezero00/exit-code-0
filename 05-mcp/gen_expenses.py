"""One year of fake household expenses in SQLite (fixed seed: same numbers for everyone)."""
import random
import sqlite3
from datetime import date, timedelta

random.seed(42)
SHOPS = {
    "groceries": (["Green Market", "Corner Shop", "Fresh & Co"], 8, 80, 0.45),
    "restaurants": (["Pasta Bar", "Noodle House", "Cafe Nord"], 9, 48, 0.25),
    "transport": (["City Metro", "Fuel Stop"], 2, 55, 0.40),
    "shopping": (["Book Nook", "Home Corner", "Sport Zone"], 10, 140, 0.12),
}
rows = []
for n in range(365):
    day = date(2025, 1, 1) + timedelta(days=n)
    for category, (shops, low, high, chance) in SHOPS.items():
        if random.random() < chance:
            rows.append((day, random.choice(shops), category, round(random.uniform(low, high), 2)))
for month in range(1, 13):
    rows.append((date(2025, month, 1), "Iron Gym", "sport", 29.90))
    if month >= 5:  # surprise 1: the old membership was never cancelled
        rows.append((date(2025, month, 16), "Iron Gym", "sport", 29.90))
    price = 8.99 if month < 4 else 11.99 if month < 10 else 14.99  # surprise 2: two quiet rises
    rows.append((date(2025, month, 7), "StreamBox", "subscriptions", price))
    rows.append((date(2025, month, 3), "Cloud Drive", "subscriptions", 2.99))
rows.sort(key=lambda r: (r[0], r[1]))

db = sqlite3.connect("expenses.db")
db.execute("DROP TABLE IF EXISTS expenses")
db.execute("CREATE TABLE expenses (day TEXT, merchant TEXT, category TEXT, amount REAL)")
db.executemany("INSERT INTO expenses VALUES (?, ?, ?, ?)", [(r[0].isoformat(), *r[1:]) for r in rows])
db.commit()
print(f"{len(rows):,} expenses written to expenses.db")
