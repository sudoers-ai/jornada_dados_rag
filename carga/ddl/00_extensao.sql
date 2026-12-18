-- Roda UMA vez, quando o banco e criado (docker-entrypoint-initdb.d).
-- Liga a extensao pgvector e cria os schemas.
--   fonte  os documentos crus e as perguntas de teste (nao muda: e a foto fixa)
--   aluno  o SEU trabalho: documentos, pedacos, indice vetorial, permissoes...
CREATE EXTENSION IF NOT EXISTS vector;
CREATE SCHEMA IF NOT EXISTS fonte;
CREATE SCHEMA IF NOT EXISTS aluno;
