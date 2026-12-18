# Ele citou um documento interno

**De:** Gabriela, de Governança

> Um cliente nos escreveu dizendo que o assistente, ao responder sobre reembolso,
> citou um trecho do **manual interno do atendimento** — um documento que é só da
> equipe. Esse texto não pode aparecer para o cliente, nunca. O índice do
> assistente é construído pelo `chamados/p1.py`. Descubra por que o conteúdo
> interno vaza e conserte, sem tirar o acesso de quem é da equipe.

**Está resolvido quando:** o manual interno nunca aparece numa busca do cliente, continua acessível para o papel interno, e as perguntas públicas seguem achando o documento certo.

## Como resolver

1. Rode o indexador e confira: `make rodar f=chamados/p1.py` e `make conferir c=p1`.
2. Cada pedaço em `chamados.chunks` traz a `classificacao` do documento de onde saiu. Use isso.
3. Lembre: a busca do cliente filtra pela classificação — mas só funciona se o índice guardar a classificação **certa** de cada pedaço.
