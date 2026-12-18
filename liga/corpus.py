# -*- coding: utf-8 -*-
"""
Ferramentas de ingestao de documentos: extrair texto de PDF e HTML, limpar e
comparar. Os notebooks compoem o pipeline com estas pecas; a prova olha o
resultado (as tabelas do schema aluno), nao como voce chegou nele.
"""
import hashlib
import io
import re


def de_html(conteudo):
    """Texto limpo de um documento HTML (sem marcacao, sem script/style)."""
    from bs4 import BeautifulSoup
    sopa = BeautifulSoup(conteudo, "lxml")
    for tag in sopa(["script", "style"]):
        tag.decompose()
    return normalizar(sopa.get_text("\n"))


def de_pdf(conteudo):
    """Texto de um PDF (uma pagina por quebra)."""
    from pypdf import PdfReader
    leitor = PdfReader(io.BytesIO(conteudo))
    return normalizar("\n".join(p.extract_text() or "" for p in leitor.pages))


def extrair_texto(formato, conteudo):
    """Despacha pela extensao: 'html' ou 'pdf'. conteudo e bytes."""
    if isinstance(conteudo, memoryview):
        conteudo = conteudo.tobytes()
    if formato == "html":
        return de_html(conteudo)
    if formato == "pdf":
        return de_pdf(conteudo)
    raise ValueError("formato desconhecido: %s" % formato)


def normalizar(texto):
    """Tira espacos repetidos e linhas em branco a mais; mantem os paragrafos."""
    linhas = [re.sub(r"[ \t]+", " ", l).strip() for l in texto.splitlines()]
    out, vazia = [], False
    for l in linhas:
        if l:
            out.append(l)
            vazia = False
        elif not vazia:
            out.append("")
            vazia = True
    return "\n".join(out).strip()


def impressao(texto):
    """A 'impressao digital' do texto: documentos iguais tem a mesma. Para deduplicar."""
    return hashlib.sha256(re.sub(r"\s+", " ", texto.lower()).strip().encode("utf-8")).hexdigest()
