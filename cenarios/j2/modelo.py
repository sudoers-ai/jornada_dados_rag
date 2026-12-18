# -*- coding: utf-8 -*-
"""
Chamado j2: o indexador do assistente (versao que le os arquivos crus).

Le cada arquivo de fonte.arquivos, extrai o texto, corta e indexa em
chamados.indice. Rode:

    make rodar f=chamados/j2.py
"""
from liga import vetores
from liga.banco import conexao, executar
from liga.corpus import extrair_texto
from liga.cortar import estrutura

executar("""DROP TABLE IF EXISTS chamados.indice CASCADE;
CREATE TABLE chamados.indice (id serial PRIMARY KEY, doc_chave text, versao int, texto text, vetor vector(384));""",
         mostrar=False)

con = conexao(); cur = con.cursor()
cur.execute("SELECT arquivo, formato, doc_chave, versao, conteudo FROM fonte.arquivos ORDER BY arquivo")
pedacos = []
for arquivo, formato, chave, versao, conteudo in cur.fetchall():
    # indexa TODO arquivo que chega
    texto = extrair_texto(formato, bytes(conteudo))
    for ped in estrutura(texto):
        pedacos.append((chave, versao, ped))

matriz = vetores([p[2] for p in pedacos])
for (chave, versao, ped), v in zip(pedacos, matriz):
    cur.execute("INSERT INTO chamados.indice (doc_chave, versao, texto, vetor) VALUES (%s,%s,%s,%s)",
                (chave, versao, ped, v))
con.close()
print("indexados:", len(pedacos), "pedacos")
