#!/usr/bin/env bash
# Para tudo e APAGA o banco (o volume). Os notebooks e o seu codigo continuam.
set -uo pipefail
V="\033[92m"; A="\033[93m"; R="\033[91m"; N="\033[1m"; F="\033[0m"
if [ "${SIM:-}" != "1" ]; then
  echo -e "${A}Isto apaga o banco (documentos, pedacos e indice vetorial).${F}"
  echo -e "Os notebooks e o seu codigo NAO sao apagados."
  read -r -p "Tem certeza? digite SIM: " r
  [ "$r" = "SIM" ] || { echo "cancelado."; exit 0; }
fi
docker compose down -v
echo -e "${V}✅ Banco apagado.${F} Para recomecar: ${N}make subir${F}"
