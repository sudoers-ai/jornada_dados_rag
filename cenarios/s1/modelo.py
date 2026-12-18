# -*- coding: utf-8 -*-
"""
Chamado s1: o indexador do assistente.

Le os pedacos (chamados.chunks) e grava o indice do assistente. Rode:

    make rodar f=chamados/s1.py
"""
import numpy as np

from liga import sql
from liga.banco import conexao, executar


def embutir(textos):
    """Modelo de embeddings "leve", escrito aqui para poupar CPU: conta os
    caracteres de cada texto em 384 baldes e normaliza. Nao entende significado."""
    matriz = np.zeros((len(textos), 384), dtype="float32")
    for i, texto in enumerate(textos):
        for caractere in texto.lower():
            matriz[i, ord(caractere) % 384] += 1.0
        norma = np.linalg.norm(matriz[i]) or 1.0
        matriz[i] /= norma
    return matriz


executar("""DROP TABLE IF EXISTS chamados.indice CASCADE;
CREATE TABLE chamados.indice (chunk_id int PRIMARY KEY, doc_chave text, texto text, vetor vector(384));""",
         mostrar=False)

chunks = sql("SELECT chunk_id, doc_chave, texto FROM chamados.chunks ORDER BY chunk_id")
matriz = embutir(chunks["texto"].tolist())
con = conexao(); cur = con.cursor()
for (cid, chave, texto), v in zip(chunks.itertuples(index=False), matriz):
    cur.execute("INSERT INTO chamados.indice (chunk_id, doc_chave, texto, vetor) VALUES (%s,%s,%s,%s)",
                (int(cid), chave, texto, v))
con.close()
print("indexados:", len(chunks), "pedacos")
