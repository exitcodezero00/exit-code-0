import time
import polars as pl
pl.Config.set_thousands_separator(",")

df = pl.read_csv("orders.csv", try_parse_dates=True)
orders = df.with_columns(revenue=pl.col("unit_price") * pl.col("quantity"))

t = time.perf_counter()
by_country = (
    orders.group_by("country")
    .agg(
        revenue_m=(pl.col("revenue").sum() / 1e6).round(1),
        orders=pl.len(),
        customers=pl.col("customer_id").n_unique(),
    )
    .sort("revenue_m", descending=True)
)
print(by_country)
print(f"group_by: {time.perf_counter() - t:.2f} s")
