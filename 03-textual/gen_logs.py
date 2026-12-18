import csv
import random

random.seed(3)
PATHS = ["/", "/docs", "/pricing", "/login", "/api/search", "/api/checkout"]
IPS = [f"10.0.{random.randint(0, 9)}.{random.randint(2, 254)}" for _ in range(40)]

rows = []
for i in range(5000):
    minute = i * 1440 // 5000
    ip, path = random.choice(IPS), random.choice(PATHS)
    status = random.choices(["200", "304", "404"], [90, 7, 3])[0]
    if path == "/api/checkout" and 120 <= minute < 180:
        status = random.choice(["200", "500", "500"])
    if i % 23 == 0:
        ip, path, status = "203.0.113.9", "/wp-login.php", "404"
    ms = int(random.lognormvariate(4.5, 0.6) * (12 if status == "500" else 1))
    rows.append([f"{minute // 60:02d}:{minute % 60:02d}", ip, path, status, ms])

with open("logs.csv", "w", newline="") as f:
    csv.writer(f).writerows([["time", "ip", "path", "status", "ms"], *rows])
print(f"{len(rows):,} requests written to logs.csv")
