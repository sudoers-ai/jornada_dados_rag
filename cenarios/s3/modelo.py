# -*- coding: utf-8 -*-
"""
Chamado s3: os seus testes de qualidade da busca.

Escreva a funcao verificar(buscar): ela recebe uma funcao de busca e devolve a
lista de problemas que encontrar no indice (lista vazia = indice saudavel).

    buscar(pergunta, papel="cliente", k=5) -> [{"doc_chave": ..., "texto": ...}, ...]

O "make conferir c=s3" roda os seus testes contra um indice bom (tem que
aprovar) e contra indices estragados (tem que reprovar cada um).
"""


def verificar(buscar):
    problemas = []
    # por enquanto so confere que a busca devolve alguma coisa
    if not buscar("como faco uma troca?"):
        problemas.append("a busca de troca nao devolveu nada")
    return problemas


if __name__ == "__main__":
    print("Os seus testes estao na funcao verificar(buscar).")
    print("Rode: make conferir c=s3")
