# Caixa de ferramentas da disciplina: JupyterLab, pandas, pgvector e um modelo
# de embeddings local (sentence-transformers, em CPU). UMA imagem so.
# O aluno nao instala nada na maquina.
FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    TZ=America/Sao_Paulo \
    HOME=/tmp \
    MPLCONFIGDIR=/tmp/matplotlib \
    # o modelo fica dentro da imagem; em producao o container nao busca a rede
    HF_HOME=/opt/modelos \
    SENTENCE_TRANSFORMERS_HOME=/opt/modelos \
    HF_HUB_OFFLINE=1 \
    TRANSFORMERS_OFFLINE=1 \
    TOKENIZERS_PARALLELISM=false \
    OMP_NUM_THREADS=1

RUN apt-get update \
 && apt-get install -y --no-install-recommends postgresql-client curl \
 && rm -rf /var/lib/apt/lists/*

# torch em CPU (sem as bibliotecas da NVIDIA): imagem menor e sem GPU
RUN pip install --no-cache-dir torch==2.5.1 --index-url https://download.pytorch.org/whl/cpu

COPY requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt

# baixa o modelo de embeddings UMA vez, na construcao, e fixa a revisao.
# Depois disso o container roda offline (HF_HUB_OFFLINE=1).
ARG MODELO=sentence-transformers/all-MiniLM-L6-v2
ARG MODELO_REV=fa97f6e7cb1a59073dff9e6b13e2715cf7475ac9
RUN HF_HUB_OFFLINE=0 TRANSFORMERS_OFFLINE=0 python -c "from huggingface_hub import snapshot_download; snapshot_download('${MODELO}', revision='${MODELO_REV}')" \
 && HF_HUB_OFFLINE=0 TRANSFORMERS_OFFLINE=0 python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('${MODELO}', revision='${MODELO_REV}')" \
 && chmod -R a+rX /opt/modelos

WORKDIR /app
EXPOSE 8888
CMD ["jupyter", "lab", "--ip=0.0.0.0", "--port=8888", "--no-browser", \
     "--IdentityProvider.token=", "--ServerApp.password=", \
     "--ServerApp.root_dir=/app", "--LabApp.default_url=/lab/tree/notebooks"]
