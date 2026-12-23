# -*- coding: utf-8 -*-
"""
Carrega a foto fixa do corpus no schema 'fonte': os documentos crus (bytes),
as perguntas de teste e os casos de controle de acesso. Le de corpus/.

Nao toca no schema 'aluno' (o seu trabalho), a nao ser com --limpar.

    --se-preciso   (make subir) so carrega se o corpus ainda nao esta no banco:
                   parar e voltar nao muda nada do que voce fez
"""
import hashlib
import json
import os
import sys

import psycopg2

from liga.banco import RAIZ, V, C, F, conexao

CORPUS = os.path.join(RAIZ, "corpus")


def carregado(cur):
    """A carga e uma transacao so: se a ultima tabela tem linhas, ela terminou."""
    cur.execute("SELECT to_regclass('fonte.controle_acesso') IS NOT NULL")
    if not cur.fetchone()[0]:
        return False
    cur.execute("SELECT EXISTS (SELECT 1 FROM fonte.controle_acesso)")
    return cur.fetchone()[0]


def igual_ao_curso(cur, manifesto):
    """O banco tem os mesmos documentos e perguntas da pasta corpus/?"""
    arquivos = set()
    for d in manifesto["documentos"]:
        with open(os.path.join(CORPUS, d["arquivo"]), "rb") as fh:
            arquivos.add((d["arquivo"], hashlib.md5(fh.read()).hexdigest()))
    try:
        cur.execute("SELECT arquivo, md5(conteudo) FROM fonte.arquivos")
        if set(cur.fetchall()) != arquivos:
            return False
        cur.execute("SELECT pergunta, doc_esperado, papel FROM fonte.perguntas")
        return set(cur.fetchall()) == {
            (p["pergunta"], p["doc_esperado"], p["papel"]) for p in manifesto["perguntas"]}
    except psycopg2.Error:                          # falta uma tabela ou uma coluna
        return False


def main(limpar=False, se_preciso=False):
    with open(os.path.join(CORPUS, "manifesto.json"), encoding="utf-8") as fh:
        manifesto = json.load(fh)
    con = conexao()
    con.autocommit = False
    cur = con.cursor()
    cur.execute("SET client_min_messages = warning")
    if se_preciso and carregado(cur):
        print("%s✅ O corpus ja esta no banco:%s o seu trabalho continua como voce deixou." % (V, F))
        if not igual_ao_curso(cur, manifesto):
            print("   O schema fonte esta diferente da pasta corpus/. Para recarregar: make carregar")
        con.close()
        return
    if limpar:
        cur.execute("DROP SCHEMA IF EXISTS aluno CASCADE; CREATE SCHEMA aluno;"
                    "DROP TABLE IF EXISTS fonte.arquivos, fonte.perguntas, fonte.controle_acesso CASCADE;")
    # TRUNCATE, e nao DROP: uma view do aluno sobre a fonte sobrevive a recarga
    cur.execute("""
        CREATE SCHEMA IF NOT EXISTS fonte;
        CREATE TABLE IF NOT EXISTS fonte.arquivos (
            arquivo text PRIMARY KEY, formato text, doc_chave text, titulo text,
            versao int, publicado_em date, classificacao text, status text, conteudo bytea);
        CREATE TABLE IF NOT EXISTS fonte.perguntas (
            id serial PRIMARY KEY, pergunta text, doc_esperado text, papel text);
        CREATE TABLE IF NOT EXISTS fonte.controle_acesso (
            id serial PRIMARY KEY, pergunta text, papel text, nunca text);
        TRUNCATE fonte.arquivos, fonte.perguntas, fonte.controle_acesso RESTART IDENTITY;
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
    con.commit()
    con.close()
    print("%s✅ Corpus carregado:%s %s%d arquivos, %d perguntas de teste%s" % (
        V, F, C, len(manifesto["documentos"]), len(manifesto["perguntas"]), F))


if __name__ == "__main__":
    main(limpar="--limpar" in sys.argv, se_preciso="--se-preciso" in sys.argv)
