#!/usr/bin/env bash
# Carrega a foto fixa do corpus (schema fonte). --limpar tambem apaga o schema aluno;
# --se-preciso (make subir) nao recarrega o que ja esta no banco.
set -euo pipefail
cd /app
python -W ignore carga/carregar.py "$@"
