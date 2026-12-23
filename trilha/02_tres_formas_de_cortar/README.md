# 2️⃣ Três formas de cortar

> ⬅️ Anterior: [trilha/01_os_documentos](../01_os_documentos/README.md) · Etapa 2 de 6

| | |
|---|---|
| **Notebook** | `notebooks/02_tres_formas_de_cortar.ipynb` |
| **Você constrói** | o corte em pedaços de três formas: fixo, com sobreposição e pela estrutura |
| **A prova** | `make conferir e=2` |
| **Tempo** | 30 minutos |

## 🎯 Por que esta etapa existe

O modelo de embeddings lê **pedaços**, não o documento inteiro. Pedaço grande demais mistura assuntos; pequeno demais perde o contexto. E onde você corta muda o que a busca acha. Você vai cortar de três formas e, na etapa 6, medir qual recupera melhor.

## ▶️ Passo a passo

1. Abra o `02_tres_formas_de_cortar.ipynb`.
2. Seção **2.1**: veja as três formas num documento só.
3. Seção **2.2**, a sua **Sua vez**: corte **todos** os documentos, nas três formas, e junte os pedaços.
4. Repare: a forma `sobreposto` repete texto entre pedaços vizinhos (a "emenda" não se perde).
5. Rode a **2.3** (a conferência).

## ✍️ Sua vez

A célula que começa com `# SUA VEZ` vem em branco: é a sua parte.

Preencher a lista `pedacos`: cortar cada documento nas três formas de `FORMAS`, com uma tupla `(doc_id, doc_chave, estrategia, ordem, texto)` por pedaço. A célula seguinte grava `aluno.chunks`.

Com a lista vazia, a etapa não fecha.

## ✅ A prova

```bash
make conferir e=2
```

```text
  ✅ 'fixo': N pedacos, como o esperado
  ✅ 'sobreposto': N pedacos, como o esperado
  ✅ 'estrutura': N pedacos, como o esperado
  ✅ 'sobreposto' repete texto entre pedacos vizinhos

✅ Etapa 2 concluida!
```

## 🧪 Experimente errar

Troque o tamanho da janela (`fixo(texto, tam=120)`) e veja quantos pedaços saem. Pedaço menor ajuda ou atrapalha a busca?

## ✅ Antes de seguir

* [ ] Sei a diferença entre corte fixo, com sobreposição e pela estrutura
* [ ] Sei para que serve a sobreposição
* [ ] `make conferir e=2` deu ✅

---

# ➡️ Continue em [trilha/03_o_indice_vetorial/README.md](../03_o_indice_vetorial/README.md)
