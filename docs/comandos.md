# ⌨️ Comandos

> ⬅️ [README principal](../README.md)

| `make` | O que está por trás | Para quê |
|---|---|---|
| `make ajuda` | — | lista tudo |
| `make verificar` | `bash scripts/verificar.sh` | Docker, portas e memória, antes de subir |
| `make instalar` | `docker compose pull` | baixa as imagens da família (modelo de embeddings embutido); só na primeira vez |
| `make subir` | `docker compose up -d` e `carga/carregar.sh` | sobe tudo; carrega o corpus na primeira vez |
| `make atualizar` | fixa a versão nova de `liga.versao` e recarrega o momento | troca de versão (recusa com chamado aberto) |
| `make restaurar-momento` | recria o serviço `liga-dados` e o volume do momento | volta o momento ao original |
| `make conferir-momento` | `python -m liga.momento conferir` | confere que o momento (e o catálogo do corpus) bate com o do curso |
| `make status` | `bash scripts/status.sh` | containers e placar |
| `make enderecos` | — | o endereço do navegador |
| `make conferir e=3` | `python -m liga.conferir 3` (no container `jupyter`) | a prova da etapa |
| `make progresso` | `python -m liga.progresso` | o placar |
| `make buscar q="..."` | `python -m liga.busca` | faz uma pergunta ao seu índice (papel=cliente ou interno) |
| `make psql` | `psql` no container `jornada_dados_rag_postgres` | consultar o banco |
| `make logs s=jupyter` | `docker compose logs -f jupyter` | log de um serviço |
| `make recomecar` | `python -m liga.limpar` | apaga o **seu** trabalho (schema aluno) |
| `make carregar` | `carga/carregar.sh` | recarrega o corpus (schema `fonte`); o seu trabalho fica |
| `make carregar args=--limpar` | `carga/carregar.sh --limpar` | recarrega o corpus e zera o schema aluno |
| `make derruba` | `docker compose down` | para tudo, **mantendo** o trabalho |
| `make limpar` | `bash scripts/limpar.sh` (`docker compose down -v`) | pede `SIM` e **apaga** o banco |
| `make consertar` | `docker compose up -d --force-recreate` | recria containers, sem apagar dados |
| `make diagnostico` | `bash scripts/diagnostico.sh` | relatório para o instrutor |
| `make cenario c=j1` | `python -m liga.cenarios abrir j1` | abre um chamado do dia a dia |
| `make conferir c=j1` | `python -m liga.cenarios conferir j1` | confere um chamado |
| `make dica c=j1` | `python -m liga.cenarios dica j1` | a próxima dica de um chamado |
| `make cenarios` | `python -m liga.cenarios listar` | lista os chamados |
| `make notebooks` | `scripts/gerar_notebooks.py` | manutenção: gera os `.ipynb` |
| `make testar-trilha` | `tests/testar_trilha.py` | manutenção: roda tudo (**apaga** o seu trabalho) |
| `make testar-cenarios` | `tests/testar_cenarios.py` | manutenção: abre e confere os chamados |
| `make testar-voltar` | `tests/testar_voltar.py` | manutenção: parar e subir de novo não apaga nada do banco |
| `make testar-docs` | `checar_familia.py` e `tests/conferir_docs.py` | manutenção: sentinela da família, links e comandos |
