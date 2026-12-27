claude -p "$(cat question.txt)" \
  --mcp-config mcp.json --strict-mcp-config \
  --allowedTools mcp__expenses --tools "" \
  --setting-sources project --no-chrome --model sonnet \
  --output-format stream-json --verbose \
  | uv run show_calls.py
