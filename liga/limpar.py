# -*- coding: utf-8 -*-
"""Apaga o SEU trabalho (o schema aluno) para refazer a trilha:  make recomecar"""
from liga.banco import F, V, executar


def limpar():
    executar("DROP SCHEMA IF EXISTS aluno CASCADE; CREATE SCHEMA aluno;", mostrar=False)
    print("%s✅ Trabalho apagado:%s o schema aluno esta vazio. A foto fixa (fonte) continua." % (V, F))


if __name__ == "__main__":
    limpar()
