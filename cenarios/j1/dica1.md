**Dica 1: onde olhar.** Rode `make rodar f=chamados/j1.py` e veja quantos pedaços
ele indexou. Depois, no `make psql`:
`SELECT DISTINCT doc_chave FROM chamados.indice;`. Qual documento não aparece na lista?
