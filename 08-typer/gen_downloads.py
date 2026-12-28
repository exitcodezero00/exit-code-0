import os
import random
from datetime import datetime, timedelta
from pathlib import Path

random.seed(8)
ROOT = Path("downloads")
ROOT.mkdir()
KB = 1_000

WORDS = ["report", "invoice", "notes", "budget", "draft", "slides", "photo", "scan",
         "export", "backup", "manual", "ticket", "recipe", "survey", "agenda"]
KINDS = [  # extension, how many, smallest and largest size
    (".pdf", 70, 20, 900), (".docx", 35, 15, 300), (".txt", 30, 1, 40),
    (".jpg", 90, 80, 1_500), (".png", 45, 30, 900), (".zip", 25, 200, 4_000),
    (".tar.gz", 8, 500, 3_000), (".deb", 6, 2_000, 9_000),
    (".msi", 4, 3_000, 9_000), (".csv", 30, 2, 600), (".json", 17, 1, 80),
]


def stamp(path):
    when = datetime(2025, 1, 1) + timedelta(minutes=random.randrange(720 * 1440))
    os.utime(path, (when.timestamp(), when.timestamp()))


originals = []
for ext, count, low, high in KINDS:
    for number in range(1, count + 1):
        path = ROOT / f"{random.choice(WORDS)}_{number:03}{ext}"
        path.write_bytes(random.randbytes(random.randint(low, high) * KB))
        originals.append(path)
        stamp(path)

# the same bytes again, under another name
NAMES = ["{stem} (1)", "{stem} (2)", "Copy of {stem}", "{stem}_final",
         "untitled_{n}", "download_{n}", "new file {n}"]
for n, path in enumerate(random.sample(originals, 37), start=1):
    stem = path.name.split(".")[0]
    name = random.choice(NAMES).format(stem=stem, n=n) + "".join(path.suffixes)
    copy = ROOT / name
    copy.write_bytes(path.read_bytes())
    stamp(copy)

# one forgotten recording: sparse, so it does not really fill the disk
big = ROOT / "meeting_recording_untitled.mp4"
with big.open("wb") as f:
    f.truncate(1_900_000_000)
stamp(big)

# a folder sorted long ago, with names that also exist at the top level
(ROOT / "documents").mkdir()
for path in originals[:3]:
    old = ROOT / "documents" / path.name
    old.write_bytes(random.randbytes(25 * KB))
    stamp(old)

print(sum(p.is_file() for p in ROOT.rglob("*")), "files written to downloads/")
