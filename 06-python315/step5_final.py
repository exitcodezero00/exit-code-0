import argparse
from collections import Counter

lazy import pandas as pd

from step2_fast import monthly_totals
from step3_frozen import SETTINGS
from step4_sentinel import NOT_GIVEN, net_price

parser = argparse.ArgumentParser(description="Monthly sales report.")
parser.add_argument("--discount", type=float, default=NOT_GIVEN)
parser.add_argument("--no-discount", dest="discount", action="store_const", const=None)
args = parser.parse_args()

layers = [SETTINGS, {"shop": "example.com"}, {"discount": 0.10}]
settings = frozendict({**layer for layer in layers})
orders = pd.read_csv("orders.csv")
for month, total in monthly_totals(orders).items():
    net = net_price(total, args.discount, settings)
    print(f"{month} {total:>12,.2f}  net {net:>12,.2f} {settings['currency']}")
tags = [*text.split(";") for text in orders["tags"]]
print(f"{len(tags):,} tags:", dict(Counter(tags).most_common()))
