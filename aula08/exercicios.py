"""Aula 08: laboratorio de grafos (labirinto).

NAO mude o nome deste arquivo nem a assinatura das funcoes.
Escreva sua solucao no lugar do 'pass'.

O labirinto e uma lista de textos: 'S' largada, 'E' saida, '.' livre, '#' parede.
Posicao = tupla (linha, coluna). Nao altere o labirinto nem o grafo recebidos.
"""


def achar(labirinto, letra):
    """JA PRONTA. Posicao (linha, coluna) da primeira ocorrencia da letra,
    ou None se nao existir."""
    for linha in range(len(labirinto)):
        for coluna in range(len(labirinto[linha])):
            if labirinto[linha][coluna] == letra:
                return (linha, coluna)
    return None


def vizinhos(labirinto, linha, coluna):
    """Casas livres ao redor (cima, baixo, esquerda, direita), como lista de
    tuplas (linha, coluna). Parede e fora do labirinto nao contam; 'S' e 'E'
    contam como livres. A ordem nao importa."""
    livres = []
    direcoes = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    total_linhas = len(labirinto)

    for dl, dc in direcoes:
        nl, nc = linha + dl, coluna + dc
        if 0 <= nl < total_linhas and 0 <= nc < len(labirinto[nl]):
            if labirinto[nl][nc] != '#':
                livres.append((nl, nc))

    return livres


def passos_ate_saida(labirinto):
    """Menor numero de passos de 'S' ate 'E'. Sem caminho: -1."""
    inicio = achar(labirinto, 'S')
    saida = achar(labirinto, 'E')

    if inicio is None or saida is None:
        return -1
    if inicio == saida:
        return 0

    visitados = [inicio]
    fila = deque([(inicio, 0)])

    while fila:
        (linha, coluna), passos = fila.popleft()
        for prox in vizinhos(labirinto, linha, coluna):
            if prox == saida:
                return passos + 1
            if prox not in visitados:
                visitados.append(prox)
                fila.append((prox, passos + 1))

    return -1


def alcance(grafo, origem, k):
    """Nos a no maximo k setas da origem, SEM contar a propria origem, sem
    repetidos, em qualquer ordem. k = 0 devolve lista vazia."""
    if k <= 0 or origem not in grafo:
        return []

    visitados = [origem]
    resultado = []
    fila = deque([(origem, 0)])

    while fila:
        atual, dist = fila.popleft()
        if dist == k:
            continue

        for vizinho in grafo[atual]:
            if vizinho not in visitados:
                visitados.append(vizinho)
                resultado.append(vizinho)
                fila.append((vizinho, dist + 1))

    return resultado


def caminho_ate_saida(labirinto):
    """(Desafio) Lista de posicoes do caminho mais curto de 'S' ate 'E',
    incluindo as duas. Sem caminho: []."""
    inicio = achar(labirinto, 'S')
    saida = achar(labirinto, 'E')

    if inicio is None or saida is None:
        return []
    if inicio == saida:
        return [inicio]

    visitados = [inicio]
    fila = deque([(inicio, [inicio])])

    while fila:
        (linha, coluna), caminho = fila.popleft()
        for prox in vizinhos(labirinto, linha, coluna):
            novo_caminho = caminho + [prox]
            if prox == saida:
                return novo_caminho
            if prox not in visitados:
                visitados.append(prox)
                fila.append((prox, novo_caminho))

    return []
