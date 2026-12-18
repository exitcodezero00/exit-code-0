#!/usr/bin/env bash
# Passage final de la vidéo 03-textual : chaque commande montrée à l'écran tourne ici pour de vrai,
# dans un conteneur Debian vierge (aucun Python au départ).
# Pour chaque étape : sorties/<nom>.cmd (la commande) et sorties/<nom>.txt (sa sortie réelle).
# Les écrans de l'app sont de vraies captures Textual (run_test + save_screenshot, SVG -> PNG).
#   docker run --rm -v <projet>:/src:ro -v <projet>/sorties:/out debian:bookworm-slim bash /src/demo.sh
set -u
export DEBIAN_FRONTEND=noninteractive
TIMEFORMAT='real    %3lR'
apt-get update -qq >/dev/null
apt-get install -y -qq curl ca-certificates librsvg2-bin fonts-dejavu-core fonts-noto-core >/dev/null
rm -rf /out/*.cmd /out/*.txt /out/shots
mkdir -p /out/projet /out/shots

rec() {
  local name=$1; shift
  printf '%s\n' "$*" > "/out/$name.cmd"
  eval "$*" > "/out/$name.txt" 2>&1
  echo "=== $name: \$ $*"; cat "/out/$name.txt"
}

# shot <nom> <module> [touches...] : l'app tourne sans terminal, Textual capture son écran
shot() {
  local name=$1; shift
  rec "shot_$name" "uv run shoot.py $name $*"
  sed -i 's/<svg /<svg xml:space="preserve" /' "$name.svg"   # rsvg : garder les espaces
  rsvg-convert -z 2 -b '#0F1117' -o "/out/shots/$name.png" "$name.svg"
  cp "$name.svg" /out/shots/
}

cd /root
curl -LsSf https://astral.sh/uv/install.sh | sh >/dev/null 2>&1
export PATH="/root/.local/bin:$PATH"

# --- installation
rec init 'uv init --no-package logviewer'
cd logviewer
rec add 'uv add textual'
cp /src/gen_logs.py /src/logs.py /src/shoot.py . && chmod 644 *.py
rec gen 'uv run gen_logs.py'
rec head 'head -n 6 logs.csv'

# --- étape 1 : la première app
cp /src/hello.py . && chmod 644 hello.py
shot hello hello

# --- étape 2 : un tableau de 5 000 lignes
cp /src/table.py . && chmod 644 table.py
shot table table

# --- étape 3 : le style (CSS)
cp /src/app.py /src/app.tcss . && chmod 644 app.py app.tcss
shot app app
shot palette app ctrl+p

# --- étape 4 : le filtre en direct
shot checkout app c h e c k o u t
shot cleared app c h e c k o u t escape

# --- étape 5 : les tests, puis les surprises
cp /src/test_app.py . && chmod 644 test_app.py
rec add_dev 'uv add --dev pytest pytest-asyncio'
cat /src/pytest_cfg.toml >> pyproject.toml
rec pytest_cfg 'tail -n 3 pyproject.toml'
rec test 'uv run pytest -q'
shot errors app 5 0 0
shot bot app w p - l o g i n
rec wc 'wc -l hello.py table.py app.py app.tcss logs.py test_app.py'

# --- versions et fichiers finaux
{ uv --version; uv run python --version; uv run python -c "from importlib.metadata import version; print('textual', version('textual'))";
  uv run pytest --version; nproc; date -u; } > /out/versions.txt 2>&1
cp pyproject.toml uv.lock .python-version *.py app.tcss /out/projet/
echo DONE
