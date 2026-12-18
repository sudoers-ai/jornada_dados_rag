# O assistente mostra uma promoção que já acabou

**De:** Carla, do Atendimento

> Um cliente perguntou sobre frete e o assistente ofereceu o cupom de uma promoção
> de **natal do ano passado**, que já encerrou. E, sobre troca, ele às vezes cita o
> prazo antigo (7 dias), e não o de hoje (30 dias). O índice do assistente está
> servindo coisa vencida. O indexador é o `chamados/j3.py`. Deixe só o que vale hoje.

**Está resolvido quando:** a promoção arquivada não aparece mais, a busca sobre troca traz a versão vigente (30 dias) e não a vencida (7 dias), e a política continua sendo encontrada.

## Como resolver

1. Rode o indexador e confira: `make rodar f=chamados/j3.py` e `make conferir c=j3`.
2. Em `chamados.chunks`, cada pedaço tem `versao` e `status`. Use isso para indexar só o que vale.
3. Corrija o `chamados/j3.py` e rode de novo.

<!-- videos:inicio -->
## 💡 Dica de apoio (grátis)

Esta dica é grátis: o material explica o conceito por trás do chamado, não a resposta.

- [A importância do versionamento de dados](https://www.youtube.com/shorts/kWVAAT_fgEs) — corte rápido
<!-- videos:fim -->
