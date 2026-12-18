# Textual in 10 minutes — build a log viewer app in your terminal

Code for video 03.

```bash
# 5,000 fake web requests (fixed seed) -> logs.csv
uv run gen_logs.py

# the five steps of the video
uv run hello.py      # step 1: a first app
uv run table.py      # step 2: a DataTable of the logs
uv run app.py        # steps 3 and 4: CSS (app.tcss), live filter, Escape to clear
uv run pytest -q     # step 5: headless tests with Textual's pilot
```

Try the filter with `500`, then with `wp-login`: the two surprises of the video.

`shoot.py` takes the screenshots shown in the video: it runs an app without a screen (`run_test`),
presses keys, and saves what Textual draws, e.g. `uv run shoot.py errors app 5 0 0` -> `errors.svg`.

`demo.sh` is the exact script that produced every terminal output and app screenshot shown in the video,
run once in a fresh `debian:bookworm-slim` container (no Python; `pytest_cfg.toml` is the config it appends
to `pyproject.toml`):

```bash
docker run --rm -v "$PWD:/src:ro" -v "$PWD/out:/out" debian:bookworm-slim bash /src/demo.sh
```

Tested with uv 0.14.0, Python 3.15.3, Textual 8.2.8, pytest 9.2.0, pytest-asyncio 1.5.0 (December 18, 2026).
