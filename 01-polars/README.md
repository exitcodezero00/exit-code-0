# Polars in 10 minutes: a sales report on 10 million rows

Code for the video *Polars in 10 Minutes: Analyze 10 Million Rows Faster Than Pandas*.

```bash
cd 01-polars
uv run gen_data.py          # creates orders.csv (10 million fake orders, ~425 MB)
uv run step1_read.py        # pandas vs Polars: reading the CSV
uv run step2_expressions.py # with_columns + filter
uv run step3_groupby.py     # group_by + agg
uv run step4_lazy.py        # scan_csv + explain + collect
uv run pandas_compare.py    # the same query in pandas
uv run step5_report.py      # monthly report + best days
```

`uv run` installs the dependencies listed in `pyproject.toml` the first time.
The data is generated with a fixed seed, so your results match the video; only the timings depend on your machine
(the video was recorded on a 2-core machine with Polars 2.2.0, pandas 3.0.5 and Python 3.13).
