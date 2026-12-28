import hashlib

from tidy.move import app
from tidy.scan import Folder


def files(folder):
    return sorted(p for p in folder.rglob("*") if p.is_file())


@app.command()
def duplicates(folder: Folder):
    """Find identical files, whatever their names."""
    groups = {}
    for path in files(folder):
        with path.open("rb") as f:
            digest = hashlib.file_digest(f, "sha256").hexdigest()
        groups.setdefault(digest, []).append(path)
    twins = [g for g in groups.values() if len(g) > 1]
    twins.sort(key=lambda g: g[0].stat().st_size, reverse=True)
    for group in twins[:5]:
        print("same content:", "  =  ".join(p.name for p in group))
    copies = sum(len(g) - 1 for g in twins)
    wasted = sum(g[0].stat().st_size * (len(g) - 1) for g in twins)
    print(f"{copies} extra copies, {wasted / 1e6:,.1f} MB wasted")


@app.command()
def biggest(folder: Folder, top: int = 5):
    """List the biggest files and their share of the total."""
    sizes = {path: path.stat().st_size for path in files(folder)}
    total = sum(sizes.values())
    for path in sorted(sizes, key=sizes.get, reverse=True)[:top]:
        share = sizes[path] / total
        print(f"{sizes[path] / 1e6:>9,.1f} MB {share:>6.1%}  {path.name}")
    print(f"{total / 1e6:>9,.1f} MB in {len(sizes)} files")
