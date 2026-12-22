# 4️⃣ Permissões

> ⬅️ Anterior: [trilha/03_o_indice_vetorial](../03_o_indice_vetorial/README.md) · Etapa 4 de 6

| | |
|---|---|
| **Notebook** | `notebooks/04_permissoes.ipynb` |
| **Você constrói** | o filtro de acesso na busca: o documento interno nunca aparece para o cliente |
| **A prova** | `make conferir e=4` |
| **Tempo** | 30 minutos |

## 🎯 Por que esta etapa existe

O índice guarda tudo junto — inclusive o **manual interno**, que não pode vazar para o cliente. A regra não é "esconder na tela": é **filtrar na busca**. Cada pedaço herda a classificação do documento de onde saiu, e a busca, conforme o papel de quem pergunta (`cliente` ou `interno`), nunca traz um pedaço interno para o cliente.

## ▶️ Passo a passo

1. Abra o `04_permissoes.ipynb`.
2. Seção **4.1**: crie `aluno.acesso`, ligando cada pedaço à classificação do seu documento.
3. Seção **4.2**: faça a mesma pergunta interna como `cliente` e como `interno`. Veja o manual sumir para o cliente.
4. Rode a **4.3** (a conferência).

## ✅ A prova

```bash
make conferir e=4
```

```text
  ✅ cada pedaco herdou a classificacao do seu documento (N internos)
  ✅ o documento interno nunca aparece para o cliente (2 perguntas testadas)
  ✅ o documento interno continua acessivel para o papel interno

✅ Etapa 4 concluida!
```

## 🧪 Experimente errar

Mude a classificação do manual para `publico` em `aluno.acesso` e confira de novo. O que a prova acusa? Volte rodando de novo o notebook da etapa.

## ✅ Antes de seguir

* [ ] Sei por que o pedaço herda a classificação do documento
* [ ] Sei por que o filtro fica na busca, e não só na tela
* [ ] `make conferir e=4` deu ✅

---

# ➡️ Continue em [trilha/05_frescor/README.md](../05_frescor/README.md)
