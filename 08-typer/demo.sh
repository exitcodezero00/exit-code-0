#!/usr/bin/env bash
# Passage final de la vidéo 08-typer : chaque commande montrée à l'écran tourne ici pour de vrai,
# dans un conteneur Debian vierge (aucun Python au départ).
# Pour chaque étape : sorties/<nom>.cmd (la commande) et sorties/<nom>.txt (sa sortie réelle).
#   docker run --rm -v <projet>:/src:ro -v <projet>/sorties:/out debian:bookworm-slim bash /src/demo.sh
set -u
export DEBIAN_FRONTEND=noninteractive
export NO_COLOR=1 COLUMNS=90 TERMINAL_WIDTH=90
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
rec init 'uv init --no-package tidy'
cd tidy
rec add 'uv add typer'
cp /src/gen_downloads.py . && chmod 644 gen_downloads.py
rec gen 'uv run gen_downloads.py'
rec ls_messy 'ls downloads | head -n 12'

# --- étape 1 : d'un script à une commande
cp /src/step1_script.py . && chmod 644 step1_script.py
rec step1_script 'uv run step1_script.py downloads 3'
rec step1_crash 'uv run step1_script.py downloads three; echo "exit code: $?"'
cp /src/step1_typer.py . && chmod 644 step1_typer.py
rec step1_help 'uv run step1_typer.py --help'
rec step1_run 'uv run step1_typer.py downloads --top 3'
rec step1_bad 'uv run step1_typer.py downloads --top three; echo "exit code: $?"'

# --- étape 2 : commandes et options
mkdir tidy
cp /src/tidy/__init__.py /src/tidy/kinds.py /src/tidy/scan.py tidy/ && chmod 644 tidy/*.py
rec step2_kinds 'cat tidy/kinds.py'
rec step2_help 'uv run python -m tidy.scan --help'
rec step2_scanhelp 'uv run python -m tidy.scan scan --help'
rec step2_scan 'uv run python -m tidy.scan scan downloads'
rec step2_sort 'uv run python -m tidy.scan scan downloads -s count'
rec step2_bad 'uv run python -m tidy.scan scan nowhere; echo "exit code: $?"'

# --- étape 3 : déplacer sans rien perdre
cp /src/tidy/move.py tidy/ && chmod 644 tidy/move.py
FINGERPRINT='find downloads -type f -exec sha256sum {} + | cut -c1-64 | sort | sha256sum'
rec step3_before 'find downloads -type f | wc -l'
rec step3_hash_before "$FINGERPRINT"
rec step3_dry 'uv run python -m tidy.move move downloads'
rec step3_dry_check 'ls downloads | wc -l'
rec step3_apply 'uv run python -m tidy.move move downloads --apply'
rec step3_ls 'ls downloads'
rec step3_after 'find downloads -type f | wc -l'
rec step3_hash_after "$FINGERPRINT"

# --- étape 4 : les tests
rec step4_add 'uv add --dev pytest'
cp /src/test_tidy.py . && chmod 644 test_tidy.py
rec step4_test 'uv run pytest -v; echo "exit code: $?"'

# --- étape 5 : une vraie commande, puis les surprises
cp /src/tidy/report.py tidy/ && chmod 644 tidy/report.py
cp /src/install.toml . && chmod 644 install.toml
rec step5_toml 'cat install.toml'
rec step5_append 'cat install.toml >> pyproject.toml'
rec step5_install 'uv tool install .'
cd /tmp
rec step5_which 'which tidy'
rec step5_help 'tidy --help'
rec step5_scan 'tidy scan ~/tidy/downloads; echo "exit code: $?"'
rec step5_duplicates 'tidy duplicates ~/tidy/downloads'
rec step5_biggest 'tidy biggest ~/tidy/downloads'
cd /root/tidy

# --- versions et fichiers finaux
{ uv --version; uv run python --version;
  uv run python -c "from importlib.metadata import version as v
for p in ('typer', 'rich', 'pytest'): print(p, v(p))";
  uv tool list; nproc; date -u; } > /out/versions.txt 2>&1
mkdir -p /out/projet/tidy
cp pyproject.toml uv.lock .python-version README.md *.py install.toml /out/projet/
cp tidy/*.py /out/projet/tidy/
echo DONE
