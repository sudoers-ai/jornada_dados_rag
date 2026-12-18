**Dica 3: como resolver.** Filtre a consulta de `chamados.chunks` para trazer só os
pedaços vigentes, por exemplo:

```sql
WHERE status = 'ativo'
  AND versao = (SELECT max(versao) FROM chamados.chunks c2
                WHERE c2.doc_chave = chamados.chunks.doc_chave AND c2.status = 'ativo')
```
