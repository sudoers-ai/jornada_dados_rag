# -*- coding: utf-8 -*-
"""
Introspeccao do MOMENTO que a disciplina usa:

    python -m liga.momento qual        imprime o nome do momento
    python -m liga.momento conferir    confere que o momento bate com o esperado

O momento vem imutavel da familia de imagens (liga-dados), montado em /momento.
O catalogo do corpus (corpus/catalogo_produtos.html) e um EXTRATO do momento,
montado por gerador/extensao_rag.py. Esta disciplina so LE o momento; nunca
altera uma linha dele.
"""
import os
import sys

MOMENTO = os.getenv("MOMENTO", "v1-padrao-2026-09")
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def qual():
    # imprime SO o nome do momento (o liga.mk usa esta saida em
    # liga-momento-instalado / conferir-momento).
    print(MOMENTO)
    return 0


def conferir():
    from gerador import extensao_rag as ext
    d = ext.diretorio_momento(MOMENTO)
    if not d:
        print("X momento '%s' nao encontrado: make instalar" % MOMENTO)
        return 1
    produtos = ext.ler_produtos(MOMENTO)
    if len(produtos) != 200:
        print("X o momento tem %d produtos; o esperado sao 200" % len(produtos))
        return 1
    # o catalogo versionado do corpus tem de ser o extrato do momento atual
    caminho = os.path.join(RAIZ, "corpus", "catalogo_produtos.html")
    if os.path.isfile(caminho):
        with open(caminho, encoding="utf-8") as f:
            atual = f.read()
        if atual.strip() != ext.catalogo_html(MOMENTO).strip():
            print("X corpus/catalogo_produtos.html nao bate com o momento %s" % MOMENTO)
            print("  rode: python -m gerador.extensao_rag")
            return 1
    print("OK momento %s: 200 produtos, catalogo do corpus confere" % MOMENTO)
    return 0


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "qual"
    raise SystemExit({"qual": qual, "conferir": conferir}.get(cmd, qual)())
