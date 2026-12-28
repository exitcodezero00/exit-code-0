import json
from pathlib import Path

from pypdf import PdfReader

pages = []
for path in sorted(Path("docs").glob("*.pdf")):
    reader = PdfReader(path)
    for number, page in enumerate(reader.pages, 1):
        pages.append({"file": path.name, "page": number, "text": page.extract_text()})
    print(f"{path.name:28} {len(reader.pages)} pages")

Path("pages.json").write_text(json.dumps(pages))
print(f"{len(pages)} pages saved to pages.json")
print("-" * 40)
print(pages[0]["file"], "page", pages[0]["page"])
print(pages[0]["text"][:240])
