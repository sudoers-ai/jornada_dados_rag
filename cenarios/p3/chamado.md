# O índice do assistente dobra a cada madrugada

**De:** Gustavo, da Engenharia de Dados

> A rotina que reindexa o assistente roda toda madrugada. Reparei que o índice
> cresce todo dia, mesmo quando nenhum documento muda: os mesmos pedaços aparecem
> repetidos, e a busca fica mais lenta e confusa. O indexador é o
> `chamados/p3.py`. Faça a reindexação ser incremental.

**Está resolvido quando:** rodar o indexador duas vezes não duplica nada, os pedaços que não mudaram não são reprocessados, e o índice fica com exatamente os pedaços atuais.

## Como resolver

1. Rode o indexador duas vezes e veja o índice crescer: `make rodar f=chamados/p3.py` (duas vezes) e `make conferir c=p3`.
2. O `make conferir c=p3` roda o indexador duas vezes, como a madrugada, e compara.
3. Pense em processar só o que falta e remover o que saiu, mantendo o `indexado_em` de quem não mudou.
