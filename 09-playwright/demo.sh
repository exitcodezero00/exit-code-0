#!/usr/bin/env bash
# Passage final de la vidéo 09-playwright : chaque commande montrée à l'écran tourne ici pour de vrai,
# dans un conteneur Debian vierge (aucun Python au départ).
# Pour chaque étape : sorties/<nom>.cmd (la commande) et sorties/<nom>.txt (sa sortie réelle).
# Les captures d'écran sont de vraies captures Chromium de la boutique locale (sorties/shots/*.png).
#   docker run --rm -v <projet>:/src:ro -v <projet>/sorties:/out debian:bookworm-slim bash /src/demo.sh
set -u
export DEBIAN_FRONTEND=noninteractive
TIMEFORMAT='real    %3lR'
# libatomic1 : requis par le pilote Node de Playwright, absent de l'image slim
apt-get update -qq >/dev/null && apt-get install -y -qq curl ca-certificates libatomic1 >/dev/null
rm -rf /out/*.cmd /out/*.txt /out/shots
mkdir -p /out/projet/shop /out/shots

rec() {
  local name=$1; shift
  printf '%s\n' "$*" > "/out/$name.cmd"
  eval "$*" > "/out/$name.txt" 2>&1
  echo "=== $name: \$ $*"; cat "/out/$name.txt"
}

cd /root
curl -LsSf https://astral.sh/uv/install.sh | sh >/dev/null 2>&1
export PATH="/root/.local/bin:$PATH"

# --- installation (Chromium et ses paquets système : sortie trop longue pour l'écran)
rec init 'uv init --no-package pricewatch'
cd pricewatch
rec add 'uv add playwright pytest-playwright'
uv run playwright install --with-deps chromium > /root/install.log 2>&1 || tail -n 30 /root/install.log
mkdir shop
cp /src/gen_shop.py . && chmod 644 gen_shop.py
cp /src/shop/index.html /src/shop/app.js /src/shop/style.css shop/ && chmod 644 shop/*
rec gen 'uv run gen_shop.py'
rec serve 'uv run python -m http.server -d shop > server.log 2>&1 &'
curl -s --retry 20 --retry-delay 1 --retry-connrefused -o /dev/null http://localhost:8000
rec source 'curl -s localhost:8000 | grep -B1 -A1 "<main"'

# --- étape 1 : ouvrir la page (HTTP simple contre vrai navigateur)
cp /src/step1_open.py . && chmod 644 step1_open.py
rec step1 'uv run step1_open.py'

# --- étape 2 : les locators et l'attente automatique
cp /src/step2_filter.py . && chmod 644 step2_filter.py
rec step2 'uv run step2_filter.py'

# --- étape 3 : la pagination et le CSV
cp /src/step3_pages.py . && chmod 644 step3_pages.py
rec step3 'uv run step3_pages.py'
rec csv 'head -n 6 prices.csv'
rec wc_csv 'wc -l prices.csv'

# --- étape 4 : les tests et la trace
cp /src/test_shop.py . && chmod 644 test_shop.py
cat /src/pytest_cfg.toml >> pyproject.toml
rec pytest_cfg 'tail -n 3 pyproject.toml'
rec step4 'uv run pytest -q --tracing on'
rec trace 'ls test-results/*'

# --- étape 5 : le rapport et les surprises
cp /src/step5_report.py . && chmod 644 step5_report.py
rec step5 'uv run step5_report.py'

# --- versions et fichiers finaux
{ uv --version; uv run python --version;
  uv run python -c "from importlib.metadata import version as v; [print(p, v(p)) for p in ('playwright', 'pytest-playwright', 'pytest')]";
  uv run python -c "from playwright.sync_api import sync_playwright as s; p = s().start(); b = p.chromium.launch(); print('chromium', b.version); b.close(); p.stop()";
  nproc; date -u; } > /out/versions.txt 2>&1
cp shots/*.png /out/shots/
cp pyproject.toml uv.lock .python-version *.py prices.csv /out/projet/
cp shop/* /out/projet/shop/
echo DONE
