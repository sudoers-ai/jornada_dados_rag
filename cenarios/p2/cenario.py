# -*- coding: utf-8 -*-
"""p2: o indice perdeu a origem (documento, versao e secao) de cada pedaco."""
from liga.assistente import preparar_chamado, apagar_chamado, top
from liga.banco import sql, valor
from liga.cenarios import Recusa

TROCA = "quantos dias eu tenho para trocar um produto?"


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
        raise Recusa("o chamado nao esta montado: abra de novo (make cenario c=p2)")
    if valor("SELECT to_regclass('chamados.indice') IS NULL"):
        return [(False, "ainda nao existe chamados.indice: rode o script (make rodar f=chamados/p2.py)")]
    faltam = {"doc_chave", "versao", "ordem"} - _colunas()
    if faltam:
        return [(False, "chamados.indice precisa das colunas de origem: %s" % ", ".join(sorted(faltam)))]
    nulos = valor("SELECT count(*) FROM chamados.indice WHERE doc_chave IS NULL OR versao IS NULL OR ordem IS NULL")
    if nulos:
        r.append((False, "%d pedaco(s) sem documento, versao ou ordem de origem" % nulos))
    else:
        r.append((True, "todo pedaco registra documento, versao e ordem"))
    orfas = valor("SELECT count(*) FROM chamados.indice i WHERE NOT EXISTS ("
                  "SELECT 1 FROM chamados.chunks c WHERE c.doc_chave=i.doc_chave AND c.versao=i.versao "
                  "AND c.ordem=i.ordem AND c.texto=i.texto)")
    if orfas:
        r.append((False, "a origem de %d pedaco(s) nao bate com chamados.chunks (versao ou ordem erradas)" % orfas))
    else:
        r.append((True, "a origem de cada pedaco bate com o pedaco de chamados.chunks"))
    achados = top("chamados.indice", TROCA, k=1)
    if achados and achados[0][0] == "politica_troca":
        r.append((True, "a resposta sobre troca e rastreavel ate a politica de troca"))
    else:
        r.append((False, "a resposta sobre troca nao aponta para a politica de troca (trouxe: %s)"
                         % (achados[0][0] if achados else "nada")))
    return r
