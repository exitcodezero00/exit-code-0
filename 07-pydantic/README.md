# Pydantic in 10 minutes — catch bad data before it breaks your code

Code for video 07.

```bash
# 10,000 fake sign-ups (fixed seed) -> signups.jsonl, swapped_ids.json
uv run gen_signups.py

uv run step1_model.py     # step 1: a first model
uv run step2_rules.py     # step 2: rules
uv run step3_nested.py    # step 3: nested data
uv run step4_report.py    # step 4: the error report
uv run step5_export.py    # step 5: clean.json, strict mode, swapped dates
```

`swapped_ids.json` is the generator's answer key: the rows where day and month were swapped. Real data has no such file.

`demo.sh` is the exact script that produced every terminal output in the video, run once in a fresh
`debian:bookworm-slim` container (no Python):

```bash
mkdir -p out && docker run --rm -v "$PWD:/src:ro" -v "$PWD/out:/out" debian:bookworm-slim bash /src/demo.sh
```

Tested with uv 0.14.0, Python 3.15.3, pydantic 2.14.4, email-validator 2.4.0 (December 28, 2026).
