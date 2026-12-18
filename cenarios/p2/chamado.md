# Não sabemos de onde o assistente tirou a resposta

**De:** Gabriela, de Governança

> Um cliente contestou uma resposta do assistente e o jurídico pediu a origem: de
> qual documento, de qual **versão** e de qual trecho aquilo saiu. Fomos olhar e o
> índice só guarda o texto solto — não dá para rastrear. O índice é construído pelo
> `chamados/p2.py`. Faça cada pedaço do índice apontar para a sua origem.

**Está resolvido quando:** todo pedaço do índice registra o documento, a versão e a ordem de onde veio (batendo com `chamados.chunks`), e a busca sobre troca é rastreável até a política de troca.

## Como resolver

1. Rode o indexador e confira: `make rodar f=chamados/p2.py` e `make conferir c=p2`.
2. Em `chamados.chunks` cada pedaço já tem `chunk_id`, `doc_chave`, `versao` e `ordem`.
3. Leve essas colunas para o índice, sem inventar valores: a origem precisa bater com o pedaço de verdade.
