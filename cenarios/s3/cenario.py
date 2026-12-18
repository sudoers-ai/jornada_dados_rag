# -*- coding: utf-8 -*-
"""s3: nao ha teste de qualidade da busca; o aluno escreve os testes."""
import importlib.util
import os

from liga.assistente import preparar_chamado, apagar_chamado, top
from liga.banco import conexao, executar, sql, valor
from liga.cenarios import Recusa, TRABALHO
from liga.embeddings import vetores

_VETORES = None


def abrir():
    preparar_chamado()


def desfazer():
    apagar_chamado()


def _dados():
    return sql("""
        SELECT ch.chunk_id, ch.doc_chave, ch.classificacao, ch.texto,
               (ch.status='ativo' AND ch.versao = m.maxv) AS vigente_ok
        FROM chamados.chunks ch
        JOIN (SELECT doc_chave, max(versao) FILTER (WHERE status='ativo') AS maxv
              FROM chamados.chunks GROUP BY 1) m USING (doc_chave)
        ORDER BY ch.chunk_id""")


def _montar(variante):
    global _VETORES
    df = _dados()
    if _VETORES is None:
        _VETORES = vetores(df["texto"].tolist())
    executar("DROP TABLE IF EXISTS chamados.indice CASCADE;"
             "CREATE TABLE chamados.indice (chunk_id int PRIMARY KEY, doc_chave text, classificacao text,"
             " vigente boolean, texto text, vetor vector(384));", mostrar=False)
    con = conexao(); cur = con.cursor()
    for (_, row), v in zip(df.iterrows(), _VETORES):
        if variante == "faltando" and row["doc_chave"] == "privacidade":
            continue
        classif = "publico" if variante == "leak" else row["classificacao"]
        vig = True if variante == "velha" else bool(row["vigente_ok"])
        cur.execute("INSERT INTO chamados.indice (chunk_id, doc_chave, classificacao, vigente, texto, vetor)"
                    " VALUES (%s,%s,%s,%s,%s,%s)",
                    (int(row["chunk_id"]), row["doc_chave"], classif, vig, row["texto"], v))
    con.close()


def _buscar(pergunta, papel="cliente", k=5):
    filtro = " AND vigente"
    if papel == "cliente":
        filtro += " AND classificacao = 'publico'"
    return [{"doc_chave": c, "texto": t} for c, t in top("chamados.indice", pergunta, k, filtro)]


def _modulo_aluno():
    caminho = os.path.join(TRABALHO, "s3.py")
    if not os.path.isfile(caminho):
        raise Recusa("escreva os seus testes primeiro: chamados/s3.py (make cenario c=s3 criou o modelo)")
    spec = importlib.util.spec_from_file_location("testes_aluno_s3", caminho)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def _rodar(mod):
    try:
        res = mod.verificar(_buscar)
    except AssertionError as e:
        return [str(e) or "assert falhou"]
    return list(res) if res else []


def conferir(aberto_em):
    if valor("SELECT to_regclass('chamados.chunks') IS NULL"):
        raise Recusa("o chamado nao esta montado: abra de novo (make cenario c=s3)")
    mod = _modulo_aluno()
    if not hasattr(mod, "verificar"):
        return [(False, "o seu chamados/s3.py precisa definir a funcao verificar(buscar)")]
    r = []
    _montar("bom")
    p = _rodar(mod)
    if p:
        return [(False, "os seus testes reprovaram um indice saudavel: %s" % p[0])]
    r.append((True, "os seus testes aprovam o indice saudavel"))
    estragados = [("vaza o manual interno para o cliente", "leak"),
                  ("serve a politica vencida (7 dias)", "velha"),
                  ("perdeu o aviso de privacidade", "faltando")]
    for descricao, variante in estragados:
        _montar(variante)
        if _rodar(mod):
            r.append((True, "os seus testes pegam um indice que %s" % descricao))
        else:
            r.append((False, "os seus testes NAO pegaram um indice que %s" % descricao))
    return r
