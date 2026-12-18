# ❓ FAQ

> ⬅️ [README principal](../README.md)

**Uma porta está ocupada.** `make verificar` diz qual linha do `.env` trocar. Depois, `make subir`.
O endereço muda junto: veja `make enderecos`.

**`make: command not found`.** No Windows, você está no PowerShell. Abra o terminal do Ubuntu.

**A primeira subida demora.** A imagem traz o modelo de embeddings (baixado uma vez, na construção).
Depois disso o container roda **offline**: não busca nada na internet.

**O meu resultado é diferente do roteiro.** Não deveria: o modelo tem os pesos fixos e não sorteia.
Rodou fora de ordem? Reinicie o kernel (**Kernel → Restart and Run All**) e confira de novo.

**`conferir` reclama que uma tabela do schema `aluno` não existe.** Você pulou uma etapa. Cada etapa
grava a sua tabela; a prova olha o resultado, não o que você digitou.

**Mudei um arquivo em `liga/` e o notebook não percebeu.** Reinicie o kernel.

**Quero refazer tudo.** `make recomecar` apaga o schema `aluno`; o corpus (schema `fonte`) fica.

**Estraguei um notebook.** `git checkout notebooks/03_o_indice_vetorial.ipynb`.

**A busca não acha nada.** O índice ainda não existe (`aluno.indice`). Faça a etapa 3.

**Por que não há um LLM gerando a resposta?** Esta disciplina é de **engenharia de dados para RAG**: vai
até a **recuperação** (achar o documento certo, com permissão e frescor). Gerar a resposta final é assunto
de outra disciplina. Isso mantém o repositório leve: cabe numa máquina de 8 GB.

**Posso pôr isto na internet?** Não como está: as senhas do `docker-compose.yml` são de aula, e as portas
só abrem na sua máquina.
