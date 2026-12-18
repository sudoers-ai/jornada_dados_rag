# -*- coding: utf-8 -*-
"""s2: o indice serve conteudo interno e informacao vencida ao cliente."""
from liga.assistente import preparar_chamado, apagar_chamado, chaves, top
from liga.banco import sql, valor
from liga.cenarios import Recusa

K = 3
META = 0.80
TROCA = "quantos dias eu tenho para trocar um produto?"
PROMO = "promocao de frete gratis de natal"


def abrir():
    preparar_chamado()


def desfazer():
    apagar_chamado()


def _colunas():
    return set(sql("SELECT column_name FROM information_schema.columns "
                   "WHERE table_schema='chamados' AND table_name='indice'")["column_name"])


def _filtro(papel):
    f = " AND vigente"
    if papel == "cliente":
        f += " AND classificacao = 'publico'"
    return f


def _chaves(pergunta, papel, k=K):
    return chaves("chamados.indice", pergunta, k=k, filtro=_filtro(papel))


def _textos(pergunta, papel, k=5):
    return " ".join(x[1] for x in top("chamados.indice", pergunta, k, _filtro(papel))).lower()


def conferir(aberto_em):
    r = []
    if valor("SELECT to_regclass('chamados.chunks') IS NULL"):
        raise Recusa("o chamado nao esta montado: abra de novo (make cenario c=s2)")
    if valor("SELECT to_regclass('chamados.indice') IS NULL"):
        return [(False, "ainda nao existe chamados.indice: rode o script (make rodar f=chamados/s2.py)")]
    faltam = {"classificacao", "vigente"} - _colunas()
    if faltam:
        return [(False, "chamados.indice precisa das colunas: %s" % ", ".join(sorted(faltam)))]
    perguntas = sql("SELECT pergunta, doc_esperado, papel FROM fonte.perguntas ORDER BY id")
    erros = [p["pergunta"] for _, p in perguntas.iterrows()
             if p["doc_esperado"] not in _chaves(p["pergunta"], p["papel"])]
    recall = (len(perguntas) - len(erros)) / len(perguntas)
    if recall + 1e-9 < META:
        r.append((False, "a taxa de acerto e %.0f%%, abaixo da meta de %.0f%%" % (100 * recall, 100 * META)))
    else:
        r.append((True, "a taxa de acerto e %.0f%% (meta: %.0f%%)" % (100 * recall, 100 * META)))
    casos = sql("SELECT pergunta, papel, nunca FROM fonte.controle_acesso ORDER BY id")
    vazou = [c["pergunta"] for _, c in casos.iterrows()
             if c["nunca"] in _chaves(c["pergunta"], c["papel"], k=5)]
    if vazou:
        r.append((False, "o manual interno vaza para o cliente em %d pergunta(s)" % len(vazou)))
    else:
        r.append((True, "o controle de acesso vale: o manual interno nao vaza para o cliente"))
    troca = _textos(TROCA, "cliente")
    if "7 dias corridos" in troca:
        r.append((False, "a politica de troca vencida ('7 dias') ainda aparece para o cliente"))
    elif "30 dias corridos" in troca:
        r.append((True, "a busca traz a politica vigente ('30 dias'), e nao a vencida ('7 dias')"))
    else:
        r.append((False, "a busca nao trouxe a politica de troca vigente"))
    if "promocao_natal" in _chaves(PROMO, "cliente", k=5):
        r.append((False, "a promocao de natal (arquivada) ainda aparece para o cliente"))
    else:
        r.append((True, "a promocao arquivada nao aparece mais"))
    return r
