#!/usr/bin/env bash
# Dernière étape de la vidéo 05-mcp, sur le PC (l'assistant a besoin d'un compte, donc pas dans le conteneur).
# Même code et même base que le passage final du conteneur (sorties/projet).
#   bash demo_assistant.sh <dossier de travail vide>
set -eu
here=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$1/expenses" && cp -r "$here"/sorties/projet/. "$1/expenses/" && cp "$here/ask.sh" "$1/expenses/" && cd "$1/expenses"
: "${UV_PYTHON:?chemin d un Python 3.15.3 (le uv 0.9.22 du PC prendrait une alpha)}"; export UV_PYTHON
uv sync -q
rec() { printf '%s\n' "$2" > "$here/sorties/$1.cmd"; eval "$2" > "$here/sorties/$1.txt" 2>&1 < /dev/null; echo "=== $1"; cat "$here/sorties/$1.txt"; }
rec mcp_json 'cat mcp.json'
rec question 'cat question.txt'
rec ask 'bash ask.sh'
{ claude --version; uv run python --version; date -u; } > "$here/sorties/versions_assistant.txt"
