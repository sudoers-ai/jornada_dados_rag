**Dica 2: o que está errado.** Leia a consulta `SELECT ... FROM chamados.chunks`
dentro do `chamados/j1.py`. Há um filtro que exclui um documento inteiro do índice —
aquele "em revisão" que alguém pediu para pular e esqueceu de tirar.
