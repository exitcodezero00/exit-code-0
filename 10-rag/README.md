# RAG in 10 minutes — ask questions to your own PDFs

Code for video 10. Everything runs on your machine: no API key, no cloud.

Install [Ollama](https://ollama.com/), then:

```bash
ollama pull granite4.1:3b     # about 2 GB, once
uv run gen_pdfs.py            # six fake PDFs -> docs/

uv run step1_extract.py       # step 1: get the text out
uv run step2_chunks.py        # step 2: cut the pages into chunks
uv run step3_search.py        # step 3: search by meaning
uv run step4_ask.py "Can my puppy stay in the flat?"   # step 4: the answer, with its sources
uv run step5_limits.py        # step 5: two difficult questions
```

Run the steps in order: each one uses the files of the previous ones. Answers can be worded differently on your
machine: always check the source.

`demo.sh` is the exact script that produced every terminal output in the video, run in a fresh
`debian:bookworm-slim` container (no Python). The volume keeps the models between two runs:

```bash
mkdir -p out && docker run --rm -v "$PWD:/src:ro" -v "$PWD/out:/out" -v ollama:/root/.ollama debian:bookworm-slim bash /src/demo.sh
```

Models: granite4.1:3b (Apache 2.0) and BAAI/bge-small-en-v1.5 (MIT).
Tested with uv 0.14.0, Python 3.14.11, pypdf 7.4.2, fastembed 0.10.0, numpy 2.5.5 (December 28, 2026).
