#!/usr/bin/env bash
# Passage final de la vidéo 10-rag : chaque commande montrée à l'écran tourne ici pour de vrai,
# dans un conteneur Debian vierge (aucun Python au départ), sur CPU, sans clé d'API.
# Pour chaque étape : sorties/<nom>.cmd (la commande) et sorties/<nom>.txt (sa sortie réelle).
# Le volume ec0_rag_ollama garde Ollama et les modèles entre deux passages (facultatif).
#   docker run --rm -v <projet>:/src:ro -v <projet>/sorties:/out -v ec0_rag_ollama:/root/.ollama \
#     debian:bookworm-slim bash /src/demo.sh
set -u
export DEBIAN_FRONTEND=noninteractive
TIMEFORMAT='real    %3lR'
apt-get update -qq >/dev/null && apt-get install -y -qq curl ca-certificates zstd >/dev/null
rm -f /out/*.cmd /out/*.txt
mkdir -p /out/projet

rec() {
  local name=$1; shift
  printf '%s\n' "$*" > "/out/$name.cmd"
  eval "$*" > "/out/$name.txt" 2>&1
  echo "=== $name: \$ $*"; cat "/out/$name.txt"
}
take() { for f in "$@"; do cp "/src/$f" . && chmod 644 "$f"; done; }

cd /root
curl -LsSf https://astral.sh/uv/install.sh | sh >/dev/null 2>&1
export PATH="/root/.local/bin:$PATH"
export FASTEMBED_CACHE_PATH=/root/.ollama/fastembed  # gardé dans le volume

# --- Ollama : installateur officiel, ou copie CPU gardée dans le volume
cache=/root/.ollama/app
if [ -f "$cache/ok" ]; then
  cp -a "$cache/bin/ollama" /usr/local/bin/ && cp -a "$cache/lib/ollama" /usr/local/lib/
else
  curl -fsSL https://ollama.com/install.sh | sh >/dev/null 2>&1
  rm -rf "$cache" && mkdir -p "$cache/bin" "$cache/lib"
  cp -a /usr/local/bin/ollama "$cache/bin/" && cp -a /usr/local/lib/ollama "$cache/lib/"
  rm -rf "$cache"/lib/ollama/cuda_* "$cache"/lib/ollama/vulkan && touch "$cache/ok"
fi

# --- installation
rec init 'uv init --no-package --python 3.14 askpdf'
cd askpdf
rec add 'uv add -q pypdf fastembed numpy ollama fpdf2 && uv tree --depth 1'
take gen_pdfs.py
rec gen 'uv run gen_pdfs.py'
rec serve 'ollama serve > ollama.log 2>&1 &'
sleep 5
ollama pull granite4.1:3b >/dev/null 2>&1
rec model 'ollama list | cut -c1-44'
# modèle d'embeddings téléchargé hors écran (barres de progression)
uv run python -c "from fastembed import TextEmbedding as T
T('BAAI/bge-small-en-v1.5')" >/dev/null 2>&1

# --- étape 1 : le texte de chaque page
take step1_extract.py
rec step1 'uv run step1_extract.py'

# --- étape 2 : les morceaux
take step2_chunks.py
rec step2 'uv run step2_chunks.py'

# --- étape 3 : recherche par le sens
take step3_search.py
rec step3 'uv run step3_search.py'

# --- étape 4 : la réponse, avec ses sources
take step4_ask.py
rec step4 'time uv run step4_ask.py'
rec puppy 'uv run step4_ask.py "Can my puppy stay in the flat?"'

# --- étape 5 : les limites et les surprises
take step5_limits.py
rec step5 'uv run step5_limits.py'

# --- versions et fichiers finaux
{ uv --version; uv run python --version; ollama --version;
  uv run python -c "from importlib.metadata import version as v
for p in ['pypdf', 'fastembed', 'numpy', 'ollama', 'fpdf2']: print(p, v(p))";
  ollama list; nproc; date -u; } > /out/versions.txt 2>&1
cp -r pyproject.toml uv.lock .python-version *.py docs /out/projet/
echo DONE
