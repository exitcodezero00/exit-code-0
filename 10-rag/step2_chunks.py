import json
import textwrap
from pathlib import Path

SIZE, OVERLAP = 60, 15  # in words

chunks = []
pages = json.loads(Path("pages.json").read_text())
for page in pages:
    words = page["text"].split()
    for start in range(0, len(words) - OVERLAP, SIZE - OVERLAP):
        text = " ".join(words[start : start + SIZE])
        chunks.append({"file": page["file"], "page": page["page"], "text": text})

Path("chunks.json").write_text(json.dumps(chunks))
print(f"{len(pages)} pages -> {len(chunks)} chunks of {SIZE} words max")

for chunk in chunks[1:3]:
    print(f"\n--- {chunk['file']} page {chunk['page']}")
    print(textwrap.fill(chunk["text"], 80))
