# -*- coding: utf-8 -*-
"""
A busca no indice vetorial: embute a pergunta e traz os pedacos mais parecidos,
pela distancia do cosseno (<=> do pgvector).

    make buscar q="como troco um produto?"            (papel interno, ve tudo)
    make buscar q="procedimento de reembolso" papel=cliente

A busca respeita o que a trilha for construindo: a partir da etapa 4, o papel
'cliente' nao ve documento interno; a partir da etapa 5, os documentos vencidos
somem do resultado.
"""
import sys

from liga.banco import C, F, N, conexao, valor
from liga.embeddings import vetor_np


def _colunas_indice():
    tem = {}
    for t in ("acesso", "vigencia"):
        tem[t] = bool(valor(
            "SELECT to_regclass('aluno.%s') IS NOT NULL" % t))
    return tem


def buscar(pergunta, papel="interno", k=3, aplicar_acesso=True, aplicar_vigencia=True):
    """Devolve ate k linhas (doc_chave, classificacao, distancia, texto)."""
    if valor("SELECT to_regclass('aluno.indice') IS NULL"):
        raise RuntimeError("o indice ainda nao existe (aluno.indice). Faca a etapa 3.")
    tem = _colunas_indice()
    usa_acesso = tem["acesso"] and aplicar_acesso
    usa_vigencia = tem["vigencia"] and aplicar_vigencia
    sel = ["i.doc_chave"]
    juntas = ""
    onde = []
    if usa_acesso:
        sel.append("a.classificacao")
        juntas += " LEFT JOIN aluno.acesso a USING (chunk_id)"
        if papel != "interno":
            onde.append("COALESCE(a.classificacao, 'publico') = 'publico'")
    else:
        sel.append("'publico' AS classificacao")
    if usa_vigencia:
        juntas += " LEFT JOIN aluno.vigencia g USING (chunk_id)"
        onde.append("COALESCE(g.vigente, TRUE)")
    sel.append("i.vetor <=> %(v)s AS distancia")
    sel.append("left(i.texto, 240) AS texto")
    filtro = (" WHERE " + " AND ".join(onde)) if onde else ""
    consulta = ("SELECT %s FROM aluno.indice i%s%s ORDER BY i.vetor <=> %%(v)s LIMIT %d"
                % (", ".join(sel), juntas, filtro, k))
    con = conexao()
    try:
        cur = con.cursor()
        cur.execute(consulta, {"v": vetor_np(pergunta)})
        cols = [d[0] for d in cur.description]
        return [dict(zip(cols, linha)) for linha in cur.fetchall()]
    finally:
        con.close()


def main(args):
    if not args:
        print("uso: make buscar q=\"sua pergunta\" papel=cliente|interno")
        return 2
    pergunta = args[0]
    papel = (args[1] if len(args) > 1 and args[1] else "interno").strip().lower()
    if papel not in ("cliente", "interno"):
        papel = "interno"
    try:
        linhas = buscar(pergunta, papel)
    except Exception as e:                           # noqa: BLE001
        print("%s❌ %s%s" % ("\033[91m", e, F))
        return 1
    print()
    print("  %s%s%s  %s(papel: %s)%s" % (N, pergunta, F, C, papel, F))
    print()
    if not linhas:
        print("  (nada encontrado para este papel)")
    for i, l in enumerate(linhas, 1):
        print("  %d. %s%s%s  %s[%s · dist %.3f]%s" % (
            i, N, l["doc_chave"], F, C, l["classificacao"], l["distancia"], F))
        print("     " + l["texto"].replace("\n", " ")[:160])
    print()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
