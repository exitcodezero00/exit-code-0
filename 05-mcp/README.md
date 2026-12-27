# MCP in 10 minutes — give an AI assistant your own Python tools

Code for video 05.

```bash
# one year of fake household expenses (fixed seed) -> expenses.db
uv run gen_expenses.py

uv run client1.py    # step 1: a first tool (server1.py), called without any AI
uv run client.py     # steps 2 and 3: structured results, a resource, a prompt (server.py)
uv run pytest -q     # step 4: tests, in memory
bash ask.sh          # step 5: a real assistant (needs Claude Code and an account)
```

`mcp.json` is the config an MCP app reads to start the server. The database is opened read-only (`db.py`).
What a tool returns goes to the model: don't expose data you wouldn't send there.

`demo.sh` is the exact script that produced the terminal outputs of steps 1 to 4, run once in a fresh
`debian:bookworm-slim` container (no Python). Step 5 ran on a PC, with the same code and data; the
assistant's wording and calls change from one run to the next.

```bash
mkdir -p out && docker run --rm -v "$PWD:/src:ro" -v "$PWD/out:/out" debian:bookworm-slim bash /src/demo.sh
```

Tested with uv 0.14.0, Python 3.15.3, mcp 2.4.1, pytest 9.2.0 (December 26, 2026).
