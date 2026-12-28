import sys
from pathlib import Path

folder = Path(sys.argv[1])
top = int(sys.argv[2])

files = [path for path in folder.iterdir() if path.is_file()]
print(len(files), "files")
for path in sorted(files)[:top]:
    print(path.name)
