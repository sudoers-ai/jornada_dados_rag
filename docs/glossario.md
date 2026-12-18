# 📖 Glossário

> ⬅️ [README principal](../README.md)

| Termo | O que é |
|---|---|
| **RAG** | *Retrieval-Augmented Generation*: buscar os documentos certos para dar contexto a uma resposta. Aqui tratamos a parte de **dados e recuperação**. |
| **Embedding** | a lista de números (um vetor) que representa o sentido de um texto. Textos parecidos têm vetores perto. |
| **pgvector** | a extensão do PostgreSQL que guarda vetores e os compara (o operador `<=>` é a distância do cosseno). |
| **Chunk (pedaço)** | um trecho do documento. O modelo lê pedaços, não o documento inteiro. |
| **Chunking** | a forma de cortar o documento em pedaços (fixo, com sobreposição, pela estrutura). |
| **Índice vetorial** | a tabela de pedaços com os seus vetores, onde a busca acontece. |
| **Recuperação (retrieval)** | achar os pedaços mais parecidos com a pergunta. |
| **Metadados** | os dados sobre o documento: versão, data, classificação (público/interno). |
| **Vigência / frescor** | o que vale **hoje**: a última versão, sem o que foi arquivado. |
| **Recall@k** | entre as perguntas de teste, a fração que achou o documento certo entre os `k` primeiros resultados. |
