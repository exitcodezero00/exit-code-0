import time
import polars as pl
pl.Config.set_thousands_separator(",")
pl.Config.set_tbl_rows(12)

orders = (
    pl.scan_csv("orders.csv", try_parse_dates=True)
    .with_columns(revenue=pl.col("unit_price") * pl.col("quantity"))
)

t = time.perf_counter()
monthly = (
    orders.group_by(pl.col("order_date").dt.truncate("1mo").alias("month"))
    .agg(revenue_m=(pl.col("revenue").sum() / 1e6).round(1), orders=pl.len())
    .sort("month")
    .with_columns(growth_pct=(pl.col("revenue_m").pct_change() * 100).round(1))
    .collect()
)
print(monthly)

best_days = (
    orders.group_by("order_date")
    .agg(revenue_m=(pl.col("revenue").sum() / 1e6).round(1))
    .sort("revenue_m", descending=True)
    .head(3)
    .collect()
)
print(best_days)
print(f"report: {time.perf_counter() - t:.2f} s")
monthly.write_csv("monthly_report.csv")
