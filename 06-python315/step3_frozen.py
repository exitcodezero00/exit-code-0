from functools import cache

lazy import pandas as pd

from step2_fast import monthly_totals

SETTINGS = frozendict(currency="EUR", discount=0.05)


@cache
def net_price(total, settings):
    return total * (1 - settings["discount"])


if __name__ == "__main__":
    try:
        SETTINGS["discount"] = 0.5
    except TypeError as error:
        print("TypeError:", error)
    totals = monthly_totals(pd.read_csv("orders.csv"))
    for month, total in totals.items():
        print(f"{month} {total:>12,.2f}  net {net_price(total, SETTINGS):>12,.2f}")
    year = sum(net_price(t, SETTINGS) for t in totals.values())  # all cached
    print(f"year net {year:,.2f}", net_price.cache_info())
