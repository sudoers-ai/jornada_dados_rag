# -*- coding: utf-8 -*-
"""O seu placar na trilha:  make progresso  ou  progresso()"""
from liga.banco import A, C, F, N, V, valor
from liga.conferir import conferiu
from liga.etapas import ETAPAS

TABELA = {1: "documentos", 2: "chunks", 3: "indice", 4: "acesso", 5: "vigencia", 6: "avaliacao"}


def _comecou(n):
    try:
        return bool(valor("SELECT to_regclass('aluno.%s') IS NOT NULL" % TABELA[n]))
    except Exception:                                # noqa: BLE001
        return False


def progresso():
    feitas = 0
    print()
    print("%sO seu placar%s" % (N, F))
    print()
    for n, nome, _ in ETAPAS:
        ok = conferiu(n)
        if ok:
            feitas += 1
            estado = "%s✅ concluida%s" % (V, F)
        elif _comecou(n):
            estado = "%s⚠️  com pendencias: make conferir e=%d%s" % (A, n, F)
        else:
            estado = "%s⏳ a fazer%s" % (C, F)
        print("  Etapa %d  %-24s %s" % (n, nome, estado))
    total = len(ETAPAS)
    print()
    print("  %s  %d de %d etapas concluidas" % ("█" * feitas + "░" * (total - feitas), feitas, total))
    if feitas == total:
        print("  %s🏁 Trilha completa. Siga para os chamados: make cenarios%s" % (V, F))
    print()


if __name__ == "__main__":
    progresso()
