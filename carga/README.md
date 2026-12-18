# A carga: a foto fixa do corpus

> ⬅️ [README principal](../README.md)

Para quem mantém o repositório. O aluno só roda `make subir` (ou `make carregar`).

A carga lê os arquivos de [`corpus/`](../corpus) e grava a **foto fixa** no schema
`fonte` do banco:

| Tabela | O que tem |
|---|---|
| `fonte.arquivos` | cada documento cru (bytes), com formato, versão, data e classificação |
| `fonte.perguntas` | as perguntas de teste e o documento que cada uma deve achar |
| `fonte.controle_acesso` | perguntas que, para o papel `cliente`, nunca podem trazer um documento interno |

O schema `fonte` **não muda**: é a mesma foto em qualquer máquina. O seu trabalho
fica no schema `aluno`, que a carga só apaga com `make carregar args=--limpar`.

Os PDFs do corpus são gerados de `corpus/_fonte_pdf/*.txt` por
[`scripts/gerar_corpus.py`](../scripts/gerar_corpus.py) (precisa de `fpdf2`), com data de
criação fixa — os bytes são sempre os mesmos.
