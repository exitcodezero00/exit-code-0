import time
import pandas as pd

t = time.perf_counter()
df = pd.read_csv("orders.csv")
df = df[df["country"] == "US"]
df["revenue"] = df["unit_price"] * df["quantity"]
print(df.groupby("category")["revenue"].sum().sort_values(ascending=False))
print(f"pandas: {time.perf_counter() - t:.2f} s")
