from mcp.server import MCPServer
from pydantic import BaseModel

from db import query

mcp = MCPServer("expenses")


class Expense(BaseModel):
    day: str
    merchant: str
    amount: float


@mcp.tool()
def total(category: str) -> float:
    """Total spent in one category in 2025, in euros."""
    rows = query("SELECT sum(amount) FROM expenses WHERE category = ?", category)
    return round(rows[0][0] or 0, 2)


@mcp.tool()
def search(merchant: str, limit: int = 30) -> list[Expense]:
    """List the payments made to one merchant, oldest first."""
    sql = "SELECT day, merchant, amount FROM expenses WHERE merchant LIKE ? ORDER BY day LIMIT ?"
    return [Expense(day=d, merchant=m, amount=a) for d, m, a in query(sql, f"%{merchant}%", limit)]


@mcp.resource("expenses://merchants")
def merchants() -> str:
    """Every merchant, with its category and number of payments."""
    sql = "SELECT merchant, category, count(*) FROM expenses GROUP BY 1, 2 ORDER BY 2, 1"
    return "\n".join(f"{m} ({c}): {n} payments" for m, c, n in query(sql))


@mcp.prompt()
def audit(category: str) -> str:
    """Check one category for payments that look wrong."""
    return f"Review my {category} expenses. Look for double charges and price rises."


if __name__ == "__main__":
    mcp.run()
