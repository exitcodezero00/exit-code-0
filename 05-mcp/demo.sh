#!/usr/bin/env bash
# Passage final de la vidéo 05-mcp (partie conteneur) : chaque commande montrée tourne ici pour de vrai,
# dans un conteneur Debian vierge. La dernière étape (vrai assistant) est dans demo_assistant.sh.
#   docker run --rm -v <projet>:/src:ro -v <projet>/sorties:/out debian:bookworm-slim bash /src/demo.sh
set -u
export DEBIAN_FRONTEND=noninteractive
TIMEFORMAT='real    %3lR'
apt-get update -qq >/dev/null && apt-get install -y -qq curl ca-certificates >/dev/null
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

# --- installation
rec init 'uv init --no-package expenses'
cd expenses
rec add 'uv add mcp'
take gen_expenses.py db.py
rec gen 'uv run gen_expenses.py'

# --- étape 1 : un premier outil
take server1.py client1.py
rec step1 'uv run client1.py'

# --- étapes 2 et 3 : résultats structurés, ressource, prompt
take server.py client.py mcp.json question.txt show_calls.py
rec step3 'uv run client.py'

# --- étape 4 : les tests
take test_server.py
rec add_dev 'uv add --dev pytest'
rec test 'uv run pytest -q'
rec wc 'wc -l db.py server.py'

# --- versions et fichiers finaux
{ uv --version; uv run python --version; uv run python -c "from importlib.metadata import version as v; print('mcp', v('mcp')); print('pytest', v('pytest'))";
  nproc; date -u; } > /out/versions.txt 2>&1
cp pyproject.toml uv.lock .python-version *.py expenses.db mcp.json question.txt /out/projet/
echo DONE
