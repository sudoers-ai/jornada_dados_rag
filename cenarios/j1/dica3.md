**Dica 3: como resolver.** Tire o `WHERE doc_chave <> 'politica_troca'` (o
assistente indexa todos os documentos). Rode de novo e confira. O índice se refaz
do zero a cada execução, então não sobra nada do jeito antigo.
