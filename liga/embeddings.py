# -*- coding: utf-8 -*-
"""
O modelo de embeddings: local, em CPU, pre-treinado e com os pesos FIXOS.

    v = vetor("como faco uma troca?")      # uma lista de 384 numeros
    M = vetores(["texto a", "texto b"])    # um por texto

O modelo (all-MiniLM-L6-v2) ja vem dentro da imagem Docker, com a revisao
travada. Nao ha sorteio nem temperatura: o mesmo texto da sempre o mesmo vetor,
em qualquer maquina. Os vetores sao normalizados, entao distancia do cosseno
(o operador <=> do pgvector) e a medida de similaridade.
"""
import os

MODELO = "sentence-transformers/all-MiniLM-L6-v2"
REVISAO = "fa97f6e7cb1a59073dff9e6b13e2715cf7475ac9"
DIM = 384
_MODELO = None


def _carregar():
    global _MODELO
    if _MODELO is None:
        os.environ.setdefault("HF_HUB_OFFLINE", "1")
        os.environ.setdefault("TRANSFORMERS_OFFLINE", "1")
        from sentence_transformers import SentenceTransformer
        import torch
        torch.manual_seed(0)
        torch.set_num_threads(1)
        _MODELO = SentenceTransformer(MODELO, revision=REVISAO, device="cpu")
        _MODELO.eval()
    return _MODELO


def vetores(textos):
    """A matriz de embeddings (numpy) de uma lista de textos, ja normalizados."""
    m = _carregar()
    return m.encode(list(textos), normalize_embeddings=True, convert_to_numpy=True,
                    batch_size=32, show_progress_bar=False)


def vetor_np(texto):
    """O embedding de um texto como array numpy (o pgvector o envia como vector)."""
    return vetores([texto])[0]


def vetor(texto):
    """O embedding de um texto (lista de 384 floats)."""
    return vetores([texto])[0].tolist()
