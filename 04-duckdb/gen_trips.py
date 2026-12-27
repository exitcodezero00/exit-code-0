import csv
import random
from datetime import datetime, timedelta

random.seed(4)
N = 1_000_000
STATIONS = ["Central Station", "Old Town", "Harbor Gate", "University", "City Hall",
            "Riverside", "Market Square", "Tech Park", "Museum", "Stadium"]
OPEN = [s for s in STATIONS if s != "Harbor Gate"]
DAYS = [datetime(2025, 1, 1) + timedelta(days=d) for d in range(365)]
MONTHS = [5, 5, 7, 8, 10, 11, 12, 12, 10, 8, 6, 4]
HOURS = [3, 2, 2, 1, 1, 2, 5, 12, 14, 7, 5, 6, 7, 6, 6, 7, 10, 14, 11, 7, 5, 4, 3, 3]
days = random.choices(DAYS, [MONTHS[d.month - 1] for d in DAYS], k=N)
hours = random.choices(range(24), HOURS, k=N)
riders = random.choices(["member", "casual"], [7, 3], k=N)
bikes = random.choices(["classic", "electric"], [6, 4], k=N)
MINUTES = {"member": 2.5, "casual": 2.9}  # casual riders ride longer

with open("trips.csv", "w", newline="") as f:
    out = csv.writer(f)
    out.writerow(["trip_id", "started_at", "ended_at",
                  "start_station", "end_station", "rider", "bike"])
    for i in range(N):
        start = days[i] + timedelta(hours=hours[i], seconds=random.randrange(3600))
        works = datetime(2025, 8, 4) <= days[i] <= datetime(2025, 8, 12)
        a, b = random.sample(OPEN if works else STATIONS, 2)
        end = start + timedelta(minutes=random.lognormvariate(MINUTES[riders[i]], 0.5))
        if f"{start:%Y-%m-%d %H}" == "2025-10-26 02" and end.hour == 3:
            end -= timedelta(hours=1)  # the clocks went back one hour at 3 a.m.
        when = [f"{t:%Y-%m-%d %H:%M:%S}" for t in (start, end)]
        out.writerow([i + 1, *when, a, b, riders[i], bikes[i]])
print(f"{N:,} trips written to trips.csv")
