from mcp.server import MCPServer

from db import query

mcp = MCPServer("expenses")


@mcp.tool()
def total(category: str) -> float:
    """Total spent in one category in 2025, in euros."""
    rows = query("SELECT sum(amount) FROM expenses WHERE category = ?", category)
    return round(rows[0][0] or 0, 2)
