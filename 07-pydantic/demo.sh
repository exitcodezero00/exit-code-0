#!/usr/bin/env bash
# Passage final de la vidéo 07-pydantic : chaque commande montrée à l'écran tourne ici pour de vrai,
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
rec init 'uv init --no-package signups'
cd signups
rec add 'uv add "pydantic[email]"'
cp /src/gen_signups.py . && chmod 644 gen_signups.py
rec gen 'uv run gen_signups.py'
rec head 'head -n 1 signups.jsonl | uv run python -m json.tool'

# --- étape 1 : un premier BaseModel
cp /src/step1_model.py . && chmod 644 step1_model.py
rec step1 'uv run step1_model.py'

# --- étape 2 : les règles
cp /src/step2_rules.py . && chmod 644 step2_rules.py
rec step2 'uv run step2_rules.py'

# --- étape 3 : modèles imbriqués et listes
cp /src/step3_nested.py . && chmod 644 step3_nested.py
rec step3 'uv run step3_nested.py'

# --- étape 4 : les 10 000 lignes et le rapport d'erreurs
cp /src/step4_report.py . && chmod 644 step4_report.py
rec step4 'time uv run step4_report.py'

# --- étape 5 : export, mode strict, puis les surprises
cp /src/step5_export.py . && chmod 644 step5_export.py
rec step5 'uv run step5_export.py'
rec clean 'head -n 20 clean.json'

# --- versions et fichiers finaux
{ uv --version; uv run python --version;
  uv run python -c "import pydantic, pydantic_core, email_validator as e; print('pydantic', pydantic.__version__); print('pydantic-core', pydantic_core.__version__); print('email-validator', e.__version__)";
  nproc; date -u; } > /out/versions.txt 2>&1
cp pyproject.toml uv.lock .python-version *.py /out/projet/
echo DONE
