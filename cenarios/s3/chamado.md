# A qualidade da busca caiu, e ninguém percebeu por 3 dias

**De:** Teresa, diretora de Operações

> Semana passada uma mudança no índice estragou a busca do assistente, e ninguém
> viu por três dias: clientes recebendo documento interno, prazo de troca vencido,
> resposta faltando. Precisamos de um teste automático de qualidade da busca que
> pegue isso antes de ir para o ar. O seu arquivo é o `chamados/s3.py`: escreva a
> verificação.

**Está resolvido quando:** os seus testes aprovam um índice saudável e reprovam cada índice que a conferência estraga (manual interno vazando, política vencida, documento faltando).

## Como resolver

1. Escreva a função `verificar(buscar)` em `chamados/s3.py` e rode `make conferir c=s3`.
2. `buscar(pergunta, papel="cliente")` devolve os pedaços achados (com `doc_chave` e `texto`).
3. Pense no que um índice bom tem que garantir: achar o documento certo, nunca mostrar o interno ao cliente, e trazer a versão vigente.
