import os
import timeit

import duckdb

duckdb.sql("COPY (SELECT * FROM 'trips.csv') TO 'trips.parquet'")

QUERY = """
    SELECT rider, count(*) AS trips,
           round(avg(date_diff('second', started_at, ended_at)) / 60, 1) AS minutes
    FROM '{}' GROUP BY rider ORDER BY trips DESC
"""
duckdb.sql(QUERY.format("trips.parquet")).show()

for f in ["trips.csv", "trips.parquet"]:
    mb = os.path.getsize(f) / 1e6
    run = lambda: duckdb.sql(QUERY.format(f)).fetchall()
    best = min(timeit.repeat(run, number=1, repeat=5))
    print(f"{f:14} {mb:5.1f} MB   query: {best * 1000:5.0f} ms")
