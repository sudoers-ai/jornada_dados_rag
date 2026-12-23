# ==========================================================================
# Liga Sudoers - RAG, Busca Vetorial e Produtos de IA - atalhos
#
#   make ajuda      lista tudo
#
# Todo `make` corresponde a comandos `docker` (veja docs/comandos.md).
# ==========================================================================
.DEFAULT_GOAL := ajuda
SHELL := /bin/bash
DC    := docker compose
NO_JUPYTER := $(DC) exec -T jupyter
PY    := $(NO_JUPYTER) python -W ignore::RuntimeWarning

# as pecas comuns da familia (imagens + momento): instalar, atualizar,
# restaurar-momento, conferir-momento, liga-momento-instalado.
# O momento (produtos e categorias) vem imutavel na imagem liga-dados num
# volume montado em /momento; o jupyter so le. O catalogo do corpus e um
# extrato desse momento (gerador/extensao_rag.py), conferido por liga.momento.
LIGA_SERVICO_BANCO := liga-dados
LIGA_VOLUME_BANCO  := momento
LIGA_CMD_MOMENTO   := $(NO_JUPYTER) python -m liga.momento qual
LIGA_CMD_CONFERIR  := $(NO_JUPYTER) python -m liga.momento conferir
include liga.mk

# os containers rodam com o seu usuario (os notebooks salvos ficam seus)
export UID := $(shell id -u)
export GID := $(shell id -g)

$(shell [ -f .env ] || cp .env.example .env 2>/dev/null)
# as portas escolhidas no .env valem tambem para o verificar e para as mensagens
-include .env
export PORTA_POSTGRES PORTA_JUPYTER

.PHONY: testar-voltar ajuda verificar instalar subir carregar status derruba limpar logs consertar diagnostico \
        enderecos psql conferir progresso recomecar buscar notebooks testar-trilha testar-docs \
        cenario dica cenarios rodar testar-cenarios testar-sem-solucao testar-com-solucao

ajuda:  ## mostra esta ajuda
	@echo ""
	@echo "  Liga Sudoers - RAG, Busca Vetorial e Produtos de IA"
	@echo "  ---------------------------------------------------------------"
	@grep -hE '^[a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
	  | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[1m%-16s\033[0m %s\n", $$1, $$2}'
	@echo ""

# ---------------------------------------------------------------- ambiente
verificar:   ## confere Docker, portas e memoria ANTES de subir
	@bash scripts/verificar.sh

subir: .liga.lock liga-aviso ## sobe tudo e carrega os dados na primeira vez
	$(DC) up -d
	@echo "aguardando os containers ficarem prontos..."
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) bash carga/carregar.sh --se-preciso
	@$(MAKE) --no-print-directory enderecos
	@echo "  Continue em trilha/01_os_documentos/README.md"
	@echo ""

carregar:    ## carrega o corpus de documentos (args=--limpar apaga e carrega de novo)
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) bash carga/carregar.sh $(args)

status:      ## onde eu parei? os containers e o seu placar
	@bash scripts/status.sh

enderecos:   ## mostra os enderecos para abrir no navegador
	@echo ""
	@echo "  JupyterLab   http://localhost:$$PORTA_JUPYTER"
	@echo ""

derruba:     ## para os containers (MANTEM os dados e o seu trabalho)
	$(DC) down

limpar:      ## para tudo e APAGA o banco (os notebooks continuam)
	@SIM=$(SIM) bash scripts/limpar.sh

logs:        ## segue os logs de um servico (make logs s=jupyter)
	$(DC) logs -f $(s)

consertar:   ## recria os containers (NAO apaga os dados)
	$(DC) up -d --force-recreate
	@bash scripts/esperar.sh

diagnostico: ## junta tudo que o instrutor precisa para te ajudar
	@bash scripts/diagnostico.sh

psql:        ## abre o psql no banco (saia com \q)
	@docker exec $$([ -t 0 ] && echo -it || echo -i) jornada_dados_rag_postgres psql -U sudoers -d liga_sudoers_rag

# ---------------------------------------------------------------- provas
conferir:    ## confere uma etapa (make conferir e=3), todas (make conferir) ou um chamado (make conferir c=j1)
	@bash scripts/esperar.sh
	@if [ -n "$(c)" ]; then $(PY) -m liga.cenarios conferir "$(c)"; else $(PY) -m liga.conferir $(e); fi

progresso:   ## o seu placar na trilha
	@bash scripts/esperar.sh
	@$(PY) -m liga.progresso

recomecar:   ## apaga o SEU trabalho (schema aluno) para refazer a trilha do zero
	@$(PY) -m liga.limpar

buscar:      ## faz uma pergunta ao seu indice vetorial (make buscar q="como troco um produto?")
	@test -n "$(q)" || (echo 'uso: make buscar q="como troco um produto?"  (papel=cliente|interno)' && exit 1)
	@bash scripts/esperar.sh
	@$(PY) -m liga.busca "$(q)" "$(papel)"

# -------------------------------------------------------------- manutencao
notebooks:   ## (manutencao) gera notebooks/*.ipynb a partir de scripts/notebooks/*.txt
	@$(NO_JUPYTER) python scripts/gerar_notebooks.py

testar-trilha: ## (manutencao) executa os notebooks como o aluno os recebe: cada etapa reprova
	@$(PY) tests/testar_trilha.py $(args)

testar-voltar: ## (manutencao) parar, subir e recarregar nao apagam o que o aluno criou no banco
	@$(PY) tests/testar_voltar.py antes
	@$(MAKE) --no-print-directory derruba
	@$(MAKE) --no-print-directory subir
	@$(PY) tests/testar_voltar.py depois
	@$(MAKE) --no-print-directory carregar
	@$(PY) tests/testar_voltar.py depois
	@$(PY) tests/testar_voltar.py apagar

testar-docs: ## (manutencao) sentinela da familia + links, comandos e notebooks da documentacao
	@python3 checar_familia.py
	@python3 tests/conferir_docs.py
	@python3 tests/test_travou_antes.py
	@python3 tests/test_recusa.py
	@$(MAKE) --no-print-directory conferir-videos

# ---------------------------------------------------------- chamados do dia a dia
cenario:     ## abre um chamado do dia a dia (make cenario c=j1); c=0 desfaz os abertos
	@test -n "$(c)" || (echo "uso: make cenario c=j1   (c=0 desfaz os abertos; a lista: make cenarios)" && exit 1)
	@bash scripts/esperar.sh
	@$(PY) -m liga.cenarios abrir "$(c)"

dica:        ## a proxima dica de um chamado (make dica c=j1)
	@test -n "$(c)" || (echo "uso: make dica c=j1" && exit 1)
	@$(PY) -m liga.cenarios dica "$(c)"

cenarios:    ## os chamados do dia a dia: abertos, resolvidos e as dicas vistas
	@$(PY) -m liga.cenarios listar

rodar:       ## roda um arquivo .py no container, como no notebook (make rodar f=chamados/j1.py)
	@test -n "$(f)" || (echo "uso: make rodar f=chamados/j1.py" && exit 1)
	@bash scripts/esperar.sh
	@$(PY) -c "import runpy, sys; sys.argv = ['$(f)']; runpy.run_path('$(f)', run_name='__main__')"

testar-cenarios: ## (manutencao) abre, reprova e desfaz cada chamado; s=PASTA testa tambem as solucoes
	@bash scripts/esperar.sh
	@rm -rf saida/solucoes; if [ -n "$(s)" ]; then mkdir -p saida && cp -r "$(s)" saida/solucoes; fi
	@$(NO_JUPYTER) python -W ignore tests/testar_cenarios.py $(if $(s),--solucoes saida/solucoes); r=$$?; rm -rf saida/solucoes; exit $$r

# -------------------------------------------------------- provas (publico/privado)
testar-sem-solucao: ## (prova publica) etapas e chamados reprovam sem nada feito + docs
	@[ "$$CI" = "true" ] || [ "$$SIM" = "1" ] || { \
	  echo ""; \
	  echo "  Este teste apaga o seu trabalho no banco (o schema aluno)."; \
	  echo "  Para rodar mesmo assim: SIM=1 make testar-sem-solucao"; \
	  echo ""; exit 1; }
	@$(MAKE) --no-print-directory subir
	@bash scripts/esperar.sh
	@$(MAKE) --no-print-directory carregar
	@$(PY) tests/testar_trilha.py --so-reprova
	@$(PY) tests/testar_trilha.py
	@$(NO_JUPYTER) python -W ignore tests/testar_cenarios.py
	@$(MAKE) --no-print-directory testar-voltar
	@$(MAKE) --no-print-directory testar-docs

testar-com-solucao: subir ## aplica as solucoes: aprovam, e as erradas reprovam (SOLUCOES=<pasta>)
	@test -n "$(SOLUCOES)" || (echo "uso: make testar-com-solucao SOLUCOES=<pasta das solucoes>" && exit 1)
	@test -d "$(SOLUCOES)" || { echo "  A pasta das solucoes nao existe: $(SOLUCOES)"; exit 1; }
	@$(MAKE) --no-print-directory carregar
	@bash scripts/trilha_privada.sh "$(SOLUCOES)" $(PY) tests/testar_trilha.py --com-solucao
	@rm -rf saida/solucoes; mkdir -p saida && cp -r "$(SOLUCOES)" saida/solucoes
	@$(NO_JUPYTER) python -W ignore tests/testar_cenarios.py --solucoes saida/solucoes; r=$$?; rm -rf saida/solucoes; exit $$r
