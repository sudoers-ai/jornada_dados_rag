# 5️⃣ Frescor

> ⬅️ Anterior: [trilha/04_permissoes](../04_permissoes/README.md) · Etapa 5 de 6

| | |
|---|---|
| **Notebook** | `notebooks/05_frescor.ipynb` |
| **Você constrói** | a vigência (atualização, exclusão e versão do índice): o vencido some do resultado |
| **A prova** | `make conferir e=5` |
| **Tempo** | 40 minutos |

## 🎯 Por que esta etapa existe

Documento muda. Saiu a versão 2 da política de troca; a promoção de natal venceu. Se o índice continuar servindo o antigo, o assistente responde errado. Frescor é refletir **o que vale hoje**: só a última versão de cada documento ativo fica **vigente**; a versão antiga e o arquivado somem do resultado — sem apagar o histórico.

## ▶️ Passo a passo

1. Abra o `05_frescor.ipynb`.
2. Seção **5.1**, a sua **Sua vez**: escreva a consulta da vigência (vigente = documento ativo **e** última versão da sua chave). Ela vira `aluno.vigencia`.
3. Seção **5.2**: registre a versão do índice em `aluno.indice_versao`.
4. Seção **5.3**: busque "quantos dias para trocar": tem de vir a versão vigente (30 dias), não a vencida (7 dias).
5. Rode a **5.4** (a conferência).

## ✍️ Sua vez

A célula que começa com `# SUA VEZ` vem em branco: é a sua parte.

Escrever em `consulta_vigencia` o `SELECT` que marca, para cada pedaço do índice, se ele está `vigente` (`chunk_id`, `vigente`). A célula seguinte cria `aluno.vigencia` e registra a versão do índice.

Sem a consulta, a etapa não fecha.

## ✅ A prova

```bash
make conferir e=5
```

```text
  ✅ so a ultima versao de cada documento ativo esta vigente
  ✅ o indice tem um numero de versao (1)
  ✅ a busca traz a politica de troca vigente ('30 dias'), e nao a vencida ('7 dias')
  ✅ o documento arquivado (promocao de natal) nao aparece mais

✅ Etapa 5 concluida!
```

## 🧪 Experimente errar

Marque a versão 1 da política como vigente também (edite `aluno.vigencia`). Busque de novo: a resposta vencida volta. É esse o bug que o chamado do dia a dia vai pedir para você caçar.

## ✅ Antes de seguir

* [ ] Sei a diferença entre marcar "não vigente" e apagar
* [ ] Sei por que o índice tem um número de versão
* [ ] `make conferir e=5` deu ✅

---

# ➡️ Continue em [trilha/06_a_verificacao/README.md](../06_a_verificacao/README.md)

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [A importância do versionamento de dados](https://www.youtube.com/shorts/kWVAAT_fgEs) — corte rápido
<!-- videos:fim -->
