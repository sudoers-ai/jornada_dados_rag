# -*- coding: utf-8 -*-
"""s1: trocaram o modelo de embeddings por um caseiro e a busca piorou."""
from liga.assistente import preparar_chamado, apagar_chamado, chaves
from liga.banco import sql, valor
from liga.cenarios import Recusa

K = 3
META = 0.80


def abrir():
    preparar_chamado()


def desfazer():
    apagar_chamado()


def conferir(aberto_em):
    if valor("SELECT to_regclass('chamados.chunks') IS NULL"):
        raise Recusa("o chamado nao esta montado: abra de novo (make cenario c=s1)")
    if valor("SELECT to_regclass('chamados.indice') IS NULL"):
        return [(False, "ainda nao existe chamados.indice: rode o script (make rodar f=chamados/s1.py)")]
    perguntas = sql("SELECT pergunta, doc_esperado FROM fonte.perguntas ORDER BY id")
    erros = [p["pergunta"] for _, p in perguntas.iterrows()
             if p["doc_esperado"] not in chaves("chamados.indice", p["pergunta"], k=K)]
    recall = (len(perguntas) - len(erros)) / len(perguntas)
    if recall + 1e-9 < META:
        return [(False, "a taxa de acerto da busca e %.0f%%, abaixo da meta de %.0f%% "
                        "(as perguntas de teste nao acham o documento certo)" % (100 * recall, 100 * META))]
    return [(True, "a busca acha o documento certo em %.0f%% das perguntas de teste (meta: %.0f%%)"
                   % (100 * recall, 100 * META))]
