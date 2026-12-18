#!/usr/bin/env bash
# Passage final de la vidéo 02-uv : chaque commande montrée à l'écran tourne ici pour de vrai,
# dans un conteneur Debian vierge (aucun Python, aucun uv au départ).
# Pour chaque étape : sorties/<nom>.cmd (la commande) et sorties/<nom>.txt (sa sortie réelle).
#   docker run --rm -v <projet>:/src:ro -v <projet>/sorties:/out debian:bookworm-slim bash /src/demo.sh
set -u
export DEBIAN_FRONTEND=noninteractive PIP_DISABLE_PIP_VERSION_CHECK=1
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

cd /root
# --- installation
rec install 'curl -LsSf https://astral.sh/uv/install.sh | sh'
export PATH="/root/.local/bin:$PATH"
rec version 'uv --version'

# --- étape 1 : les versions de Python
rec py_install 'uv python install 3.13'
rec py_list 'uv python list --only-installed'
rec py_312 'uv run --python 3.12 python --version'

# --- étape 2 : un projet
rec init 'uv init --no-package deps-report'
cd deps-report
rec ls 'ls -A'
rec pyproject 'cat pyproject.toml'
rec run_hello 'uv run main.py'
rec add 'uv add httpx rich'
rec pyproject_deps 'cat pyproject.toml'
cp /src/main.py main.py && chmod 644 main.py
rec run_report 'uv run main.py'

# --- étape 3 : la course pip / uv (cache vide des deux côtés)
mkdir -p /root/race && cd /root/race && cp /src/requirements.txt .
rec race_reqs 'cat requirements.txt'
rec pip_venv 'python3.13 -m venv .venv-pip'
source .venv-pip/bin/activate
pip cache purge >/dev/null 2>&1
rec pip_install 'time pip install -q -r requirements.txt'
deactivate
python3.13 -m venv .venv-pip2 && source .venv-pip2/bin/activate
rec pip_warm 'time pip install -q -r requirements.txt'
deactivate
uv cache clean >/dev/null 2>&1
rec uv_venv 'uv venv'
rec uv_install 'time uv pip install -q -r requirements.txt'
rm -rf .venv && uv venv -q
rec uv_warm 'time uv pip install -q -r requirements.txt'

# --- étape 4 : le fichier de verrouillage
cd /root/deps-report
rec lock_head 'head -n 12 uv.lock'
rec tree 'uv tree'
rec rm_venv 'rm -rf .venv'
rec sync 'time uv sync'

# --- étape 5 : scripts et outils
cd /root
cp /src/stars.py stars.py && chmod 644 stars.py
rec script_add 'uv add --script stars.py httpx rich'
rec script_head 'head -n 7 stars.py'
rec script_run 'uv run stars.py'
rec uvx 'uvx ruff check stars.py'
rec tool_install 'uv tool install ruff'
rec ruff_version 'ruff --version'

# --- versions et fichiers finaux
{ uv --version; uv run --python 3.13 python --version; /root/race/.venv-pip/bin/pip --version; nproc; date -u; } > /out/versions.txt 2>&1
cp /root/deps-report/pyproject.toml /root/deps-report/uv.lock /root/deps-report/.python-version /root/deps-report/main.py /out/projet/
cp /root/stars.py /out/projet/stars.py
echo DONE
