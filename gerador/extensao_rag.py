# -*- coding: utf-8 -*-
"""
Extensao da disciplina de RAG sobre o MOMENTO da Liga.

O corpus de documentos da disciplina passa a citar os PRODUTOS e as CATEGORIAS
do MOMENTO congelado da Liga (o universo canonico, semente 42), entregue pela
imagem so-de-dados liga-dados num volume montado em /momento. Esta extensao
NAO altera nenhuma linha do momento: ela so LE os produtos e monta, a partir
deles, o catalogo de produtos (um documento publico do corpus). A estrutura do
corpus e as perguntas de teste continuam as mesmas.

Deterministico e so com a biblioteca padrao. Regenera o arquivo versionado:

    python -m gerador.extensao_rag        # reescreve corpus/catalogo_produtos.html
"""
import csv
import glob
import os

MOMENTO = os.getenv("MOMENTO", "v1-padrao-2026-09")
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# As categorias do catalogo publico, na ordem, e quantos produtos de cada listar.
# Deterministico: os primeiros produtos por id dentro da categoria.
# cada item: (categoria no momento, titulo exibido ao aluno, quantos listar)
VITRINE = [("Informatica", "Informática", 3), ("Eletronicos", "Eletrônicos", 3)]

CATEGORIAS = {
    1: "Eletronicos", 2: "Vestuario", 3: "Livros", 4: "Alimentos",
    5: "Moveis", 6: "Informatica", 7: "Beleza", 8: "Esportes",
    9: "Brinquedos", 10: "Ferramentas", 11: "Automotivo", 12: "Pet",
}


def diretorio_momento(momento=MOMENTO, raiz_env="LIGA_MOMENTO_DIR"):
    candidatos = []
    env = os.getenv(raiz_env)
    if env:
        candidatos += [os.path.join(env, momento), env]
    candidatos += [os.path.join("/momento", momento), "/momento"]
    for d in candidatos:
        if os.path.isdir(d) and os.path.isfile(os.path.join(d, "produtos.csv")):
            return d
    for base in ("/momento", env):
        if base and os.path.isdir(base):
            subs = [p for p in glob.glob(os.path.join(base, "*")) if os.path.isdir(p)]
            if len(subs) == 1 and os.path.isfile(os.path.join(subs[0], "produtos.csv")):
                return subs[0]
    return None


def _categorias(d):
    caminho = os.path.join(d, "categorias.csv")
    mapa = {}
    if os.path.isfile(caminho):
        with open(caminho, encoding="utf-8") as f:
            for campos in csv.reader(f):
                if len(campos) >= 2:
                    mapa[int(campos[0])] = campos[1]
    return mapa or dict(CATEGORIAS)


def ler_produtos(momento=MOMENTO):
    """Le os produtos do momento: id, id_categoria, nome, categoria. Nao altera nada."""
    d = diretorio_momento(momento)
    if not d:
        raise FileNotFoundError(
            "nao encontrei o momento '%s'. Rode: make instalar  "
            "(ou aponte LIGA_MOMENTO_DIR para a pasta com produtos.csv)" % momento)
    cats = _categorias(d)
    produtos = []
    with open(os.path.join(d, "produtos.csv"), encoding="utf-8") as f:
        for campos in csv.reader(f):
            if len(campos) < 4:
                continue
            pid, cid = int(campos[0]), int(campos[1])
            produtos.append({"id": pid, "id_categoria": cid,
                             "nome": campos[2], "categoria": cats.get(cid, str(cid))})
    produtos.sort(key=lambda p: p["id"])
    return produtos


def _vitrine(produtos):
    por_categoria = {}
    for p in produtos:
        por_categoria.setdefault(p["categoria"], []).append(p)
    linhas = []
    for cat, titulo, n in VITRINE:
        escolhidos = por_categoria.get(cat, [])[:n]
        linhas.append((titulo, [p["nome"] for p in escolhidos]))
    return linhas


def catalogo_html(momento=MOMENTO):
    """O catalogo publico, montado a partir dos produtos do momento."""
    vitrine = _vitrine(ler_produtos(momento))
    p = ['<!DOCTYPE html>',
         '<html lang="pt-br"><head><meta charset="utf-8"><title>Catalogo de Produtos</title></head>',
         '<body>',
         '<h1>Catálogo de Produtos da Liga Sudoers</h1>']
    for titulo, nomes in vitrine:
        p.append("<h2>%s</h2>" % titulo)
        if len(nomes) >= 2:
            lista = ", ".join(nomes[:-1]) + " e " + nomes[-1]
        else:
            lista = nomes[0] if nomes else ""
        p.append("<p>Na linha de %s você encontra o %s, direto do catálogo oficial da Liga Sudoers.</p>"
                 % (titulo.lower(), lista))
    p.append("<h2>Como comprar</h2>")
    p.append("<p>Todos os produtos do catálogo são vendidos pelo site da Liga Sudoers, "
             "com entrega para todo o Brasil.</p>")
    p += ['</body></html>', '']
    return "\n".join(p)


def gerar(destino=None):
    destino = destino or os.path.join(RAIZ, "corpus", "catalogo_produtos.html")
    html = catalogo_html()
    with open(destino, "w", encoding="utf-8") as f:
        f.write(html)
    print("  escrito:", os.path.relpath(destino, RAIZ))


if __name__ == "__main__":
    gerar()
