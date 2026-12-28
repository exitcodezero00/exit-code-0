from pathlib import Path
from typing import Annotated, Literal

import typer

from tidy.kinds import KINDS

app = typer.Typer(help="Tidy a messy folder.", add_completion=False)
Folder = Annotated[Path, typer.Argument(exists=True, file_okay=False)]


@app.command()
def scan(
    folder: Folder,
    sort: Annotated[Literal["size", "count"], typer.Option(
        "--sort", "-s", help="Order of the categories.")] = "size",
):
    """Count the files and their size, by category."""
    stats = {}
    for path in folder.rglob("*"):
        if path.is_file():
            row = stats.setdefault(KINDS.get(path.suffix.lower(), "other"), [0, 0])
            row[0] += 1
            row[1] += path.stat().st_size
    print(f"{'category':<11} {'files':>5} {'size':>12}")
    column = 0 if sort == "count" else 1
    for kind, row in sorted(stats.items(), key=lambda s: s[1][column], reverse=True):
        print(f"{kind:<11} {row[0]:>5} {row[1] / 1e6:>9,.1f} MB")
    print(f"{'total':<11} {sum(r[0] for r in stats.values()):>5}")


@app.command()
def version():
    """Show the version."""
    print("tidy 0.1.0")


if __name__ == "__main__":
    app()
