#!/usr/bin/env bash
# Carrega a foto fixa do corpus (schema fonte). --limpar tambem apaga o schema aluno.
set -euo pipefail
cd /app
if [ "${1:-}" = "--limpar" ]; then
  python -W ignore carga/carregar.py --limpar
else
  python -W ignore carga/carregar.py
fi
