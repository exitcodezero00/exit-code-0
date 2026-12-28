# Typer in 10 minutes — turn a Python script into a real command-line app

Code for video 08.

```bash
# 401 fake files (fixed seed) -> downloads/
uv run gen_downloads.py

uv run step1_script.py downloads 3               # the plain script
uv run step1_typer.py downloads --top 3          # step 1: the same with Typer
uv run python -m tidy.scan scan downloads        # step 2: commands and options
uv run python -m tidy.move move downloads        # step 3: dry run, add --apply to really move
uv run pytest -v                                 # step 4: tests
uv tool install .                                # step 5: a real command
tidy duplicates downloads
tidy biggest downloads
```

The 1.9 GB video in `downloads/` is a sparse file: on Linux it uses almost no disk space, but on Windows it may
really take 1.9 GB. Remove the command with `uv tool uninstall tidy`.

`demo.sh` is the exact script that produced every terminal output in the video, run once in a fresh
`debian:bookworm-slim` container (no Python):

```bash
mkdir -p out && docker run --rm -v "$PWD:/src:ro" -v "$PWD/out:/out" debian:bookworm-slim bash /src/demo.sh
```

`pyproject.toml` is the final version: it already contains `install.toml`, the lines added in step 5.

Tested with uv 0.14.0, Python 3.15.3, typer 0.30.2, rich 15.0.0, pytest 9.2.0 (December 28, 2026).
