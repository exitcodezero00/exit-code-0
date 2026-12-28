from pathlib import Path

import typer


def main(folder: Path, top: int = 3):
    files = [path for path in folder.iterdir() if path.is_file()]
    print(len(files), "files")
    for path in sorted(files)[:top]:
        print(path.name)


typer.run(main)
