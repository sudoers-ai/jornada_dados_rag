# -*- coding: utf-8 -*-
"""
Chamado j1: o indexador do assistente de atendimento.

Le os pedacos (chamados.chunks), gera os embeddings e grava o indice
(chamados.indice) que o assistente usa para buscar. Rode:

    make rodar f=chamados/j1.py
"""
from liga import sql, vetores
from liga.banco import conexao, executar

executar("""DROP TABLE IF EXISTS chamados.indice CASCADE;
CREATE TABLE chamados.indice (chunk_id int PRIMARY KEY, doc_chave text, texto text, vetor vector(384));""",
         mostrar=False)

# indexa os pedacos. OBS: tinha um documento "em revisao" que pedimos para pular.
chunks = sql("SELECT chunk_id, doc_chave, texto FROM chamados.chunks "
             "WHERE doc_chave <> 'politica_troca' ORDER BY chunk_id")
matriz = vetores(chunks["texto"].tolist())
con = conexao(); cur = con.cursor()
for (cid, chave, texto), v in zip(chunks.itertuples(index=False), matriz):
    cur.execute("INSERT INTO chamados.indice (chunk_id, doc_chave, texto, vetor) VALUES (%s,%s,%s,%s)",
                (int(cid), chave, texto, v))
con.close()
print("indexados:", len(chunks), "pedacos")
