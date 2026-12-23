# -*- coding: utf-8 -*-
"""Atalhos usados nos notebooks: from liga import sql, executar, documentos, ..."""
from liga.banco import sql, executar, valor, motor, conexao, pronta, RAIZ
from liga.embeddings import vetor, vetores, DIM, MODELO
from liga.busca import buscar
from liga.conferir import conferir

__all__ = ["sql", "executar", "valor", "motor", "conexao", "pronta", "RAIZ",
           "vetor", "vetores", "DIM", "MODELO", "buscar", "conferir"]
