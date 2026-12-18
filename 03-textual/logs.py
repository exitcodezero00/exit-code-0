import csv

with open("logs.csv") as f:
    HEADER, *ROWS = csv.reader(f)


def summary(rows):
    errors = sum(r[3].startswith("5") for r in rows)
    slow = sum(int(r[4]) > 1000 for r in rows)
    return f"{len(rows):,} requests  ·  {errors} server errors  ·  {slow} slower than 1 s"
