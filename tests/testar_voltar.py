# -*- coding: utf-8 -*-
"""
Parar e voltar outro dia nao apaga nada do aluno (roda no container, com o banco):

    make testar-voltar

antes   cria, num schema so do teste, uma tabela e uma view sobre o schema fonte
depois  as duas continuam la, e a view le o corpus inteiro
apagar  remove o schema do teste
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from liga.banco import executar, valor  # noqa: E402


def main(passo):
    if passo in ("antes", "apagar"):
        executar("DROP SCHEMA IF EXISTS teste_voltar CASCADE", mostrar=False)
    if passo == "antes":
        executar("CREATE SCHEMA teste_voltar;"
                 "CREATE TABLE teste_voltar.anotacao AS SELECT 1 AS n;"
                 "CREATE VIEW teste_voltar.titulos AS SELECT arquivo, titulo FROM fonte.arquivos", mostrar=False)
    if passo == "depois":
        for nome in ("anotacao", "titulos"):
            if valor("SELECT to_regclass('teste_voltar.%s') IS NULL" % nome):
                print("❌ parar e voltar apagou o que o aluno criou: teste_voltar.%s" % nome)
                return 1
        if valor("SELECT count(*) FROM teste_voltar.titulos") != valor("SELECT count(*) FROM fonte.arquivos"):
            print("❌ a view do aluno nao le mais o corpus")
            return 1
        print("✅ a tabela e a view do aluno continuam no banco")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1]))
