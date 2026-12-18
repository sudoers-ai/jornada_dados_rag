# -*- coding: utf-8 -*-
"""
Chamado p2: o indexador do assistente.

Le os pedacos (chamados.chunks) e grava o indice do assistente. Rode:

    make rodar f=chamados/p2.py
"""
from liga import sql, vetores
from liga.banco import conexao, executar

# o indice guarda so o texto e a chave do documento
executar("""DROP TABLE IF EXISTS chamados.indice CASCADE;
CREATE TABLE chamados.indice (id serial PRIMARY KEY, doc_chave text, texto text, vetor vector(384));""",
         mostrar=False)

chunks = sql("SELECT doc_chave, texto FROM chamados.chunks ORDER BY chunk_id")
matriz = vetores(chunks["texto"].tolist())
con = conexao(); cur = con.cursor()
for (chave, texto), v in zip(chunks.itertuples(index=False), matriz):
    cur.execute("INSERT INTO chamados.indice (doc_chave, texto, vetor) VALUES (%s,%s,%s)",
                (chave, texto, v))
con.close()
print("indexados:", len(chunks), "pedacos")
