#!/usr/bin/env bash
# Passage final de la vidéo 06-python315 : chaque commande montrée à l'écran tourne ici pour de vrai,
# dans un conteneur Debian vierge (aucun Python au départ).
# Pour chaque étape : sorties/<nom>.cmd (la commande) et sorties/<nom>.txt (sa sortie réelle).
#   docker run --rm -v <projet>:/src:ro -v <projet>/sorties:/out debian:bookworm-slim bash /src/demo.sh
set -u
export DEBIAN_FRONTEND=noninteractive
export NO_COLOR=1 PYTHON_COLORS=0 UV_NO_PROGRESS=1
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

# exécutions à blanc (non montrées) : les temps enregistrés sont des temps « à chaud »
warm() { for _ in 1 2; do "$@" >/dev/null 2>&1; done; }
copy() { cp "/src/$1" . && chmod 644 "$1"; }

cd /root
curl -LsSf https://astral.sh/uv/install.sh | sh >/dev/null 2>&1
export PATH="/root/.local/bin:$PATH"
uv python install 3.15 >/dev/null 2>&1
# cache uv rempli à l'avance (non montré) : pas de lignes de téléchargement à l'écran
uv venv -p 3.15 /tmp/warm >/dev/null 2>&1
uv pip install -p /tmp/warm pandas matplotlib >/dev/null 2>&1

# --- installation
rec init 'uv init --no-package --python 3.15 orders'
cd orders
rec add 'uv add pandas matplotlib'
copy gen_orders.py
rec gen 'uv run gen_orders.py'
rec head 'head -n 4 orders.csv'
copy report.py
rec report 'uv run report.py'
warm .venv/bin/python report.py --help

# --- étape 1 : lazy import (PEP 810)
rec help_before 'time .venv/bin/python report.py --help'
copy step1_lazy.py
warm .venv/bin/python step1_lazy.py --help
rec diff_lazy 'diff report.py step1_lazy.py | head -n 6'
rec help_after 'time .venv/bin/python step1_lazy.py --help'
warm .venv/bin/python -X lazy_imports=all report.py --help
rec help_flag 'time .venv/bin/python -X lazy_imports=all report.py --help'
# surprise 1 : un import paresseux ne fait que déplacer l'erreur
copy step1_missing.py
rec missing_help 'uv run step1_missing.py --help'
rec missing_use 'uv run step1_missing.py --table'

# --- étape 2 : le profileur par échantillonnage (PEP 799)
# surprise 2 : la ligne accusée n'est pas celle qu'on soupçonne
rec profile 'uv run python -m profiling.sampling run --blocking -r 200hz --no-summary step1_lazy.py | grep -E "Captured|ime \(|step1"'
copy step2_fast.py
rec diff_cache 'diff step1_lazy.py step2_fast.py'
warm .venv/bin/python step1_lazy.py
rec time_before 'time .venv/bin/python step1_lazy.py > before.txt'
warm .venv/bin/python step2_fast.py
rec time_after 'time .venv/bin/python step2_fast.py > after.txt'
rec same 'diff before.txt after.txt && echo identical'
rec profile_after 'uv run python -m profiling.sampling run --blocking -r 200hz --no-summary step2_fast.py | grep -E "Captured|ime \(|step2"'

# --- étape 3 : frozendict (PEP 814)
rec unhashable 'uv run python -c "from functools import cache; cache(len)({\"vat\": 20})"'
rec hashable 'uv run python -c "d = frozendict(vat=20); print({d: \"ok\"}[d], hash(d) == hash(d.copy()))"'
copy step3_frozen.py
rec step3 'uv run step3_frozen.py'

# --- étape 4 : sentinel (PEP 661)
copy step4_sentinel.py
rec step4 'uv run step4_sentinel.py'

# --- étape 5 : dépaquetage dans les compréhensions (PEP 798), version finale
rec unpack 'uv run python -c "print([*row for row in [[1, 2], [3]]], {**d for d in [{\"a\": 1}, {\"a\": 2}]})"'
copy step5_final.py
rec step5 'uv run step5_final.py'
rec step5_none 'uv run step5_final.py --no-discount | head -n 3'
rec same_final 'diff after.txt <(.venv/bin/python step5_final.py | grep ^2025 | cut -c1-20) && echo identical'
rec chart 'uv run step5_final.py --help; uv run step2_fast.py --chart > /dev/null; ls -lh sales.png'

# --- versions et fichiers finaux
{ uv --version; uv run python --version;
  uv run python -c "import pandas, matplotlib as m; print('pandas', pandas.__version__); print('matplotlib', m.__version__)";
  nproc; date -u; } > /out/versions.txt 2>&1
cp pyproject.toml uv.lock .python-version *.py /out/projet/
echo DONE
