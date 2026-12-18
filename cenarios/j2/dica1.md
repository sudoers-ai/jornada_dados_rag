**Dica 1: onde olhar.** No `make psql`:
`SELECT doc_chave, versao, count(*) FROM chamados.indice GROUP BY 1,2 ORDER BY 1,2;`.
Algum par (documento, versão) aparece com o dobro de pedaços?
