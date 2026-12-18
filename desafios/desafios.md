# 🏆 Os chamados do dia a dia

> ⬅️ [README principal](../README.md)

Terminou a trilha? Agora você atende os chamados da Liga, como na vida real: alguém
relata um problema, **sem dizer a causa**, e você conserta — sem estragar o resto.

| Comando | O que faz |
|---|---|
| `make cenarios` | lista os chamados (abertos, resolvidos e as dicas vistas) |
| `make cenario c=j1` | abre um chamado (cria o problema e mostra o pedido) |
| `make rodar f=chamados/j1.py` | roda o script do chamado |
| `make dica c=j1` | a próxima dica (são 3) |
| `make conferir c=j1` | diz se foi resolvido, sem estragar o resto |
| `make cenario c=0` | desfaz os chamados abertos (os seus arquivos ficam) |

## 🟢 Júnior

| | O chamado |
|---|---|
| `j1` | O assistente não acha a política de troca |
| `j2` | O assistente repete a mesma resposta |
| `j3` | O assistente mostra uma promoção que já acabou |

## 🟡 Pleno

| | O chamado |
|---|---|
| `p1` | Ele citou um documento interno |
| `p2` | Não sabemos de onde o assistente tirou a resposta |
| `p3` | O índice do assistente dobra a cada madrugada |

## 🔴 Sênior

| | O chamado |
|---|---|
| `s1` | A busca piorou depois que trocamos o modelo |
| `s2` | O assistente vaza conteúdo interno e serve informação vencida |
| `s3` | A qualidade da busca caiu, e ninguém percebeu por 3 dias |

Os tokens de conhecimento, o tempo e as dicas são da Jornada (o app). Aqui ficam só os chamados e a conferência.
