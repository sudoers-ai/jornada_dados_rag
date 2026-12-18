# -*- coding: utf-8 -*-
"""
Apoio aos chamados do dia a dia: o assistente de atendimento tem o seu proprio
indice, no schema 'chamados'. Estas funcoes preparam a foto do corpus para o
chamado (documentos e pedacos) e fazem a busca sobre uma tabela de vetores.

O schema 'chamados' e so dos chamados: eles nao tocam em 'fonte' nem em 'aluno'.
"""
from liga.banco import conexao, executar, sql
from liga.cortar import estrutura
from liga.corpus import extrair_texto
from liga.embeddings import vetor_np


def preparar_chamado():
    """Monta chamados.documentos e chamados.chunks a partir da foto fixa (fonte).
    Deterministico e sem modelo: so o texto cortado pela estrutura."""
    executar("CREATE SCHEMA IF NOT EXISTS chamados;", mostrar=False)
    executar("DROP TABLE IF EXISTS chamados.indice CASCADE;", mostrar=False)
    executar("DROP TABLE IF EXISTS chamados.documentos CASCADE;"
             "CREATE TABLE chamados.documentos (doc_id serial PRIMARY KEY, doc_chave text, titulo text,"
             " versao int, publicado_em date, classificacao text, status text, texto text);", mostrar=False)
    con = conexao(); cur = con.cursor()
    cur.execute("SELECT arquivo, formato, doc_chave, titulo, versao, publicado_em, classificacao, status,"
                " conteudo FROM fonte.arquivos ORDER BY arquivo")
    vistos = set()
    for arquivo, formato, chave, titulo, versao, pub, classif, status, conteudo in cur.fetchall():
        if (chave, versao) in vistos:
            continue
        vistos.add((chave, versao))
        texto = extrair_texto(formato, conteudo)
        cur.execute("INSERT INTO chamados.documentos (doc_chave, titulo, versao, publicado_em,"
                    " classificacao, status, texto) VALUES (%s,%s,%s,%s,%s,%s,%s)",
                    (chave, titulo, versao, pub, classif, status, texto))
    con.close()
    executar("DROP TABLE IF EXISTS chamados.chunks CASCADE;"
             "CREATE TABLE chamados.chunks (chunk_id serial PRIMARY KEY, doc_id int, doc_chave text,"
             " versao int, status text, classificacao text, ordem int, texto text);", mostrar=False)
    docs = sql("SELECT doc_id, doc_chave, versao, status, classificacao, texto FROM chamados.documentos ORDER BY doc_id")
    con = conexao(); cur = con.cursor()
    for _, d in docs.iterrows():
        for ordem, pedaco in enumerate(estrutura(d["texto"])):
            cur.execute("INSERT INTO chamados.chunks (doc_id, doc_chave, versao, status, classificacao, ordem, texto)"
                        " VALUES (%s,%s,%s,%s,%s,%s,%s)",
                        (int(d["doc_id"]), d["doc_chave"], int(d["versao"]), d["status"], d["classificacao"], ordem, pedaco))
    con.close()


def apagar_chamado():
    executar("DROP TABLE IF EXISTS chamados.documentos, chamados.chunks, chamados.indice CASCADE;", mostrar=False)


def top(tabela, pergunta, k=3, filtro=""):
    """As k linhas mais proximas (doc_chave, texto) de 'pergunta' na 'tabela'."""
    con = conexao(); cur = con.cursor()
    try:
        cur.execute("SELECT doc_chave, left(texto, 200) FROM %s WHERE TRUE %s "
                    "ORDER BY vetor <=> %%(v)s LIMIT %%(k)s" % (tabela, filtro),
                    {"v": vetor_np(pergunta), "k": k})
        return cur.fetchall()
    finally:
        con.close()


def chaves(tabela, pergunta, k=3, filtro=""):
    return [r[0] for r in top(tabela, pergunta, k, filtro)]
