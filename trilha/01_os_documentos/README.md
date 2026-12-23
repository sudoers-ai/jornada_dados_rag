# 1️⃣ Os documentos

> ⬅️ [README principal](../../README.md) · Etapa 1 de 6

| | |
|---|---|
| **Notebook** | `notebooks/01_os_documentos.ipynb` |
| **Você constrói** | a ingestão de PDF e HTML, com versão e data, sem duplicata |
| **A prova** | `make conferir e=1` |
| **Tempo** | 30 minutos |

## 🎯 Por que esta etapa existe

Um assistente só é tão bom quanto os documentos que ele conhece. Antes de buscar, é preciso **trazer cada documento para dentro**: extrair o texto (de PDF e de HTML), guardar os metadados que importam (versão, data, classificação) e **não deixar duplicata** — o mesmo documento entrando duas vezes atrapalha a busca e infla o índice.

## ▶️ Passo a passo

1. Abra **http://localhost:9801** e, na pasta `notebooks`, o `01_os_documentos.ipynb`.
2. Rode cada célula com `Shift + Enter`, **lendo o texto antes**.
3. Seção **1.1**: veja os arquivos crus em `fonte.arquivos`. Repare no arquivo repetido e nas duas versões da política de troca.
4. Seção **1.2**: entenda a chave `(doc_chave, versao)` e preencha a sua **Sua vez**: é ela que faz a cópia entrar uma vez só.
5. Rode a **1.3**, que extrai o texto e grava, e a **1.4** (a conferência).

## ✍️ Sua vez

A célula que começa com `# SUA VEZ` vem em branco: é a sua parte.

Preencher a lista `escolhidos`: os itens de `arquivos` que devem entrar, um por `(doc_chave, versao)`. A célula seguinte extrai o texto e grava `aluno.documentos`.

Com a lista vazia, a etapa não fecha.

## ✅ A prova

```bash
make conferir e=1
```

```text
  ✅ 7 documentos, um por versao, sem duplicata
  ✅ todo documento tem versao e data de publicacao
  ✅ o texto de PDF e de HTML foi extraido (conferido por amostragem)
  ✅ a classificacao de cada documento veio da fonte (o manual e interno)

✅ Etapa 1 concluida!
```

## 🧪 Experimente errar

Coloque todos os itens de `arquivos` em `escolhidos`, sem pular nenhum, e rode de novo. O que a conferência diz? Por quê?

## ✅ Antes de seguir

* [ ] Sei por que versão e data entram junto com o texto
* [ ] Sei o que é deduplicar e por que a cópia entra uma vez só
* [ ] `make conferir e=1` deu ✅

---

# ➡️ Continue em [trilha/02_tres_formas_de_cortar/README.md](../02_tres_formas_de_cortar/README.md)

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Dado não estruturado também tem valor](https://www.youtube.com/shorts/xqwtyWzLCPk) — corte rápido
<!-- videos:fim -->
