# O assistente não acha a política de troca

**De:** Carla, do Atendimento

> O assistente novo responde bem sobre entrega e sobre os produtos, mas quando o
> cliente pergunta como trocar uma compra, ele diz que "não encontrou nada sobre
> isso". A política de troca existe e está no corpus. O indexador do assistente é
> o `chamados/j1.py`. Descubra por que a política ficou de fora e conserte.

**Está resolvido quando:** uma pergunta sobre troca acha a política de troca, e todos os documentos públicos continuam no índice.

## Como resolver

1. Rode o indexador como está e veja o que ele indexa: `make rodar f=chamados/j1.py`
2. Confira o estado: `make conferir c=j1` (vai apontar o que falta).
3. Corrija o `chamados/j1.py` (no JupyterLab ou no seu editor) e rode de novo.

<!-- videos:inicio -->
## 💡 Dica de apoio (grátis)

Esta dica é grátis: o material explica o conceito por trás do chamado, não a resposta.

- [Dado não estruturado também tem valor](https://www.youtube.com/shorts/xqwtyWzLCPk) — corte rápido
<!-- videos:fim -->
