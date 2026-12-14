import time
import pandas as pd
import polars as pl

t = time.perf_counter()
pdf = pd.read_csv("orders.csv")
print(f"pandas: {time.perf_counter() - t:.2f} s")

t = time.perf_counter()
df = pl.read_csv("orders.csv", try_parse_dates=True)
print(f"polars: {time.perf_counter() - t:.2f} s")
print(df.shape)
