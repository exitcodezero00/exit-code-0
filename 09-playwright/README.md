# Playwright in 10 minutes — automate a real browser with Python

Code for video 09, fake shop included.

```bash
uv run playwright install chromium            # the browser itself (Linux: add --with-deps)
uv run gen_shop.py                            # 60 fake products (fixed seed) -> shop/products.json
uv run python -m http.server -d shop          # the shop on http://localhost:8000, keep it running

# in a second terminal
uv run step1_open.py      # step 1: open a page
uv run step2_filter.py    # step 2: click and filter
uv run step3_pages.py     # step 3: all the pages -> prices.csv
uv run pytest -q --tracing on   # step 4: tests
uv run step5_report.py    # step 5: check the offers
```

Only automate sites you are allowed to: read the terms and robots.txt, and prefer an official API.

`demo.sh` is the exact script that produced every terminal output and screenshot in the video, run once in a fresh
`debian:bookworm-slim` container (no Python):

```bash
mkdir -p out && docker run --rm -v "$PWD:/src:ro" -v "$PWD/out:/out" debian:bookworm-slim bash /src/demo.sh
```

Tested with uv 0.14.0, Python 3.15.3, playwright 1.66.1, pytest-playwright 0.10.0, Chromium 161 (December 28, 2026).
