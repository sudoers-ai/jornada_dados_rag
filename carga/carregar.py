# -*- coding: utf-8 -*-
"""
Carrega a foto fixa do corpus no schema 'fonte': os documentos crus (bytes),
as perguntas de teste e os casos de controle de acesso. Le de corpus/.

Nao toca no schema 'aluno' (o seu trabalho), a nao ser com --limpar.
"""
import json
import os
import sys

from liga.banco import RAIZ, V, C, F, conexao

CORPUS = os.path.join(RAIZ, "corpus")


def main(limpar=False):
    with open(os.path.join(CORPUS, "manifesto.json"), encoding="utf-8") as fh:
        manifesto = json.load(fh)
    con = conexao()
    cur = con.cursor()
    cur.execute("SET client_min_messages = warning")
    if limpar:
        cur.execute("DROP SCHEMA IF EXISTS aluno CASCADE; CREATE SCHEMA aluno;")
    cur.execute("""
        CREATE SCHEMA IF NOT EXISTS fonte;
        DROP TABLE IF EXISTS fonte.arquivos, fonte.perguntas, fonte.controle_acesso CASCADE;
        CREATE TABLE fonte.arquivos (
            arquivo text PRIMARY KEY, formato text, doc_chave text, titulo text,
            versao int, publicado_em date, classificacao text, status text, conteudo bytea);
        CREATE TABLE fonte.perguntas (
            id serial PRIMARY KEY, pergunta text, doc_esperado text, papel text);
        CREATE TABLE fonte.controle_acesso (
            id serial PRIMARY KEY, pergunta text, papel text, nunca text);
    """)
    for d in manifesto["documentos"]:
        with open(os.path.join(CORPUS, d["arquivo"]), "rb") as fh:
            conteudo = fh.read()
        cur.execute(
            "INSERT INTO fonte.arquivos (arquivo, formato, doc_chave, titulo, versao, "
            "publicado_em, classificacao, status, conteudo) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)",
            (d["arquivo"], d["formato"], d["doc_chave"], d["titulo"], d["versao"],
             d["publicado_em"], d["classificacao"], d["status"], conteudo))
    for p in manifesto["perguntas"]:
        cur.execute("INSERT INTO fonte.perguntas (pergunta, doc_esperado, papel) VALUES (%s,%s,%s)",
                    (p["pergunta"], p["doc_esperado"], p["papel"]))
    for a in manifesto["controle_acesso"]:
        cur.execute("INSERT INTO fonte.controle_acesso (pergunta, papel, nunca) VALUES (%s,%s,%s)",
                    (a["pergunta"], a["papel"], a["nunca"]))
    con.close()
    print("%s✅ Corpus carregado:%s %s%d arquivos, %d perguntas de teste%s" % (
        V, F, C, len(manifesto["documentos"]), len(manifesto["perguntas"]), F))


if __name__ == "__main__":
    main(limpar="--limpar" in sys.argv)
