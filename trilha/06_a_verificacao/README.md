# 6️⃣ A verificação

> ⬅️ Anterior: [trilha/05_frescor](../05_frescor/README.md) · Etapa 6 de 6

| | |
|---|---|
| **Notebook** | `notebooks/06_a_verificacao.ipynb` |
| **Você constrói** | o conjunto de perguntas de referência, a taxa de acerto e o controle de acesso |
| **A prova** | `make conferir e=6` |
| **Tempo** | 30 minutos |

## 🎯 Por que esta etapa existe

"A busca está boa?" não se responde no olho. Você monta um **conjunto de perguntas de referência**, cada uma com o documento que deveria achar, e mede a **taxa de acerto** (recall@k). E repete o teste do **controle de acesso**: nenhuma pergunta de cliente pode trazer documento interno. É assim que se percebe quando uma mudança no pipeline piorou a recuperação.

## ▶️ Passo a passo

1. Abra o `06_a_verificacao.ipynb`.
2. Seção **6.1**: veja as perguntas de referência em `fonte.perguntas`.
3. Seção **6.2**: rode cada pergunta na busca completa (índice + permissão + vigência) e marque o acerto em `aluno.avaliacao`.
4. Seção **6.3**: a meta é 80% de acerto. Rode a conferência.

## ✍️ Sua vez

A célula que começa com `# SUA VEZ` vem em branco: é a sua parte.

Preencher a lista `resultados`: para cada pergunta de `perguntas`, chamar `buscar` e anotar se o documento esperado veio no top-3 e em que posição (a primeira, se ele aparecer mais de uma vez). A célula seguinte grava `aluno.avaliacao`.

Com a lista vazia, a etapa não fecha.

## ✅ A prova

```bash
make conferir e=6
```

```text
  ✅ a sua avaliacao bate com a conferencia nas 7 perguntas
  ✅ a taxa de acerto e 100% (meta: 80%)
  ✅ na verificacao, o controle de acesso segue valendo (2 casos)

✅ Etapa 6 concluida!
```

## 🧪 Experimente errar

Troque a forma de corte indexada na etapa 3 (de `estrutura` para `fixo`) e refaça da etapa 3 à 6. A taxa de acerto muda? É esse número que mostra qual corte recupera melhor.

## ✅ Antes de seguir

* [ ] Sei o que o recall@k mede
* [ ] Sei por que o controle de acesso também entra na verificação
* [ ] `make conferir e=6` deu ✅

---

# 🏁 Trilha completa

Veja o placar com `make progresso` e siga para os chamados do dia a dia: `make cenarios`.
