import argparse

lazy import pandas as pd
lazy import tabulate  # oops: never installed

from step1_lazy import monthly_totals

parser = argparse.ArgumentParser(description="Monthly sales report.")
parser.add_argument("--table", action="store_true", help="print a table")
args = parser.parse_args()
totals = monthly_totals(pd.read_csv("orders.csv"))
if args.table:
    print(tabulate.tabulate(totals.items()))
