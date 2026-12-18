# -*- coding: utf-8 -*-
"""j2: o assistente indexou o mesmo documento duas vezes (um arquivo era copia)."""
from liga.assistente import preparar_chamado, apagar_chamado, chaves
from liga.banco import sql, valor
from liga.cenarios import Recusa

PERGUNTA = "quantos dias eu tenho para trocar um produto?"


def abrir():
    preparar_chamado()


def desfazer():
    apagar_chamado()


def conferir(aberto_em):
    r = []
    if valor("SELECT to_regclass('chamados.documentos') IS NULL"):
        raise Recusa("o chamado nao esta montado: abra de novo (make cenario c=j2)")
    if valor("SELECT to_regclass('chamados.indice') IS NULL"):
        r.append((False, "ainda nao existe chamados.indice: rode o script (make rodar f=chamados/j2.py)"))
        return r
    dup = valor("SELECT count(*) FROM (SELECT doc_chave, versao, texto FROM chamados.indice "
                "GROUP BY 1,2,3 HAVING count(*) > 1) d")
    if dup:
        r.append((False, "o indice tem %d pedaco(s) repetido(s): o arquivo copia entrou de novo" % dup))
    else:
        r.append((True, "nao ha pedaco repetido no indice"))
    versoes = valor("SELECT count(DISTINCT versao) FROM chamados.indice WHERE doc_chave='politica_troca'")
    if versoes != 2:
        r.append((False, "a politica de troca deveria ter as 2 versoes no indice, e tem %s" % versoes))
    else:
        r.append((True, "as duas versoes da politica de troca estao no indice"))
    if "politica_troca" not in chaves("chamados.indice", PERGUNTA):
        r.append((False, "a pergunta sobre troca nao acha a politica de troca"))
    else:
        r.append((True, "a pergunta sobre troca acha a politica de troca"))
    return r
