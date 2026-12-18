**Dica 1: onde olhar.** No `make psql`:
`SELECT doc_chave, versao, status FROM chamados.chunks GROUP BY 1,2,3 ORDER BY 1,2;`.
Qual documento está `arquivado`? Qual documento tem mais de uma `versao`?
