# -*- coding: utf-8 -*-
"""
A prova de cada etapa.

    make conferir e=3        (no terminal)
    conferir(3)              (no notebook)
    make conferir            (todas)

A conferencia olha o ESTADO, nao o que voce digitou. Cada etapa grava o seu
resultado no schema 'aluno'; a prova confere esse resultado contra a foto fixa
do schema 'fonte'. O modelo de embeddings tem os pesos fixos e nao sorteia:
a prova refaz a busca na sua maquina e exige o mesmo resultado em qualquer
maquina.

  etapa 1  aluno.documentos: todo documento entra, com versao e data, sem duplicata
  etapa 2  aluno.chunks: as tres formas de cortar, batendo com o texto dos documentos
  etapa 3  aluno.indice: os embeddings; as perguntas de teste acham o documento certo
  etapa 4  aluno.acesso: o filtro de permissao; o documento interno nao vaza para o cliente
  etapa 5  aluno.vigencia + aluno.indice_versao: a politica vencida some do resultado
  etapa 6  aluno.avaliacao: a taxa de acerto passa da meta, e o controle de acesso vale
"""
import sys

from liga.banco import A, C, F, N, R, V, conexao, sql, valor
from liga.cortar import FORMAS
from liga.etapas import ETAPAS, notebook, pasta

ESTRATEGIA_INDICE = "estrutura"   # a forma de cortar que a trilha indexa (etapa 3)
K = 3                              # quantos resultados a busca traz
META = 0.80                        # a taxa de acerto minima da verificacao (etapa 6)


class _Relatorio:
    def __init__(self):
        self.linhas, self.pend = [], []

    def ok(self, texto):
        self.linhas.append("  %s✅%s %s" % (V, F, texto))

    def erro(self, texto, *detalhes):
        self.pend.append(texto)
        self.linhas.append("  %s❌%s %s" % (R, F, texto))
        for d in detalhes:
            self.linhas.append("       %s" % d)


def _onde(etapa, nome):
    return "preencha %s na célula «Sua vez» de %s e rode o notebook até o fim" % (nome, notebook(etapa))


def _tem(tabela):
    return bool(valor("SELECT to_regclass('aluno.%s') IS NOT NULL" % tabela))


def _colunas(tabela):
    return set(sql("SELECT column_name FROM information_schema.columns "
                   "WHERE table_schema='aluno' AND table_name = :t", t=tabela)["column_name"])


# ---------------------------------------------------------------- etapa 1
def _etapa_1(rel):
    if not _tem("documentos"):
        rel.erro("ainda nao existe aluno.documentos",
                 "a etapa 1 le fonte.arquivos, extrai o texto e grava os documentos",
                 _onde(1, "a lista escolhidos"))
        return
    cols = _colunas("documentos")
    faltam = {"doc_id", "doc_chave", "versao", "publicado_em", "classificacao", "texto"} - cols
    if faltam:
        rel.erro("aluno.documentos precisa das colunas: %s" % ", ".join(sorted(faltam)))
        return
    esperado = valor("SELECT count(DISTINCT (doc_chave, versao)) FROM fonte.arquivos")
    n = valor("SELECT count(*) FROM aluno.documentos")
    dups = valor("SELECT count(*) FROM (SELECT doc_chave, versao FROM aluno.documentos "
                 "GROUP BY 1,2 HAVING count(*) > 1) d")
    if n != esperado or dups:
        rel.erro("sao %d documentos distintos (chave + versao) na fonte, e aluno.documentos tem %d%s"
                 % (esperado, n, " com duplicata" if dups else ""),
                 "o arquivo repetido entra uma vez so", _onde(1, "a lista escolhidos"))
    else:
        rel.ok("%d documentos, um por versao, sem duplicata" % n)
    sem = valor("SELECT count(*) FROM aluno.documentos WHERE versao IS NULL OR publicado_em IS NULL")
    if sem:
        rel.erro("%d documento(s) sem versao ou sem data" % sem)
    else:
        rel.ok("todo documento tem versao e data de publicacao")
    # a extracao de PDF e HTML funcionou?
    provas = [("faq", "rastreio"), ("privacidade", "exclus"), ("manual_interno", "reembolso"),
              ("catalogo", "informatica")]
    ruins = [ch for ch, termo in provas
             if not valor("SELECT bool_or(lower(texto) LIKE '%%%s%%') FROM aluno.documentos "
                          "WHERE doc_chave = '%s'" % (termo, ch))]
    if ruins:
        rel.erro("o texto de %s nao veio como esperado" % ", ".join(ruins),
                 "confira a extracao de PDF (pypdf) e de HTML (beautifulsoup)")
    else:
        rel.ok("o texto de PDF e de HTML foi extraido (conferido por amostragem)")
    interno = valor("SELECT classificacao FROM aluno.documentos WHERE doc_chave='manual_interno' LIMIT 1")
    if interno != "interno":
        rel.erro("o manual interno chegou como '%s', e deveria ser 'interno'" % interno,
                 "a classificacao vem da fonte (fonte.arquivos.classificacao)")
    else:
        rel.ok("a classificacao de cada documento veio da fonte (o manual e interno)")


# ---------------------------------------------------------------- etapa 2
def _etapa_2(rel):
    if not _tem("documentos"):
        rel.erro("faca a etapa 1 primeiro (aluno.documentos nao existe)", _onde(1, "a lista escolhidos"))
        return
    if not _tem("chunks"):
        rel.erro("ainda nao existe aluno.chunks",
                 "a etapa 2 corta cada documento de tres formas: fixo, sobreposto e estrutura",
                 _onde(2, "a lista pedacos"))
        return
    cols = _colunas("chunks")
    faltam = {"doc_id", "chunk_id", "doc_chave", "estrategia", "ordem", "texto"} - cols
    if faltam:
        rel.erro("aluno.chunks precisa das colunas: %s" % ", ".join(sorted(faltam)))
        return
    docs = sql("SELECT doc_id, doc_chave, versao, texto FROM aluno.documentos ORDER BY doc_chave, versao")
    seus = sql("SELECT doc_id, estrategia, ordem, texto FROM aluno.chunks")
    certos = {(int(d), est, n, p) for d, t in zip(docs["doc_id"], docs["texto"])
              for est, corta in FORMAS.items() for n, p in enumerate(corta(t))}
    if {(int(d), e, int(o), t) for d, e, o, t in seus.itertuples(index=False)} != certos:
        rel.erro("ha pedaco com documento, ordem ou texto trocado",
                 "a ordem comeca em 0 em cada documento, e o texto e o que a funcao de cortar devolveu")
    for est, corta in FORMAS.items():
        esperado = sum(len(corta(t)) for t in docs["texto"])
        n = valor("SELECT count(*) FROM aluno.chunks WHERE estrategia = '%s'" % est)
        if n != esperado:
            rel.erro("a forma '%s' deu %d pedacos, e o esperado e %d" % (est, n, esperado),
                     "use liga.cortar.%s sobre o texto de cada documento" % est)
        else:
            rel.ok("'%s': %d pedacos, como o esperado" % (est, n))
    fixo = valor("SELECT coalesce(sum(length(texto)),0) FROM aluno.chunks WHERE estrategia='fixo'")
    sob = valor("SELECT coalesce(sum(length(texto)),0) FROM aluno.chunks WHERE estrategia='sobreposto'")
    if sob <= fixo:
        rel.erro("a forma 'sobreposto' nao tem sobra: ela deveria repetir texto entre pedacos vizinhos")
    else:
        rel.ok("'sobreposto' repete texto entre pedacos vizinhos (%d caracteres a mais que 'fixo')"
               % (sob - fixo))


# ---------------------------------------------------------------- busca
def _chaves(pergunta, papel="interno", k=K, acesso=True, vigencia=True):
    from liga.busca import buscar
    return [l["doc_chave"] for l in buscar(pergunta, papel, k, acesso, vigencia)]


def _textos(pergunta, papel="interno", k=K, acesso=True, vigencia=True):
    from liga.busca import buscar
    return " ".join(l["texto"] for l in buscar(pergunta, papel, k, acesso, vigencia)).lower()


# ---------------------------------------------------------------- etapa 3
def _etapa_3(rel):
    if not _tem("chunks"):
        rel.erro("faca a etapa 2 primeiro (aluno.chunks nao existe)", _onde(2, "a lista pedacos"))
        return
    if not _tem("indice"):
        rel.erro("ainda nao existe aluno.indice",
                 "a etapa 3 gera os embeddings dos pedacos '%s' e os guarda como vetor" % ESTRATEGIA_INDICE,
                 _onde(3, "matriz"))
        return
    cols = _colunas("indice")
    faltam = {"chunk_id", "doc_chave", "texto", "vetor"} - cols
    if faltam:
        rel.erro("aluno.indice precisa das colunas: %s" % ", ".join(sorted(faltam)))
        return
    esperado = valor("SELECT count(*) FROM aluno.chunks WHERE estrategia='%s'" % ESTRATEGIA_INDICE)
    n = valor("SELECT count(*) FROM aluno.indice")
    if n != esperado:
        rel.erro("aluno.indice tem %d vetores, e os pedacos '%s' sao %d"
                 % (n, ESTRATEGIA_INDICE, esperado),
                 "indexe os pedacos da forma '%s'" % ESTRATEGIA_INDICE)
    else:
        rel.ok("%d pedacos '%s' indexados" % (n, ESTRATEGIA_INDICE))
    dim = valor("SELECT vector_dims(vetor) FROM aluno.indice LIMIT 1")
    if dim != 384:
        rel.erro("cada vetor deveria ter 384 dimensoes, e tem %s" % dim)
        return
    rel.ok("cada vetor tem 384 dimensoes (o modelo all-MiniLM-L6-v2)")
    perguntas = sql("SELECT pergunta, doc_esperado, papel FROM fonte.perguntas ORDER BY id")
    erros = []
    for _, p in perguntas.iterrows():
        achados = _chaves(p["pergunta"], p["papel"], acesso=False, vigencia=False)
        if p["doc_esperado"] not in achados:
            erros.append(p["pergunta"])
    if erros:
        rel.erro("%d de %d perguntas de teste nao acharam o documento certo no top-%d"
                 % (len(erros), len(perguntas), K), "a primeira: \"%s\"" % erros[0])
    else:
        rel.ok("as %d perguntas de teste acharam o documento certo no top-%d" % (len(perguntas), K))


def _uma_por_pedaco(rel, tabela, etapa):
    """Cada pedaco do indice aparece uma vez, e so uma, na tabela do aluno."""
    ids = list(sql("SELECT chunk_id FROM aluno.%s" % tabela)["chunk_id"])
    faltam = set(sql("SELECT chunk_id FROM aluno.indice")["chunk_id"]) - set(ids)
    if faltam or len(ids) != len(set(ids)):
        rel.erro("aluno.%s precisa de uma linha para cada pedaco do indice (%d faltando, %d repetidas)"
                 % (tabela, len(faltam), len(ids) - len(set(ids))),
                 "um documento pode ter mais de uma versao: ligue o pedaco ao documento pelo doc_id")


# ---------------------------------------------------------------- etapa 4
def _etapa_4(rel):
    if not _tem("indice"):
        rel.erro("faca a etapa 3 primeiro (aluno.indice nao existe)", _onde(3, "matriz"))
        return
    if not _tem("acesso"):
        rel.erro("ainda nao existe aluno.acesso",
                 "a etapa 4 propaga a classificacao de cada documento para os seus pedacos",
                 _onde(4, "consulta_acesso"))
        return
    if {"chunk_id", "classificacao"} - _colunas("acesso"):
        rel.erro("aluno.acesso precisa das colunas chunk_id e classificacao")
        return
    _uma_por_pedaco(rel, "acesso", 4)
    # a classificacao bate com a fonte (via o documento do pedaco)?
    erradas = valor("""
        SELECT count(*) FROM aluno.acesso a
        JOIN aluno.indice i USING (chunk_id)
        JOIN (SELECT DISTINCT doc_chave, classificacao FROM fonte.arquivos) f USING (doc_chave)
        WHERE a.classificacao IS DISTINCT FROM f.classificacao""")
    internos = valor("SELECT count(*) FROM aluno.acesso WHERE classificacao='interno'")
    if erradas or not internos:
        rel.erro("a classificacao dos pedacos nao bate com a dos documentos (%s erradas, %s internos)"
                 % (erradas, internos), "o pedaco herda a classificacao do documento de onde saiu")
    else:
        rel.ok("cada pedaco herdou a classificacao do seu documento (%d internos)" % internos)
    # o documento interno nao vaza para o cliente
    casos = sql("SELECT pergunta, papel, nunca FROM fonte.controle_acesso ORDER BY id")
    vazou = []
    for _, c in casos.iterrows():
        if c["nunca"] in _chaves(c["pergunta"], c["papel"], k=5, vigencia=False):
            vazou.append(c["pergunta"])
    if vazou:
        rel.erro("o documento interno apareceu para o cliente em %d pergunta(s)" % len(vazou),
                 "a primeira: \"%s\"" % vazou[0])
    else:
        rel.ok("o documento interno nunca aparece para o cliente (%d perguntas testadas)" % len(casos))
    # ...e continua acessivel para quem pode
    interna = sql("SELECT pergunta, doc_esperado FROM fonte.perguntas WHERE papel='interno' LIMIT 1")
    if len(interna):
        p = interna.iloc[0]
        if p["doc_esperado"] in _chaves(p["pergunta"], "interno", k=5, vigencia=False):
            rel.ok("o documento interno continua acessivel para o papel interno")
        else:
            rel.erro("o documento interno sumiu ate para o papel interno: o filtro so vale para o cliente")


# ---------------------------------------------------------------- etapa 5
def _etapa_5(rel):
    if not _tem("indice"):
        rel.erro("faca a etapa 3 primeiro (aluno.indice nao existe)", _onde(3, "matriz"))
        return
    if not _tem("vigencia"):
        rel.erro("ainda nao existe aluno.vigencia",
                 "a etapa 5 marca como vigente so a ultima versao de cada documento ativo",
                 _onde(5, "consulta_vigencia"))
        return
    if {"chunk_id", "vigente"} - _colunas("vigencia"):
        rel.erro("aluno.vigencia precisa das colunas chunk_id e vigente")
        return
    # vigente = o documento do pedaco esta ativo E e a ultima versao da sua chave
    _uma_por_pedaco(rel, "vigencia", 5)
    docs = sql("SELECT doc_id, doc_chave, versao, status FROM aluno.documentos")
    valem = {}
    for d in docs[docs["status"] == "ativo"].sort_values("versao").itertuples():
        valem[d.doc_chave] = d.doc_id
    doc_do = dict(sql("SELECT chunk_id, doc_id FROM aluno.chunks").itertuples(index=False))
    seus = sql("SELECT chunk_id, vigente FROM aluno.vigencia")
    if any(v is not None and str(v) not in ("True", "False") for v in seus["vigente"].tolist()):
        rel.erro("a coluna 'vigente' precisa ser verdadeiro ou falso (true ou false), sem aspas e sem 0 ou 1",
                 _onde(5, "consulta_vigencia"))
        return
    erradas = sum(1 for c, v in seus.itertuples(index=False)
                  if v is None or bool(v) != (doc_do.get(c) in valem.values()))
    if erradas:
        rel.erro("a vigencia de %s pedaco(s) nao bate" % erradas,
                 "vigente = documento ativo E a ultima versao da sua chave")
    else:
        rel.ok("so a ultima versao de cada documento ativo esta vigente")
    if not _tem("indice_versao") or "versao" not in _colunas("indice_versao"):
        rel.erro("falta aluno.indice_versao com uma coluna 'versao'",
                 "o indice ganha um numero de versao quando muda")
    else:
        v = valor("SELECT max(versao) FROM aluno.indice_versao")
        if v and v >= 1:
            rel.ok("o indice tem um numero de versao (%d)" % v)
        else:
            rel.erro("aluno.indice_versao esta vazia ou com versao invalida")
    # a politica vencida (v1, '7 dias') some; a vigente (v2, '30 dias') aparece
    troca = _textos("quantos dias para trocar um produto?", "cliente")
    if "7 dias corridos" in troca:
        rel.erro("a politica de troca vencida (versao 1, '7 dias') ainda aparece na busca")
    elif "30 dias corridos" in troca:
        rel.ok("a busca traz a politica de troca vigente ('30 dias'), e nao a vencida ('7 dias')")
    else:
        rel.erro("a busca nao trouxe a politica de troca vigente")
    natal = _textos("promocao de frete gratis de natal", "cliente", k=5)
    if "natal2025" in natal or "encerrada" in natal:
        rel.erro("a promocao de natal arquivada ainda aparece na busca")
    else:
        rel.ok("o documento arquivado (promocao de natal) nao aparece mais")


# ---------------------------------------------------------------- etapa 6
def _posicao(v):
    """A posicao gravada pelo aluno; None quando vazia (ou nao e um numero)."""
    try:
        n = int(v)
    except (TypeError, ValueError, OverflowError):
        return None
    return n if n > 0 else None


def _etapa_6(rel):
    if not (_tem("acesso") and _tem("vigencia")):
        rel.erro("faca as etapas 4 e 5 primeiro (aluno.acesso e aluno.vigencia)",
                 _onde(4, "consulta_acesso"), _onde(5, "consulta_vigencia"))
        return
    if not _tem("avaliacao"):
        rel.erro("ainda nao existe aluno.avaliacao",
                 "a etapa 6 roda as perguntas de teste e marca se o documento esperado foi achado",
                 _onde(6, "a lista resultados"))
        return
    cols = _colunas("avaliacao")
    if {"pergunta", "doc_esperado", "encontrado", "posicao"} - cols:
        rel.erro("aluno.avaliacao precisa das colunas pergunta, doc_esperado, encontrado e posicao")
        return
    perguntas = sql("SELECT pergunta, doc_esperado, papel FROM fonte.perguntas ORDER BY id")
    reg = sql("SELECT pergunta, doc_esperado, encontrado, posicao FROM aluno.avaliacao")
    if len(reg) < len(perguntas):
        rel.erro("aluno.avaliacao tem %d perguntas, e a fonte tem %d" % (len(reg), len(perguntas)))
        return
    # a verdade: a conferencia refaz a busca (indice + acesso + vigencia)
    certos = divergentes = 0
    mapa = {(r["pergunta"], r["doc_esperado"]): (bool(r["encontrado"]), _posicao(r["posicao"]))
            for _, r in reg.iterrows()}
    for _, p in perguntas.iterrows():
        achados = _chaves(p["pergunta"], p["papel"], k=K)
        verdade = p["doc_esperado"] in achados
        certos += verdade
        verdade = (verdade, achados.index(p["doc_esperado"]) + 1 if verdade else None)
        aluno = mapa.get((p["pergunta"], p["doc_esperado"]))
        if aluno is None or aluno != verdade:
            divergentes += 1
    recall = certos / len(perguntas)
    if divergentes:
        rel.erro("as suas colunas 'encontrado' e 'posicao' divergem da conferencia em %d pergunta(s)" % divergentes,
                 "o 'encontrado' e: o documento esperado esta no top-%d da busca completa?" % K,
                 "a 'posicao' e o lugar dele nessa busca, comecando em 1 (o primeiro, se ele aparecer mais de uma vez); vazia quando nao achou")
    else:
        rel.ok("a sua avaliacao bate com a conferencia nas %d perguntas" % len(perguntas))
    if recall + 1e-9 < META:
        rel.erro("a taxa de acerto e %.0f%%, abaixo da meta de %.0f%%" % (100 * recall, 100 * META))
    else:
        rel.ok("a taxa de acerto e %.0f%% (meta: %.0f%%)" % (100 * recall, 100 * META))
    # o controle de acesso tambem na verificacao
    casos = sql("SELECT pergunta, papel, nunca FROM fonte.controle_acesso ORDER BY id")
    vazou = sum(1 for _, c in casos.iterrows()
                if c["nunca"] in _chaves(c["pergunta"], c["papel"], k=5))
    if vazou:
        rel.erro("na verificacao, o documento interno ainda vaza para o cliente (%d caso(s))" % vazou)
    else:
        rel.ok("na verificacao, o controle de acesso segue valendo (%d casos)" % len(casos))


_ETAPAS = {1: _etapa_1, 2: _etapa_2, 3: _etapa_3, 4: _etapa_4, 5: _etapa_5, 6: _etapa_6}


def conferir(etapa=None):
    conferiu(etapa, silencioso=False)


def conferiu(etapa=None, silencioso=True):
    if etapa in (None, "", "todas"):
        return all([conferiu(n, silencioso) for n, _, _ in ETAPAS])
    try:
        etapa = int(etapa)
        assert 1 <= etapa <= len(ETAPAS)
    except (ValueError, AssertionError):
        print("%s❌ Nao conheco a etapa '%s'.%s Use um numero de 1 a %d." % (R, etapa, F, len(ETAPAS)))
        return False
    rel = _Relatorio()
    try:
        _ETAPAS[etapa](rel)
    except Exception as e:                           # noqa: BLE001
        rel.erro("a conferencia parou: %s" % (str(e).splitlines() or [repr(e)])[0][:160],
                 "o ambiente esta no ar e carregado? make status")
    if not silencioso:
        nome = ETAPAS[etapa - 1][1]
        print()
        print("%sConferindo a etapa %d%s  %s(%s)%s" % (N, etapa, F, C, nome, F))
        print()
        print("\n".join(rel.linhas))
        print()
        if rel.pend:
            print("%s   🧭 Travou? Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve.\n"
                  "   Leia o «FAQ» do curso, rode make conferir e=%d para ver o que falta e peça ajuda na Recepção da Liga (o grupo em que você entra pelo link que o Cogno te envia\n"
                  "   no privado ao entrar na Liga): cole essa saída e marque o Oráculo.\n"
                  "   Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.%s"
                  % (C, etapa, F))
            print()
            print("   %sRoteiro: %s/README.md%s" % (C, pasta(etapa), F))
            print("%s❌ %d pendencia(s) na etapa %d.%s Corrija e confira de novo." % (R, len(rel.pend), etapa, F))
        else:
            print("%s✅ Etapa %d concluida!%s" % (V, etapa, F))
        print()
    return not rel.pend


def main():
    return 0 if conferiu(sys.argv[1] if len(sys.argv) > 1 else "todas", silencioso=False) else 1


if __name__ == "__main__":
    raise SystemExit(main())
