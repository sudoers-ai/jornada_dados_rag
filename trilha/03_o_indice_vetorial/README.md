# 3️⃣ O índice vetorial

> ⬅️ Anterior: [trilha/02_tres_formas_de_cortar](../02_tres_formas_de_cortar/README.md) · Etapa 3 de 6

| | |
|---|---|
| **Notebook** | `notebooks/03_o_indice_vetorial.ipynb` |
| **Você constrói** | os embeddings dos pedaços, guardados com pgvector, e a busca por similaridade |
| **A prova** | `make conferir e=3` |
| **Tempo** | 40 minutos |

## 🎯 Por que esta etapa existe

Aqui os pedaços viram **vetores**: o modelo de embeddings transforma cada pedaço numa lista de 384 números que captura o seu sentido. Guardamos no PostgreSQL com o **pgvector**. Buscar deixa de ser "procurar a palavra" e passa a ser "achar o sentido mais perto" — por isso a busca acha o documento certo mesmo sem as palavras exatas da pergunta.

## ▶️ Passo a passo

1. Abra o `03_o_indice_vetorial.ipynb`.
2. Seção **3.1**: crie a tabela `aluno.indice` com a coluna `vetor vector(384)`.
3. Seção **3.2**: gere os embeddings dos pedaços `estrutura` e grave.
4. Seção **3.3**: experimente `buscar(...)` e veja a distância subir conforme o resultado se afasta.
5. Rode a **3.4** (a conferência): as perguntas de teste têm de achar o documento certo.

## ✅ A prova

```bash
make conferir e=3
```

```text
  ✅ N pedacos 'estrutura' indexados
  ✅ cada vetor tem 384 dimensoes (o modelo all-MiniLM-L6-v2)
  ✅ as 7 perguntas de teste acharam o documento certo no top-3

✅ Etapa 3 concluida!
```

## 🧪 Experimente errar

Pergunte algo que não está em nenhum documento (ex.: "qual a capital da França?"). Veja a distância do melhor resultado: alta. O que isso diz sobre confiar cegamente no primeiro resultado?

## ✅ Antes de seguir

* [ ] Sei o que é um embedding e por que textos parecidos ficam perto
* [ ] Sei o que o operador `<=>` do pgvector faz
* [ ] `make conferir e=3` deu ✅

---

# ➡️ Continue em [trilha/04_permissoes/README.md](../04_permissoes/README.md)
