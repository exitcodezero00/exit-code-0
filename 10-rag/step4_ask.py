import sys
import textwrap

import ollama

from step3_search import search

RULES = """Answer in one or two sentences, using only the sources below.
The question may use other words than the sources: read them carefully.
If two sources disagree, give both values and name both sources.
If the sources do not contain the answer, reply exactly: I don't know."""


def ask(question):
    found = search(question, top=4)
    sources = "\n\n".join(f"[{c['file']} p.{c['page']}] {c['text']}" for _, c in found)
    reply = ollama.generate(
        model="granite4.1:3b",
        prompt=f"{RULES}\n\n{sources}\n\nQuestion: {question}",
        options={"temperature": 0, "seed": 42},
        keep_alive=0,  # reload each time: same question, same answer
    )
    print(f"Q: {question}")
    print(textwrap.fill(f"A: {reply.response.strip()}", 90))
    for score, c in found:
        print(f"   source {score:.2f}  {c['file']} p.{c['page']}")


if __name__ == "__main__":
    ask(" ".join(sys.argv[1:]) or "Can I rent my flat to tourists?")
