# -*- coding: utf-8 -*-
"""
Chamado s2: o indexador do assistente (o que vai para o ar).

Le os pedacos (chamados.chunks) e grava o indice que o assistente usa para
responder clientes. Rode:

    make rodar f=chamados/s2.py
"""
from liga import sql, vetores
from liga.banco import conexao, executar

executar("""DROP TABLE IF EXISTS chamados.indice CASCADE;
CREATE TABLE chamados.indice (chunk_id int PRIMARY KEY, doc_chave text, classificacao text,
                              vigente boolean, texto text, vetor vector(384));""", mostrar=False)

# reconstrucao rapida: poe tudo no ar como publico e vigente
chunks = sql("SELECT chunk_id, doc_chave, texto FROM chamados.chunks ORDER BY chunk_id")
matriz = vetores(chunks["texto"].tolist())
con = conexao(); cur = con.cursor()
for (cid, chave, texto), v in zip(chunks.itertuples(index=False), matriz):
    cur.execute("INSERT INTO chamados.indice (chunk_id, doc_chave, classificacao, vigente, texto, vetor) "
                "VALUES (%s,%s,%s,%s,%s,%s)", (int(cid), chave, "publico", True, texto, v))
con.close()
print("indexados:", len(chunks), "pedacos")
