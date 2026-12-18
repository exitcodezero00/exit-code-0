# uv in 10 minutes — replace pip, venv and pyenv with one tool

Code for video 02.

```bash
# deps-report: installed versions vs the latest on PyPI (this folder is the project)
uv run main.py

# single-file script with inline dependencies (PEP 723)
uv run stars.py

# the race from the video (in an empty folder with requirements.txt)
uv venv && time uv pip install -r requirements.txt
```

`demo.sh` is the exact script that produced every terminal output shown in the video, run once in a fresh
`debian:bookworm-slim` container (no Python, no uv):

```bash
docker run --rm -v "$PWD:/src:ro" -v "$PWD/out:/out" debian:bookworm-slim bash /src/demo.sh
```

Tested with uv 0.14.0, Python 3.13.18, pip 26.3.1 (December 18, 2026).
