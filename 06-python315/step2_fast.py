import argparse
from datetime import datetime
from functools import cache

lazy import matplotlib.pyplot as plt
lazy import pandas as pd


@cache
def month_of(day):
    return datetime.strptime(day, "%Y-%m-%d").strftime("%Y-%m")


def monthly_totals(orders):
    totals = {}
    for order in orders.itertuples():
        month = month_of(order.date)
        totals[month] = totals.get(month, 0) + order.amount
    return dict(sorted(totals.items()))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Monthly sales report.")
    parser.add_argument("--chart", action="store_true", help="save sales.png")
    args = parser.parse_args()
    totals = monthly_totals(pd.read_csv("orders.csv"))
    for month, total in totals.items():
        print(f"{month} {total:>12,.2f}")
    if args.chart:
        plt.bar(totals.keys(), totals.values())
        plt.savefig("sales.png")
