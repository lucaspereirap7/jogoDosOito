from collections import deque
import heapq
from itertools import count
from puzzle import Puzzle, OBJETIVO


def busca_largura(inicio):
    fila = deque()
    fila.append((inicio, []))
    visitados = set()
    visitados.add(hash(inicio))

    while fila:
        atual, caminho = fila.popleft()

        if atual.eh_objetivo():
            return caminho

        for movimento in atual.movimentos_possiveis():
            proximo = atual.mover(movimento)
            if proximo and hash(proximo) not in visitados:
                visitados.add(hash(proximo))
                fila.append((proximo, caminho + [movimento]))

    return None


def heuristica_manhattan(tabuleiro):
    distancia = 0
    for linha in range(3):
        for coluna in range(3):
            valor = tabuleiro[linha][coluna]
            if valor != 0:
                for x in range(3):
                    for y in range(3):
                        if OBJETIVO[x][y] == valor:
                            distancia += abs(x - linha) + abs(y - coluna)
    return distancia


def busca_astar(inicio):
    contador = count()
    heap = []
    custo_inicial = heuristica_manhattan(inicio.tabuleiro)
    heapq.heappush(heap, (custo_inicial, 0, next(contador), inicio, []))
    visitados = set()
    visitados.add(hash(inicio))

    while heap:
        estimativa, custo, _, atual, caminho = heapq.heappop(heap)

        if atual.eh_objetivo():
            return caminho

        for movimento in atual.movimentos_possiveis():
            proximo = atual.mover(movimento)
            if proximo and hash(proximo) not in visitados:
                visitados.add(hash(proximo))
                novo_custo = custo + 1
                h = heuristica_manhattan(proximo.tabuleiro)
                heapq.heappush(heap, (novo_custo + h, novo_custo, next(contador), proximo, caminho + [movimento]))

    return None
