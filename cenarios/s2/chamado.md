# O assistente vaza conteúdo interno e serve informação vencida

**De:** Isabela, de Governança, e o Atendimento

> Depois da última reconstrução do índice, apareceu de tudo: cliente recebendo
> trecho do manual interno, o prazo de troca antigo (7 dias) no lugar do atual (30
> dias) e até a promoção de Natal do ano passado. O índice que vai para o ar é
> construído pelo `chamados/s2.py`. Faça o índice do assistente ficar correto:
> respeitar o acesso e servir só o que está em vigor.

**Está resolvido quando:** as perguntas de teste acham o documento certo para o seu papel (acima da meta), o manual interno nunca vaza para o cliente, a troca traz os 30 dias (não os 7) e a promoção arquivada não aparece.

## Como resolver

1. Rode o indexador e confira: `make rodar f=chamados/s2.py` e `make conferir c=s2`.
2. Cada pedaço em `chamados.chunks` traz `classificacao`, `status` e `versao`.
3. A busca filtra por `classificacao` (acesso) e por `vigente` (frescor): leve a informação certa para o índice.
