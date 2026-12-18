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
* **O repositório não sabe de tokens.** O relógio, o preço das dicas e os tokens de conhecimento são da Jornada.
* **Sem solução aqui:** o repositório é público. As soluções ficam em um lugar privado.

## Os nove chamados

Cada linha traz só o título do chamado e quem pediu. O defeito e a conferência ficam no
`chamado.md` e no `cenario.py` de cada pasta; a causa e a solução não estão no repositório
público.

🟢 **Júnior** — um defeito, uma conferência direta:

| | O chamado | De |
|---|---|---|
| `j1` | O assistente não acha a política de troca | Carla, do Atendimento |
| `j2` | O assistente repete a mesma resposta | Diego, da Engenharia de Dados |
| `j3` | O assistente mostra uma promoção que já acabou | Carla, do Atendimento |

🟡 **Pleno** — dois cuidados por chamado:

| | O chamado | De |
|---|---|---|
| `p1` | Ele citou um documento interno | Gabriela, de Governança |
| `p2` | Não sabemos de onde o assistente tirou a resposta | Gabriela, de Governança |
| `p3` | O índice do assistente dobra a cada madrugada | Diego, da Engenharia de Dados |

🔴 **Sênior** — mais autonomia e várias restrições juntas:

| | O chamado | De |
|---|---|---|
| `s1` | A busca piorou depois que trocamos o modelo | Teresa, diretora de Operações |
| `s2` | O assistente vaza conteúdo interno e serve informação vencida | Gabriela, de Governança |
| `s3` | A qualidade da busca caiu, e ninguém percebeu por 3 dias | Teresa, diretora de Operações |

> Os `p3` e `s3` são conferidos rodando o próprio script/os próprios testes do aluno; os demais olham o índice (`chamados.indice`) que o script gera.

## Testar

```bash
make testar-cenarios            # abre, reprova, pede as 3 dicas e desfaz cada chamado
make testar-cenarios s=PASTA    # e aplica PASTA/j1.py (...) e confere que passa
```

O teste guarda e devolve o estado do aluno, e falha se algo fora do schema `chamados` mudar.
