#!/usr/bin/env bash
# Passage final de la vidéo 04-duckdb : chaque commande montrée à l'écran tourne ici pour de vrai,
# dans un conteneur Debian vierge (aucun Python au départ).
# Pour chaque étape : sorties/<nom>.cmd (la commande) et sorties/<nom>.txt (sa sortie réelle).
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

cd /root
curl -LsSf https://astral.sh/uv/install.sh | sh >/dev/null 2>&1
export PATH="/root/.local/bin:$PATH"

# --- installation
rec init 'uv init --no-package bikes'
cd bikes
rec add 'uv add duckdb pandas'
cp /src/gen_trips.py . && chmod 644 gen_trips.py
rec gen 'time uv run gen_trips.py'
rec head 'head -n 4 trips.csv'

# --- étape 1 : SQL directement sur le CSV
cp /src/step1_csv.py . && chmod 644 step1_csv.py
rec step1 'uv run step1_csv.py'

# --- étape 2 : Parquet
cp /src/step2_parquet.py . && chmod 644 step2_parquet.py
rec step2 'uv run step2_parquet.py'

# --- étape 3 : pandas
cp /src/step3_pandas.py . && chmod 644 step3_pandas.py
rec step3 'uv run step3_pandas.py'

# --- étape 4 : un fichier de base de données
cp /src/step4_database.py . && chmod 644 step4_database.py
rec step4 'uv run step4_database.py'
rec ls 'ls -lh trips.csv trips.parquet trips.duckdb'

# --- étape 5 : fonctions de fenêtre, puis les surprises
cp /src/step5_report.py . && chmod 644 step5_report.py
rec step5 'uv run step5_report.py'

# --- versions et fichiers finaux
{ uv --version; uv run python --version;
  uv run python -c "import duckdb, pandas; print('duckdb', duckdb.__version__); print('pandas', pandas.__version__)";
  nproc; date -u; } > /out/versions.txt 2>&1
cp pyproject.toml uv.lock .python-version *.py /out/projet/
echo DONE
