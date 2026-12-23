# -*- coding: utf-8 -*-
"""
Executa os notebooks da trilha, em ordem, do jeito que o aluno faria.
Ferramenta de quem MANTEM o repositorio:

    make testar-trilha                 (cada etapa em branco reprova)
    make testar-trilha args=--salvar   (grava os executados em saida/)

Os notebooks originais NAO sao alterados. Antes, apaga o trabalho (o schema
aluno). Cada notebook, como o aluno o recebe (com a «Sua vez» em branco), tem de
rodar sem erro e a etapa tem de REPROVAR. Com as solucoes (liga/gabarito.py,
que so existe na prova privada), a mesma etapa tem de APROVAR em seguida.
"""
import os
import sys
import time

import nbformat
from nbconvert.preprocessors import ExecutePreprocessor

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga.banco import C, F, R, V                                # noqa: E402
from liga.conferir import conferiu                               # noqa: E402
from liga.etapas import ETAPAS, notebook                         # noqa: E402
from liga.limpar import limpar                                   # noqa: E402

try:
    from liga.gabarito import aplicar, resolvido
except ImportError:
    aplicar = resolvido = None


def so_reprova():
    """Prova publica: numa base sem nada feito, toda etapa reprova (nenhuma
    passa so por subir o ambiente). Nao roda notebook nem carrega o modelo."""
    limpar()
    for n, nome, _ in ETAPAS:
        if conferiu(n):
            print("%s❌ a etapa %d passa sem nada feito%s" % (R, n, F))
            return 1
        print("%s✅%s etapa %d reprova sem nada feito %s(%s)%s" % (V, F, n, C, nome, F))
    print("%s✅ todas as etapas reprovam sem nada feito%s" % (V, F))
    return 0


def rodar(n, nb, salvar):
    try:
        ExecutePreprocessor(timeout=1800, kernel_name="python3").preprocess(
            nb, {"metadata": {"path": os.path.join(RAIZ, "notebooks")}})
    finally:
        if salvar:
            os.makedirs(os.path.join(RAIZ, "saida"), exist_ok=True)
            nbformat.write(nb, os.path.join(RAIZ, "saida", os.path.basename(notebook(n))))


def main():
    if "--so-reprova" in sys.argv:
        return so_reprova()
    salvar = "--salvar" in sys.argv
    limpar()
    for n, _, _ in ETAPAS:
        inicio = time.time()
        try:
            rodar(n, nbformat.read(os.path.join(RAIZ, notebook(n)), as_version=4), salvar)
            if conferiu(n):
                print("%s❌ a prova da etapa %d passa com a «Sua vez» em branco%s" % (R, n, F))
                return 1
            if aplicar:
                rodar(n, resolvido(n), salvar)
        except Exception as e:      # noqa: BLE001
            print("%s❌ %s: %s%s" % (R, notebook(n), str(e)[-1500:], F))
            return 1
        if aplicar and not conferiu(n):
            print("%s❌ a prova da etapa %d nao fechou com a solucao%s" % (R, n, F))
            conferiu(n, silencioso=False)
            return 1
        print("%s✅ %s%s %s(%.0fs)%s" % (V, notebook(n), F, C, time.time() - inicio, F), flush=True)
    if not aplicar:
        print("%s✅ todas as etapas reprovam com a «Sua vez» em branco.%s" % (V, F))
        return 0
    return 0 if conferiu(None, silencioso=False) else 1


if __name__ == "__main__":
    raise SystemExit(main())
