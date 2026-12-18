# -*- coding: utf-8 -*-
"""j1: o indexador do assistente deixou a politica de troca de fora."""
from liga.assistente import preparar_chamado, apagar_chamado, chaves
from liga.banco import sql, valor
from liga.cenarios import Recusa

PERGUNTA = "como faco a troca de um produto que comprei?"
PUBLICOS = ["politica_troca", "faq", "catalogo", "privacidade"]


def abrir():
    preparar_chamado()


def desfazer():
    apagar_chamado()


def conferir(aberto_em):
    r = []
    if valor("SELECT to_regclass('chamados.chunks') IS NULL"):
        raise Recusa("o chamado nao esta montado: abra de novo (make cenario c=j1)")
    if valor("SELECT to_regclass('chamados.indice') IS NULL"):
        r.append((False, "ainda nao existe chamados.indice: rode o script (make rodar f=chamados/j1.py)"))
        return r
    achados = chaves("chamados.indice", PERGUNTA)
    if "politica_troca" not in achados:
        r.append((False, "a pergunta sobre troca nao acha a politica de troca (trouxe: %s)"
                         % (", ".join(achados) or "nada")))
    else:
        r.append((True, "a pergunta sobre troca acha a politica de troca"))
    presentes = set(sql("SELECT DISTINCT doc_chave FROM chamados.indice")["doc_chave"])
    faltam = [d for d in PUBLICOS if d not in presentes]
    if faltam:
        r.append((False, "faltam documentos publicos no indice: %s" % ", ".join(faltam)))
    else:
        r.append((True, "todos os documentos publicos estao no indice"))
    return r
