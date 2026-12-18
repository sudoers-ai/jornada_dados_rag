# -*- coding: utf-8 -*-
"""j3: o assistente mostra uma promocao vencida e a versao antiga da politica."""
from liga.assistente import preparar_chamado, apagar_chamado, chaves, top
from liga.banco import valor
from liga.cenarios import Recusa

TROCA = "quantos dias eu tenho para trocar um produto?"
PROMO = "promocao de frete gratis de natal"


def abrir():
    preparar_chamado()


def desfazer():
    apagar_chamado()


def _texto(pergunta, k=5):
    return " ".join(x[1] for x in top("chamados.indice", pergunta, k)).lower()


def conferir(aberto_em):
    r = []
    if valor("SELECT to_regclass('chamados.chunks') IS NULL"):
        raise Recusa("o chamado nao esta montado: abra de novo (make cenario c=j3)")
    if valor("SELECT to_regclass('chamados.indice') IS NULL"):
        r.append((False, "ainda nao existe chamados.indice: rode o script (make rodar f=chamados/j3.py)"))
        return r
    if "promocao_natal" in chaves("chamados.indice", PROMO, k=5):
        r.append((False, "a promocao de natal (arquivada) ainda aparece na busca"))
    else:
        r.append((True, "a promocao arquivada nao aparece mais"))
    troca = _texto(TROCA)
    if "7 dias corridos" in troca:
        r.append((False, "a politica de troca vencida (versao 1, '7 dias') ainda aparece"))
    elif "30 dias corridos" in troca:
        r.append((True, "a busca traz a politica vigente ('30 dias'), e nao a vencida ('7 dias')"))
    else:
        r.append((False, "a busca nao trouxe a politica de troca vigente"))
    if "politica_troca" not in chaves("chamados.indice", TROCA):
        r.append((False, "a pergunta sobre troca nao acha a politica de troca"))
    else:
        r.append((True, "a pergunta sobre troca acha a politica de troca"))
    return r
