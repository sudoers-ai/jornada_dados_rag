# -*- coding: utf-8 -*-
"""
(Manutencao) Gera os PDFs do corpus a partir das fontes em corpus/_fonte_pdf/*.txt.
Deterministico: a data de criacao e fixa, entao os bytes sao sempre os mesmos.
Precisa do fpdf2 (nao faz parte do ambiente do aluno):

    pip install fpdf2==2.8.1 && python scripts/gerar_corpus.py
"""
import datetime
import glob
import os

from fpdf import FPDF

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTE = os.path.join(RAIZ, "corpus", "_fonte_pdf")
DATA = datetime.datetime(2026, 1, 1, 12, 0, 0)


def gerar(txt):
    nome = os.path.basename(txt)[:-4] + ".pdf"
    with open(txt, encoding="utf-8") as fh:
        linhas = fh.read().splitlines()
    pdf = FPDF()
    pdf.set_creation_date(DATA)
    pdf.set_author("Liga Sudoers")
    pdf.add_page()
    pdf.set_font("Helvetica", size=12)
    for i, linha in enumerate(linhas):
        if not linha.strip():
            pdf.ln(4)
            continue
        estilo = "B" if i == 0 else ""
        pdf.set_font("Helvetica", style=estilo, size=14 if i == 0 else 12)
        pdf.multi_cell(0, 7, linha)
        pdf.ln(2)
    saida = os.path.join(RAIZ, "corpus", nome)
    pdf.output(saida)
    print("  escrito:", os.path.relpath(saida, RAIZ))


if __name__ == "__main__":
    for txt in sorted(glob.glob(os.path.join(FONTE, "*.txt"))):
        gerar(txt)
