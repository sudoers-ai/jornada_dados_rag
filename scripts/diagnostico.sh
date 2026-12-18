#!/usr/bin/env bash
# Junta o que o instrutor precisa para te ajudar. Cole a saida no chat.
set -uo pipefail
echo "=== versao ==="; docker --version; docker compose version 2>/dev/null
echo "=== containers ==="; docker compose ps -a 2>/dev/null
echo "=== portas (.env) ==="; cat .env 2>/dev/null
echo "=== logs postgres (fim) ==="; docker logs --tail 20 jornada_dados_rag_postgres 2>&1
echo "=== logs jupyter (fim) ==="; docker logs --tail 20 jornada_dados_rag_jupyter 2>&1
echo "=== memoria ==="; docker stats --no-stream --format 'table {{.Name}}\t{{.MemUsage}}' 2>/dev/null
