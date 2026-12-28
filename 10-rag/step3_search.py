import json
import re
from pathlib import Path

import numpy as np
from fastembed import TextEmbedding

chunks = json.loads(Path("chunks.json").read_text())
model = TextEmbedding("BAAI/bge-small-en-v1.5")
vectors = np.array(list(model.embed([c["text"] for c in chunks])))


def search(question, top=3):
    query = next(model.query_embed(question))
    scores = vectors @ query  # vectors have length 1: this is the cosine
    return [(scores[i], chunks[i]) for i in np.argsort(-scores)[:top]]


def keyword_search(question, top=3):
    words = set(re.findall(r"\w{3,}", question.lower())) - {"can", "the", "with"}
    hits = [(len(words & set(re.findall(r"\w+", c["text"].lower()))), c) for c in chunks]
    return sorted(hits, key=lambda hit: -hit[0])[:top]


def show(title, results):
    print(f"\n{title}")
    for score, c in results:
        print(f"  {score:.2f}  {c['file']} p.{c['page']}: {c['text'][:45]}...")


if __name__ == "__main__":
    question = "Can my puppy stay in the flat?"
    print(f"{len(vectors)} vectors of {vectors.shape[1]} numbers")
    print(f"Question: {question}")
    show("Keyword search (words in common)", keyword_search(question))
    show("Search by meaning (cosine similarity)", search(question))
