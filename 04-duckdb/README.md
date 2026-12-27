# DuckDB in 10 minutes — SQL on a million rows, no server needed

Code for video 04.

```bash
# one million fake bike-share trips (fixed seed) -> trips.csv
uv run gen_trips.py

# the five steps of the video, in this order
uv run step1_csv.py        # step 1: SQL straight on a CSV file
uv run step2_parquet.py    # step 2: CSV -> Parquet, and a timed comparison
uv run step3_pandas.py     # step 3: join a pandas DataFrame by its variable name
uv run step4_database.py   # step 4: a database file, SUMMARIZE, GROUP BY ALL, bar()
uv run step5_report.py     # step 5: window functions, and the two surprises
```

`demo.sh` is the exact script that produced every terminal output shown in the video, run once in a fresh
`debian:bookworm-slim` container (no Python):

```bash
mkdir -p out && docker run --rm -v "$PWD:/src:ro" -v "$PWD/out:/out" debian:bookworm-slim bash /src/demo.sh
```

Tested with uv 0.14.0, Python 3.15.3, DuckDB 2.0.1, pandas 3.1.2 (December 18, 2026).
