import random
import copy

OBJETIVO = [
    [1, 2, 3],
    [8, 0, 4],
    [7, 6, 5]
]

class Puzzle:
    def __init__(self, tabuleiro):
        self.tabuleiro = tabuleiro

    def achar_vazio(self):
        for linha in range(3):
            for coluna in range(3):
                if self.tabuleiro[linha][coluna] == 0:
                    return linha, coluna

    def eh_objetivo(self):
        return self.tabuleiro == OBJETIVO

    def movimentos_possiveis(self):
        movimentos = []
        linha, coluna = self.achar_vazio()
        if linha > 0:
            movimentos.append('cima')
        if linha < 2:
            movimentos.append('baixo')
        if coluna > 0:
            movimentos.append('esquerda')
        if coluna < 2:
            movimentos.append('direita')
        return movimentos

    def mover(self, direcao):
        linha, coluna = self.achar_vazio()
        novo = copy.deepcopy(self.tabuleiro)

        if direcao == 'cima' and linha > 0:
            novo[linha][coluna], novo[linha - 1][coluna] = novo[linha - 1][coluna], novo[linha][coluna]
        elif direcao == 'baixo' and linha < 2:
            novo[linha][coluna], novo[linha + 1][coluna] = novo[linha + 1][coluna], novo[linha][coluna]
        elif direcao == 'esquerda' and coluna > 0:
            novo[linha][coluna], novo[linha][coluna - 1] = novo[linha][coluna - 1], novo[linha][coluna]
        elif direcao == 'direita' and coluna < 2:
            novo[linha][coluna], novo[linha][coluna + 1] = novo[linha][coluna + 1], novo[linha][coluna]
        else:
            return None

        return Puzzle(novo)

    def __eq__(self, outro):
        return self.tabuleiro == outro.tabuleiro

    def __hash__(self):
        return hash(tuple(tuple(linha) for linha in self.tabuleiro))


def gerar_estado_inicial(embaralhamentos=40):
    puzzle = Puzzle([linha[:] for linha in OBJETIVO])
    for _ in range(embaralhamentos):
        movimentos = puzzle.movimentos_possiveis()
        escolha = random.choice(movimentos)
        puzzle = puzzle.mover(escolha)
    return puzzle.tabuleiro
