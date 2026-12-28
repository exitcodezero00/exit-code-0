from collections import Counter
from typing import Annotated

import typer

from tidy.kinds import KINDS
from tidy.scan import Folder, app


@app.command()
def move(
    folder: Folder,
    apply: Annotated[bool, typer.Option(
        "--apply", "-a", help="Really move the files.")] = False,
):
    """Sort the files into one folder per category (dry run by default)."""
    moved = Counter()
    for path in sorted(folder.iterdir()):
        if not path.is_file():
            continue
        kind = KINDS.get(path.suffix.lower(), "other")
        target = folder / kind / path.name
        if target.exists():
            print(f"skipped, already there: {kind}/{path.name}")
            continue
        moved[kind] += 1
        if apply:
            target.parent.mkdir(exist_ok=True)
            path.rename(target)
    for kind, count in moved.most_common():
        print(f"{kind + '/':<12} {count:>4}")
    print("Done." if apply else "Dry run: nothing moved. Add --apply to move.")


if __name__ == "__main__":
    app()
