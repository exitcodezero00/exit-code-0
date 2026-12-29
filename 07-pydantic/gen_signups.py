import json
import random
from datetime import date, timedelta

random.seed(7)
N = 10_000
FIRST = ["Ada", "Ben", "Chloe", "Dani", "Emil", "Farah", "Goran", "Hana", "Ivo", "Jade"]
LAST = ["Lopez", "Martin", "Novak", "Okafor", "Petit", "Rossi", "Sato", "Weber"]
FIRMS = ["Blue Lantern Labs", "Paper Kite Studio", "Quiet Otter Data", "Red Maple Apps"]
CITIES = [("Lyon", "FR"), ("Porto", "PT"), ("Leeds", "GB"), ("Ghent", "BE")]
TOPICS = ["python", "data", "web", "testing", "security"]
BAD = {"web": 0.009, "mobile": 0.012, "partner": 0.28, "kiosk": 0.01}

swapped = []
with open("signups.jsonl", "w") as f:
    for i in range(1, N + 1):
        source = random.choices(list(BAD), [62, 26, 9, 3])[0]
        first, last = random.choice(FIRST), random.choice(LAST)
        city, country = random.choice(CITIES)
        ticket = random.choices(["standard", "student", "vip"], [7, 2, 1])[0]
        quantity = 1 if ticket == "student" else random.choice([1, 1, 1, 2, 3])
        day = date(2026, 3, 1) + timedelta(days=random.randrange(198))
        row = {"id": i, "name": f"{first} {last}",
               "email": f"{first}.{last}{i}@example.com".lower(),
               "ticket": ticket, "quantity": quantity,
               "signed_up": day.isoformat(), "source": source,
               "company": {"name": random.choice(FIRMS),
                           "address": {"city": city, "country": country}},
               "talks": random.sample(TOPICS, 2)}
        if source == "partner" and random.random() < 0.3:
            row["quantity"] = str(quantity)  # harmless: a number sent as text
        # The kiosk writes day/month/year, but the import reads month/day/year
        if source == "kiosk" and day.day <= 12 and day.day != day.month:
            row["signed_up"] = date(2026, day.day, day.month).isoformat()
            swapped.append(i)
        elif random.random() < BAD[source]:
            mistake = random.choice(["email", "no_email", "quantity", "word",
                                     "ticket", "country", "talks", "student"])
            if mistake == "email":
                row["email"] = row["email"].replace("@", " at ")
            elif mistake == "no_email":
                del row["email"]
            elif mistake == "quantity":
                row["quantity"] = random.choice([0, -1, 40])
            elif mistake == "word":
                row["quantity"] = "two"
            elif mistake == "ticket":
                row["ticket"] = random.choice(["VIP", "gold", "free"])
            elif mistake == "country":
                row["company"]["address"]["country"] = "France"
            elif mistake == "talks":
                row["talks"] = ", ".join(row["talks"])
            else:
                row["ticket"], row["quantity"] = "student", 3
        f.write(json.dumps(row) + "\n")

# The answer key: in real life, you don't have this file
with open("swapped_ids.json", "w") as f:
    json.dump(swapped, f)
print(f"{N:,} sign-ups written to signups.jsonl")
