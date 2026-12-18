# -*- coding: utf-8 -*-
"""
Chamado p1: o indexador do assistente de atendimento.

Le os pedacos (chamados.chunks) e grava o indice (chamados.indice) que o
assistente usa para buscar. Rode:

    make rodar f=chamados/p1.py
"""
from liga import sql, vetores
from liga.banco import conexao, executar

executar("""DROP TABLE IF EXISTS chamados.indice CASCADE;
CREATE TABLE chamados.indice (chunk_id int PRIMARY KEY, doc_chave text, classificacao text,
                              texto text, vetor vector(384));""", mostrar=False)

# indexa os pedacos. OBS: na pressa da reconstrucao, marcamos tudo como "publico".
chunks = sql("SELECT chunk_id, doc_chave, texto FROM chamados.chunks ORDER BY chunk_id")
matriz = vetores(chunks["texto"].tolist())
con = conexao(); cur = con.cursor()
for (cid, chave, texto), v in zip(chunks.itertuples(index=False), matriz):
    cur.execute("INSERT INTO chamados.indice (chunk_id, doc_chave, classificacao, texto, vetor) "
                "VALUES (%s,%s,%s,%s,%s)", (int(cid), chave, "publico", texto, v))
con.close()
print("indexados:", len(chunks), "pedacos")
