# O assistente repete a mesma resposta

**De:** Diego, da Engenharia de Dados

> Reclamaram que o assistente, ao responder sobre troca, mostra o mesmo trecho da
> política duas vezes, e deixa de fora outras respostas úteis. O indexador é o
> `chamados/j2.py`. Parece que algum documento entrou repetido no índice. Arrume.

**Está resolvido quando:** não há pedaço repetido no índice, as duas versões da política de troca continuam lá, e a pergunta sobre troca ainda acha a política.

## Como resolver

1. Rode o indexador e veja quantos pedaços ele indexou: `make rodar f=chamados/j2.py`
2. Confira: `make conferir c=j2`.
3. Corrija o `chamados/j2.py` e rode de novo.

Dica: olhe os nomes dos arquivos em `fonte.arquivos` — há um que termina em `_copia`.
