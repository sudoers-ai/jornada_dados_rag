# -*- coding: utf-8 -*-
"""
Tres formas de cortar um documento em pedacos (chunks). Todas sao
deterministicas: o mesmo texto da sempre os mesmos pedacos.

    fixo(texto)         janelas de tamanho fixo, sem sobra
    sobreposto(texto)   janelas de tamanho fixo, com sobra entre vizinhas
    estrutura(texto)    pela estrutura do documento (os paragrafos)
"""
TAM = 240
SOBRA = 80


def fixo(texto, tam=TAM):
    """Janelas de 'tam' caracteres, uma depois da outra, sem sobreposicao."""
    texto = texto.strip()
    return [texto[i:i + tam] for i in range(0, len(texto), tam) if texto[i:i + tam].strip()]


def sobreposto(texto, tam=TAM, sobra=SOBRA):
    """Janelas de 'tam' caracteres que se sobrepoem em 'sobra' caracteres."""
    texto = texto.strip()
    passo = tam - sobra
    pedacos, i = [], 0
    while i < len(texto):
        p = texto[i:i + tam]
        if p.strip():
            pedacos.append(p)
        if i + tam >= len(texto):
            break
        i += passo
    return pedacos


def estrutura(texto, tam=TAM):
    """Pela estrutura: cada paragrafo (bloco separado por linha em branco) e um
    pedaco; paragrafos pequenos seguidos sao juntados ate perto de 'tam'."""
    blocos = [b.strip() for b in texto.split("\n\n") if b.strip()]
    pedacos, atual = [], ""
    for b in blocos:
        if atual and len(atual) + len(b) + 1 > tam:
            pedacos.append(atual)
            atual = b
        else:
            atual = (atual + "\n" + b).strip() if atual else b
    if atual:
        pedacos.append(atual)
    return pedacos


FORMAS = {"fixo": fixo, "sobreposto": sobreposto, "estrutura": estrutura}
