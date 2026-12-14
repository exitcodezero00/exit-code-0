import time
import polars as pl
pl.Config.set_thousands_separator(",")

query = (
    pl.scan_csv("orders.csv", try_parse_dates=True)
    .filter(pl.col("country") == "US")
    .with_columns(revenue=pl.col("unit_price") * pl.col("quantity"))
    .group_by("category")
    .agg(revenue_m=(pl.col("revenue").sum() / 1e6).round(1))
    .sort("revenue_m", descending=True)
)

print(query.explain())

t = time.perf_counter()
result = query.collect()
print(result)
print(f"lazy: {time.perf_counter() - t:.2f} s")
