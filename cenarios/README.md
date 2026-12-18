# 🚨 Os chamados do dia a dia: como são feitos

> ⬅️ [README principal](../README.md)

Para quem mantém o repositório. O aluno usa só os comandos do README.

## Um chamado é uma pasta

| Arquivo | O que é |
|---|---|
| `chamado.md` | o pedido: `# Título`, `**De:**`, o que é "resolvido" e o passo a passo |
| `dica1.md` a `dica3.md` | onde olhar, o que está errado, como resolver |
| `modelo.py` | o script do aluno. O `make cenario` o copia para `chamados/<c>.py` |
| `cenario.py` | `abrir()`, `desfazer()` e `conferir(aberto_em)`. O `conferir` devolve linhas `(ok, texto)`; `Recusa("...")` quando falta um pré-requisito |

Os chamados vivem no schema `chamados` (o índice do assistente), montado a partir da
foto fixa (`fonte`). O motor fica em `liga/cenarios.py`; o apoio, em `liga/assistente.py`.
O estado do aluno fica em `.cenarios.json` e na pasta `chamados/`, os dois fora do git.

## As regras

* **Nenhum atalho resolve.** O defeito está no script do chamado (`chamados/<c>.py`); nem
  `make gabarito` nem `make carregar` o consertam.
* **Só vale com o chamado aberto:** sem o `make cenario`, o `make conferir c=` reprova.
* **A conferência olha o resultado** (o índice do assistente), e refaz a busca na máquina
  do aluno — o modelo tem pesos fixos, então o resultado é o mesmo em qualquer máquina.
* **O repositório não sabe de moedas.** O relógio e as moedas são da Jornada.
* **Sem solução aqui:** o repositório é público. As soluções ficam em um lugar privado.

## Os nove chamados

🟢 **Júnior** — um defeito, uma conferência direta:

| | O defeito | Resolvido quando |
|---|---|---|
| `j1` | o indexador exclui a política de troca | a busca sobre troca a acha, e os públicos ficam |
| `j2` | um arquivo cópia entra duas vezes | não há pedaço repetido, e as duas versões ficam |
| `j3` | indexa versão antiga e documento arquivado | só o vigente aparece (30 dias, sem a promoção) |

🟡 **Pleno** — dois cuidados por chamado:

| | O defeito | Resolvido quando |
|---|---|---|
| `p1` | o índice marca tudo como público | o manual interno não vaza para o cliente, e segue acessível ao interno |
| `p2` | o índice perde a origem do pedaço | cada pedaço registra documento, versão e ordem, batendo com a fonte |
| `p3` | a reindexação acumula o índice | rodar duas vezes não duplica nem reprocessa o que não mudou |

🔴 **Sênior** — mais autonomia e várias restrições juntas:

| | O defeito | Resolvido quando |
|---|---|---|
| `s1` | trocaram o modelo de embeddings por um caseiro | a taxa de acerto da busca volta acima da meta |
| `s2` | o índice no ar vaza interno e serve vencido | acerto acima da meta, sem vazamento e sem conteúdo vencido |
| `s3` | não há teste de qualidade da busca | os testes do aluno aprovam o índice bom e pegam cada um estragado |

> Os `p3` e `s3` são conferidos rodando o próprio script/os próprios testes do aluno; os demais olham o índice (`chamados.indice`) que o script gera.

## Testar

```bash
make testar-cenarios            # abre, reprova, pede as 3 dicas e desfaz cada chamado
make testar-cenarios s=PASTA    # e aplica PASTA/j1.py (...) e confere que passa
```

O teste guarda e devolve o estado do aluno, e falha se algo fora do schema `chamados` mudar.
