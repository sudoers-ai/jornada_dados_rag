# A busca piorou depois que trocamos o modelo

**De:** Teresa, diretora de Operações

> Para economizar CPU, um colega trocou o modelo de embeddings do indexador por uma
> versão "leve" feita em casa. Desde então o assistente responde qualquer coisa: as
> perguntas de teste quase não acham mais o documento certo. O indexador é o
> `chamados/s1.py`. Descubra por que a qualidade da busca despencou e resolva.

**Está resolvido quando:** as perguntas de teste voltam a achar o documento esperado, com a taxa de acerto acima da meta (80%).

## Como resolver

1. Rode o indexador e confira a taxa de acerto: `make rodar f=chamados/s1.py` e `make conferir c=s1`.
2. A busca embute a pergunta com o modelo oficial do repositório; o índice precisa estar no mesmo espaço vetorial.
3. Veja como os outros indexadores geram os vetores e faça o mesmo aqui.
