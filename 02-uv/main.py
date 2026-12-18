import re
import tomllib
from importlib.metadata import version

import httpx
from rich.console import Console
from rich.table import Table

with open("pyproject.toml", "rb") as f:
    project = tomllib.load(f)["project"]

table = Table(title=f"{project['name']} dependencies")
table.add_column("package")
table.add_column("installed")
table.add_column("latest on PyPI")

for dep in project["dependencies"]:
    name = re.split(r"[<>=!~ \[]", dep)[0]
    latest = httpx.get(f"https://pypi.org/pypi/{name}/json").json()["info"]["version"]
    mine = version(name)
    table.add_row(name, mine, "up to date" if mine == latest else latest)

Console().print(table)
