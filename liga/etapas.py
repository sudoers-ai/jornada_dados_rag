# -*- coding: utf-8 -*-
"""A trilha: numero da etapa, nome e pasta do roteiro / notebook."""

ETAPAS = [
    (1, "Os documentos",        "01_os_documentos"),
    (2, "Três formas de cortar", "02_tres_formas_de_cortar"),
    (3, "O índice vetorial",    "03_o_indice_vetorial"),
    (4, "Permissões",           "04_permissoes"),
    (5, "Frescor",              "05_frescor"),
    (6, "A verificação",        "06_a_verificacao"),
]


def pasta(n):
    return "trilha/%s" % ETAPAS[n - 1][2]


def notebook(n):
    return "notebooks/%s.ipynb" % ETAPAS[n - 1][2]
