"""Generate a fake online-store dataset: 10 million orders in 2025."""
import numpy as np
import polars as pl

N = 10_000_000
rng = np.random.default_rng(42)

countries = ["US", "UK", "DE", "FR", "CA", "AU", "JP", "BR", "IN", "ES"]
categories = ["Electronics", "Books", "Clothing", "Home", "Toys", "Sports", "Beauty", "Garden"]
base_price = np.array([220, 18, 45, 70, 30, 60, 25, 50], dtype=float)

cat_idx = rng.integers(0, len(categories), N)
country_idx = rng.choice(len(countries), N, p=[.30, .12, .11, .09, .08, .06, .07, .06, .06, .05])
start = np.datetime64("2025-01-01")
# Seasonality: slow growth over the year, summer dip, big Black Friday (Nov 28) and December rush
day = np.arange(365)
days = start + day.astype("timedelta64[D]")
month = days.astype("datetime64[M]").astype(int) % 12 + 1
weight = 1 + day / 365 * 0.3
weight[np.isin(month, [7, 8])] *= 0.85
weight[month == 12] *= 1.4
weight[days == np.datetime64("2025-11-28")] *= 5
dates = start + rng.choice(365, N, p=weight / weight.sum()).astype("timedelta64[D]")

df = pl.DataFrame({
    "order_id": np.arange(1, N + 1),
    "order_date": dates,
    "country": np.array(countries)[country_idx],
    "category": np.array(categories)[cat_idx],
    "unit_price": np.round(base_price[cat_idx] * rng.uniform(0.5, 1.8, N), 2),
    "quantity": rng.integers(1, 6, N),
    "customer_id": rng.integers(1, 1_500_001, N),
})
df.write_csv("orders.csv")
print(df.head(3))
print(f"{df.height:,} rows written to orders.csv")
