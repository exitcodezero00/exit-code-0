# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "httpx>=0.29.0",
#     "rich>=15.0.0",
# ]
# ///
import httpx
from rich.console import Console
from rich.table import Table

repos = ["astral-sh/uv", "python-poetry/poetry", "pyenv/pyenv", "pypa/pipx", "pypa/pip"]

counts = {}
for repo in repos:
    counts[repo] = httpx.get(f"https://api.github.com/repos/{repo}").json()["stargazers_count"]

table = Table(title="GitHub stars")
table.add_column("repo")
table.add_column("stars", justify="right")
for repo, stars in sorted(counts.items(), key=lambda kv: -kv[1]):
    table.add_row(repo, f"{stars:,}")

Console().print(table)
