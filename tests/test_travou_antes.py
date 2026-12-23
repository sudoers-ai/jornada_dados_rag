# -*- coding: utf-8 -*-
"""
Etapa reprovada: o «Travou?» sai antes do resultado, e a ultima linha que a
conferencia escreve diz o que falta (quem le so o fim da saida ve isso).
Roda sem Docker e sem pacotes extras: a reprovacao e de mentira.

    python3 tests/test_travou_antes.py
"""
import contextlib
import io
import os
import re
import sys
import types

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)
ANSI = re.compile(r"\x1b\[[0-9;]*m")

BLOCO = ("🧭 Travou? Não há gabarito para baixar: os tokens de conhecimento "
         "vêm do que você mesmo resolve. Leia o «FAQ» do curso, rode make "
         "conferir e=%d para ver o que falta e peça ajuda na Recepção da "
         "Liga (o grupo em que você entra pelo link que o Cogno te envia no "
         "privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os "
         "colegas ajudam, e o Cogno responde com uma dica enigmática, nunca "
         "com a resposta pronta.")


def modulo(nome, **atributos):
    m = types.ModuleType(nome)
    m.__dict__.update(atributos)
    sys.modules[nome] = m
    return m


# o pacote de mentira evita o liga/__init__, que carrega o ambiente inteiro
modulo("liga", __path__=[os.path.join(RAIZ, "liga")])
modulo("liga.banco", A="", C="", F="", N="", R="", V="", conexao=None, sql=None, valor=None)
modulo("liga.cortar", FORMAS={})
modulo("liga.progresso", progresso=None)

import importlib  # noqa: E402

conferir = importlib.import_module("liga.conferir")


def problemas(nome, chamada, etapa, resultado):
    saida = io.StringIO()
    with contextlib.redirect_stdout(saida):
        chamada()
    texto = ANSI.sub("", saida.getvalue())
    ultima = [l.strip() for l in re.split(r"[\r\n]+", texto) if l.strip()][-1]
    falhas = []
    if BLOCO % etapa not in " ".join(texto.split()):
        falhas.append("%s: o bloco do «Travou?» nao saiu inteiro" % nome)
    if not ultima.startswith(resultado):
        falhas.append("%s: a ultima linha nao diz o que falta: %s" % (nome, ultima[:120]))
    return falhas


def main():
    conferir._ETAPAS[1] = lambda rel, *a: rel.erro("falta uma coisa inventada")
    falhas = problemas("make conferir e=1", lambda: conferir.conferiu(1, silencioso=False), 1,
                       "❌ 1 pendencia(s) na etapa 1.")
    for f in falhas:
        print("❌ " + f)
    if not falhas:
        print("✅ na etapa reprovada, a ultima linha diz o que falta")
    return 1 if falhas else 0


if __name__ == "__main__":
    raise SystemExit(main())
