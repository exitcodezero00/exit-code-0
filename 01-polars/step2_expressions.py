import polars as pl
pl.Config.set_thousands_separator(",")

df = pl.read_csv("orders.csv", try_parse_dates=True)

orders = df.with_columns(
    revenue=pl.col("unit_price") * pl.col("quantity"),
    month=pl.col("order_date").dt.month(),
)

big_orders = orders.filter(pl.col("revenue") > 1000)
print(big_orders.select("order_id", "country", "category", "revenue").head(5))
print(f"{big_orders.height:,} orders over $1,000")
