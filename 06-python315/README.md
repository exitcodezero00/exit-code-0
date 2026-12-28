# Python 3.15 in 10 minutes — 5 new features you will actually use

Code for video 06. Python 3.15 or newer only: the new syntax doesn't start on 3.14.

```bash
# 200,000 fake orders (fixed seed) -> orders.csv
uv run gen_orders.py

uv run report.py            # the slow report we start from
uv run step1_lazy.py --help # feature 1: lazy imports
uv run step1_missing.py     # the trap: a missing package fails later, not at the start (it fails on purpose)
uv run step2_fast.py        # feature 2: a cache, after a look at the profiler
uv run step3_frozen.py      # feature 3: frozendict
uv run step4_sentinel.py    # feature 4: sentinel
uv run step5_final.py       # feature 5: unpacking in comprehensions, and the final tool
```

`demo.sh` is the exact script that produced every terminal output in the video, the profiler included, run once
in a fresh `debian:bookworm-slim` container (no Python):

```bash
mkdir -p out && docker run --rm -v "$PWD:/src:ro" -v "$PWD/out:/out" debian:bookworm-slim bash /src/demo.sh
```

Tested with uv 0.14.0, Python 3.15.3, pandas 3.1.2, matplotlib 3.11.2 (December 28, 2026).
