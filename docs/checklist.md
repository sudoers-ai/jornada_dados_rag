# ✅ Checklist do aluno

> ⬅️ [README principal](../README.md)

## 0) Ambiente

* [ ] `make verificar` sem ❌
* [ ] `make subir` terminou com `✅ Corpus carregado`
* [ ] O JupyterLab abre no navegador

## 1) [Os documentos](../trilha/01_os_documentos/README.md)

* [ ] Sei por que a versão e a data entram junto com o texto
* [ ] Sei o que é deduplicar, e por que a cópia entra uma vez só
* [ ] `make conferir e=1` deu ✅

## 2) [Três formas de cortar](../trilha/02_tres_formas_de_cortar/README.md)

* [ ] Sei a diferença entre corte fixo, com sobreposição e pela estrutura
* [ ] Sei para que serve a sobreposição
* [ ] `make conferir e=2` deu ✅

## 3) [O índice vetorial](../trilha/03_o_indice_vetorial/README.md)

* [ ] Sei o que é um embedding e por que textos parecidos ficam perto
* [ ] Sei o que o operador `<=>` do pgvector faz
* [ ] `make conferir e=3` deu ✅

## 4) [Permissões](../trilha/04_permissoes/README.md)

* [ ] Sei por que o pedaço herda a classificação do documento
* [ ] Sei por que o filtro fica **na busca**
* [ ] `make conferir e=4` deu ✅

## 5) [Frescor](../trilha/05_frescor/README.md)

* [ ] Sei a diferença entre marcar "não vigente" e apagar
* [ ] Sei por que o índice tem um número de versão
* [ ] `make conferir e=5` deu ✅

## 6) [A verificação](../trilha/06_a_verificacao/README.md)

* [ ] Sei o que o recall@k mede
* [ ] Sei por que o controle de acesso também entra na verificação
* [ ] `make conferir e=6` deu ✅

## 7) Chamados do dia a dia

* [ ] `make cenarios` lista os chamados dos três níveis
* [ ] `make conferir c=j1`: **Chamado j1 resolvido**
* [ ] `make conferir c=j2`: resolvido
* [ ] `make conferir c=j3`: resolvido

## 8) Chamados 🟡 Pleno

* [ ] `make conferir c=p1`: resolvido (o manual interno não vaza para o cliente)
* [ ] `make conferir c=p2`: resolvido (toda resposta é rastreável à sua origem)
* [ ] `make conferir c=p3`: resolvido (a reindexação é incremental)

## 9) Chamados 🔴 Sênior

* [ ] `make conferir c=s1`: resolvido (a busca voltou a achar o documento certo)
* [ ] `make conferir c=s2`: resolvido (acesso e frescor corretos no ar)
* [ ] `make conferir c=s3`: resolvido (os seus testes pegam o índice estragado)
