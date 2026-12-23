# -*- coding: utf-8 -*-
"""
Confere se a documentacao e os notebooks dizem a MESMA coisa. Roda sem Docker:

    make testar-docs

  1. todo link relativo e ancora interna citados nos .md existem;
  2. todo `make <alvo>` citado existe, e todo e=N e uma etapa;
  3. todo arquivo `pasta/arquivo` citado em codigo no texto existe;
  4. os notebooks estao em dia com scripts/notebooks/ e SEM saida;
  5. a celula «# SUA VEZ (etapa N)» de cada notebook vem em branco.
"""
import ast
import json
import os
import re
import sys
from urllib.parse import unquote

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V, R, F = "\033[92m", "\033[91m", "\033[0m"
erros, n_links, n_make = [], 0, 0


def ler(c):
    with open(os.path.join(RAIZ, c), encoding="utf-8") as fh:
        return fh.read()


def arquivos(ext):
    for raiz, pastas, nomes in os.walk(RAIZ):
        pastas[:] = [p for p in pastas if p not in {".git", "saida", "entregas", ".ipynb_checkpoints", "respostas"}]
        for n in sorted(nomes):
            if n.endswith(ext):
                yield os.path.relpath(os.path.join(raiz, n), RAIZ)


def ancora(titulo):
    t = re.sub(r"[`*]", "", titulo.strip().lower())
    return re.sub(r"[^\w\- ]", "", t).replace(" ", "-")


def ancoras(md):
    return {ancora(t) for t in re.findall(r"^#+ (.*)$", ler(md), re.M)}


_mkfiles = ["Makefile"] + [f for f in ("liga.mk",) if os.path.isfile(os.path.join(RAIZ, f))]
alvos = set()
for _mk in _mkfiles:
    alvos |= set(re.findall(r"^([a-zA-Z0-9_-]+):", ler(_mk), re.M))
etapas = sorted(d for d in os.listdir(os.path.join(RAIZ, "trilha")) if re.match(r"\d\d_", d))
textos = [(m, ler(m)) for m in arquivos(".md")] + [
    (n, "\n".join("".join(c["source"]) for c in json.loads(ler(n))["cells"] if c["cell_type"] == "markdown"))
    for n in arquivos(".ipynb")]

for arq, texto in textos:
    for alvo in re.findall(r"\]\(([^)\s]+)", re.sub(r"```.*?```", "", texto, flags=re.S)):
        if re.match(r"(https?|mailto):", alvo):
            continue
        n_links += 1
        caminho, _, anc = unquote(alvo).partition("#")
        destino = os.path.normpath(os.path.join(os.path.dirname(arq), caminho)) if caminho else arq
        if not os.path.exists(os.path.join(RAIZ, destino)):
            erros.append("%s: link quebrado -> %s" % (arq, alvo))
        elif anc and destino.endswith(".md") and anc not in ancoras(destino):
            erros.append("%s: ancora inexistente -> %s" % (arq, alvo))
    for alvo, resto in re.findall(r"\bmake ([a-z][a-z0-9_-]*)([^\n`|]*)", texto):
        if alvo in ("command", "git"):
            continue
        n_make += 1
        if alvo not in alvos:
            erros.append("%s: `make %s` nao existe" % (arq, alvo))
        for e in re.findall(r"\be=(\d+)", resto):
            if not 1 <= int(e) <= len(etapas):
                erros.append("%s: etapa %s nao existe" % (arq, e))
    for c in re.findall(r"`((?:notebooks|liga|carga|scripts|docs|trilha|tests|cenarios|corpus)/[\w./-]+\.\w+)`", texto):
        if not os.path.exists(os.path.join(RAIZ, c)):
            erros.append("%s: arquivo citado nao existe -> %s" % (arq, c))

for fonte in arquivos(".txt"):
    if not fonte.startswith(os.path.join("scripts", "notebooks")):
        continue
    nb = os.path.join("notebooks", os.path.basename(fonte).replace(".txt", ".ipynb"))
    if not os.path.exists(os.path.join(RAIZ, nb)):
        erros.append("%s: falta o notebook (rode make notebooks)" % nb)
        continue
    cel = json.loads(ler(nb))["cells"]
    blocos = [b.strip() for b in re.split(r"^=== \w+\n", ler(fonte), flags=re.M)[1:]]
    if blocos != ["".join(c["source"]).strip() for c in cel]:
        erros.append("%s: desatualizado (rode make notebooks)" % nb)
    if any(c.get("outputs") or c.get("execution_count") for c in cel if c["cell_type"] == "code"):
        erros.append("%s: tem saida (rode make notebooks)" % nb)

# a resposta da trilha nao fica no repositorio publico: nem alvo make, nem
# arquivo, nem a oferta dela nos textos
_ALVO = "gabarito"
if re.search(r"^%s[\w-]*:" % _ALVO, open(os.path.join(RAIZ, "Makefile"), encoding="utf-8").read(), re.M):
    erros.append("Makefile: o alvo %s* nao volta ao repositorio publico" % _ALVO)
for _pasta, _subs, _nomes in os.walk(RAIZ):
    _subs[:] = [s for s in _subs if s not in (".git", "__pycache__", "saida", "trabalho",
                                              "chamados", "dados", "carga", "tests")]
    for _n in _nomes:
        _rel = os.path.relpath(os.path.join(_pasta, _n), RAIZ).replace(os.sep, "/")
        if _rel.startswith(_ALVO + "/") or _n.startswith(_ALVO):
            erros.append("%s: a resposta da trilha nao fica no repositorio publico" % _rel)
        elif _n.endswith((".md", ".py", ".sh", ".txt", ".ipynb")):
            with open(os.path.join(_pasta, _n), encoding="utf-8", errors="ignore") as _fh:
                if "make " + _ALVO in _fh.read():
                    erros.append("%s: oferece make %s" % (_rel, _ALVO))

# a secao de ajuda que o «Travou?» manda ler tem de existir no curso
_titulos, _citadas = set(), []
for _pasta, _subs, _nomes in os.walk(RAIZ):
    _subs[:] = [s for s in _subs if s not in (".git", "__pycache__", "saida", "trabalho",
                                              "chamados", "dados", "tests")]
    for _n in _nomes:
        if not _n.endswith((".md", ".py")):
            continue
        with open(os.path.join(_pasta, _n), encoding="utf-8", errors="ignore") as _fh:
            _txt = _fh.read()
        if _n.endswith(".md"):
            _titulos |= {re.sub(r"^#{1,6}\s+\W*", "", l).strip()
                         for l in _txt.splitlines() if re.match(r"#{1,6}\s", l)}
        _citadas += [(os.path.relpath(os.path.join(_pasta, _n), RAIZ), c)
                     for c in re.findall(r"Leia o «([^»]+)» d[oa] ", _txt)]
for _arq, _nome in _citadas:
    if _nome not in _titulos:
        erros.append("%s: manda ler «%s», que nao e titulo de secao do curso" % (_arq, _nome))

# a «Sua vez» vem em branco: a celula marcada so atribui None ou []
for _d in etapas:
    _n, _nb = int(_d[:2]), os.path.join("notebooks", _d + ".ipynb")
    _marcadas = ["".join(c["source"]) for c in json.loads(ler(_nb))["cells"]
                 if c["cell_type"] == "code" and "".join(c["source"]).startswith("# SUA VEZ (etapa %d)" % _n)]
    if len(_marcadas) != 1:
        erros.append("%s: precisa de uma celula «# SUA VEZ (etapa %d)»" % (_nb, _n))
        continue
    for _no in ast.parse(_marcadas[0]).body:
        if not (isinstance(_no, ast.Assign) and (
                (isinstance(_no.value, ast.Constant) and _no.value.value is None)
                or (isinstance(_no.value, ast.List) and not _no.value.elts))):
            erros.append("%s: a «Sua vez» veio preenchida" % _nb)
            break

print("links: %d   comandos make: %d   etapas: %d" % (n_links, n_make, len(etapas)))
for e in erros:
    print("%s❌%s %s" % (R, F, e))
if erros:
    sys.exit(1)
print("%s✅ Documentacao e notebooks consistentes.%s" % (V, F))
