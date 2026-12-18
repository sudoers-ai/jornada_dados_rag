# -*- coding: utf-8 -*-
"""
Chamado j3: o indexador do assistente.

Le os pedacos (chamados.chunks) e grava o indice do assistente. Cada pedaco traz
a versao e o status do documento. Rode:

    make rodar f=chamados/j3.py
"""
from liga import sql, vetores
from liga.banco import conexao, executar

executar("""DROP TABLE IF EXISTS chamados.indice CASCADE;
CREATE TABLE chamados.indice (chunk_id int PRIMARY KEY, doc_chave text, texto text, vetor vector(384));""",
         mostrar=False)

# indexa os pedacos
chunks = sql("SELECT chunk_id, doc_chave, texto FROM chamados.chunks ORDER BY chunk_id")
matriz = vetores(chunks["texto"].tolist())
con = conexao(); cur = con.cursor()
for (cid, chave, texto), v in zip(chunks.itertuples(index=False), matriz):
    cur.execute("INSERT INTO chamados.indice (chunk_id, doc_chave, texto, vetor) VALUES (%s,%s,%s,%s)",
                (int(cid), chave, texto, v))
con.close()
print("indexados:", len(chunks), "pedacos")
