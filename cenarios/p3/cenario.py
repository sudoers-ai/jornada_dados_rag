# -*- coding: utf-8 -*-
"""p3: a reindexacao da madrugada refaz o indice do zero e acumula."""
import os
import runpy
import time

from liga.assistente import preparar_chamado, apagar_chamado
from liga.banco import sql, valor, executar
from liga.cenarios import Recusa, TRABALHO


def abrir():
    preparar_chamado()


def desfazer():
    apagar_chamado()


def _colunas():
    return set(sql("SELECT column_name FROM information_schema.columns "
                   "WHERE table_schema='chamados' AND table_name='indice'")["column_name"])


def _rodar():
    caminho = os.path.join(TRABALHO, "p3.py")
    if not os.path.isfile(caminho):
        raise Recusa("rode o indexador primeiro: make rodar f=chamados/p3.py")
    runpy.run_path(caminho, run_name="__main__")


def _marcas():
    df = sql("SELECT chunk_id, indexado_em FROM chamados.indice")
    return {int(cid): me for cid, me in df.itertuples(index=False)}


def conferir(aberto_em):
    if valor("SELECT to_regclass('chamados.chunks') IS NULL"):
        raise Recusa("o chamado nao esta montado: abra de novo (make cenario c=p3)")
    # a conferencia roda o indexador duas vezes, como a rotina da madrugada
    executar("DROP TABLE IF EXISTS chamados.indice CASCADE;", mostrar=False)
    _rodar()
    if valor("SELECT to_regclass('chamados.indice') IS NULL"):
        return [(False, "o indexador nao criou chamados.indice")]
    if "indexado_em" not in _colunas():
        return [(False, "chamados.indice precisa da coluna indexado_em (quando cada pedaco foi indexado)")]
    antes = _marcas()
    time.sleep(1.1)
    _rodar()
    r = []
    dup = valor("SELECT count(*) - count(DISTINCT chunk_id) FROM chamados.indice")
    if dup:
        r.append((False, "o indice tem %d linha(s) repetida(s): a reindexacao acumulou" % dup))
    else:
        r.append((True, "rodar duas vezes nao duplicou nada"))
    depois = _marcas()
    comuns = set(antes) & set(depois)
    mudaram = [cid for cid in comuns if antes[cid] != depois[cid]]
    if not comuns or mudaram:
        r.append((False, "%d pedaco(s) que nao mudaram foram reprocessados (o indice foi refeito do zero)"
                         % (len(mudaram) or len(antes))))
    else:
        r.append((True, "os pedacos que nao mudaram nao foram reprocessados"))
    faltam = valor("SELECT count(*) FROM chamados.chunks c WHERE NOT EXISTS ("
                   "SELECT 1 FROM chamados.indice i WHERE i.chunk_id=c.chunk_id)")
    sobram = valor("SELECT count(*) FROM chamados.indice i WHERE NOT EXISTS ("
                   "SELECT 1 FROM chamados.chunks c WHERE c.chunk_id=i.chunk_id)")
    if faltam or sobram:
        r.append((False, "o indice nao tem exatamente os pedacos atuais (%s faltando, %s a mais)" % (faltam, sobram)))
    else:
        r.append((True, "o indice tem exatamente os pedacos atuais"))
    return r
