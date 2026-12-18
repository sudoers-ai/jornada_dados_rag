# -*- coding: utf-8 -*-
"""
Chamado p3: a reindexacao da madrugada.

Roda toda noite para por os pedacos (chamados.chunks) no indice do assistente
(chamados.indice). Rode:

    make rodar f=chamados/p3.py
"""
from liga import sql, vetores
from liga.banco import conexao, executar

# cria o indice se ainda nao existir e insere TODOS os pedacos, toda vez
executar("""CREATE TABLE IF NOT EXISTS chamados.indice (
    id serial PRIMARY KEY, chunk_id int, doc_chave text, texto text,
    vetor vector(384), indexado_em timestamptz DEFAULT now());""", mostrar=False)

chunks = sql("SELECT chunk_id, doc_chave, texto FROM chamados.chunks ORDER BY chunk_id")
matriz = vetores(chunks["texto"].tolist())
con = conexao(); cur = con.cursor()
for (cid, chave, texto), v in zip(chunks.itertuples(index=False), matriz):
    cur.execute("INSERT INTO chamados.indice (chunk_id, doc_chave, texto, vetor) VALUES (%s,%s,%s,%s)",
                (int(cid), chave, texto, v))
con.close()
print("indexados:", len(chunks), "pedacos")
