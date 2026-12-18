**Onde olhar.** O `chamados/p3.py` usa `CREATE TABLE IF NOT EXISTS` e depois insere **todos** os pedaços. Como não limpa nem confere o que já existe, cada execução grava tudo de novo.
