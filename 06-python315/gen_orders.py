import csv
import random
from datetime import date, timedelta

random.seed(315)
N = 200_000
TAGS = ["gift", "express", "promo", "fragile", "bulk"]

with open("orders.csv", "w", newline="") as f:
    out = csv.writer(f)
    out.writerow(["order_id", "date", "amount", "tags"])
    for order_id in range(1, N + 1):
        day = date(2025, 1, 1) + timedelta(days=random.randrange(365))
        amount = random.randrange(500, 20_000) / 100
        tags = random.sample(TAGS, random.randint(1, 3))
        out.writerow([order_id, day, amount, ";".join(tags)])
print(f"{N:,} orders written to orders.csv")
