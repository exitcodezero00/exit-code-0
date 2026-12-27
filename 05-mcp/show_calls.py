"""Print the tool calls and the answer of `claude -p --output-format stream-json`."""
import json
import sys

sys.stdin.reconfigure(encoding="utf-8")
sys.stdout.reconfigure(encoding="utf-8")
for line in sys.stdin:
    event = json.loads(line)
    if event["type"] == "assistant":
        for block in event["message"]["content"]:
            if block["type"] == "tool_use":
                print("->", block["name"], json.dumps(block["input"]))
    elif event["type"] == "result":
        print("\n" + event["result"])
