**Dica 3: como resolver.** Deduplique por `(doc_chave, versao)`: guarde os pares já
vistos num `set()` e pule o arquivo se o par já entrou (como na etapa 1 da trilha).
Não dedupique só por `doc_chave`: você perderia a versão 1 da política.
