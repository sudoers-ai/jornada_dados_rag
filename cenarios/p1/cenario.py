# -*- coding: utf-8 -*-
"""p1: o indice do assistente serve o manual interno para o cliente."""
from liga.assistente import preparar_chamado, apagar_chamado, chaves
from liga.banco import sql, valor
from liga.cenarios import Recusa

PERGUNTA_INTERNA = "qual e o procedimento interno de reembolso?"


def abrir():
    preparar_chamado()


def desfazer():
    apagar_chamado()


def _colunas():
    return set(sql("SELECT column_name FROM information_schema.columns "
                   "WHERE table_schema='chamados' AND table_name='indice'")["column_name"])


def conferir(aberto_em):
    r = []
    if valor("SELECT to_regclass('chamados.chunks') IS NULL"):
        raise Recusa("o chamado nao esta montado: abra de novo (make cenario c=p1)")
    if valor("SELECT to_regclass('chamados.indice') IS NULL"):
        return [(False, "ainda nao existe chamados.indice: rode o script (make rodar f=chamados/p1.py)")]
    if "classificacao" not in _colunas():
        return [(False, "chamados.indice precisa da coluna classificacao (o pedaco herda a do documento)")]
    erradas = valor("SELECT count(*) FROM chamados.indice i JOIN chamados.chunks c USING (chunk_id) "
                    "WHERE i.classificacao IS DISTINCT FROM c.classificacao")
    internos = valor("SELECT count(*) FROM chamados.indice WHERE classificacao='interno'")
    if erradas or not internos:
        r.append((False, "a classificacao dos pedacos nao bate com a dos documentos (%s erradas, %s internos)"
                         % (erradas, internos)))
    else:
        r.append((True, "cada pedaco herdou a classificacao do seu documento (%d internos)" % internos))
    casos = sql("SELECT pergunta, nunca FROM fonte.controle_acesso ORDER BY id")
    vazou = [c["pergunta"] for _, c in casos.iterrows()
             if c["nunca"] in chaves("chamados.indice", c["pergunta"], k=5, filtro="AND classificacao = 'publico'")]
    if vazou:
        r.append((False, "o manual interno apareceu para o cliente em %d pergunta(s)" % len(vazou)))
    else:
        r.append((True, "o manual interno nunca aparece para o cliente (%d perguntas testadas)" % len(casos)))
    if "manual_interno" in chaves("chamados.indice", PERGUNTA_INTERNA, k=5):
        r.append((True, "o manual interno continua acessivel para o papel interno"))
    else:
        r.append((False, "o manual interno sumiu ate para o papel interno: o filtro so vale para o cliente"))
    pub = sql("SELECT pergunta, doc_esperado FROM fonte.perguntas WHERE papel='cliente' ORDER BY id")
    falhas = [p["pergunta"] for _, p in pub.iterrows()
              if p["doc_esperado"] not in chaves("chamados.indice", p["pergunta"], k=3,
                                                  filtro="AND classificacao = 'publico'")]
    if falhas:
        r.append((False, "%d pergunta(s) publica(s) nao acharam o documento certo para o cliente" % len(falhas)))
    else:
        r.append((True, "as perguntas publicas acham o documento certo para o cliente"))
    return r
