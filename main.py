import tkinter as tk
from tkinter import messagebox
from puzzle import Puzzle, OBJETIVO, gerar_estado_inicial
from buscas import busca_largura, busca_astar

class JogoDosOito:
    def __init__(self, janela):
        self.janela = janela
        self.janela.title("Jogo dos Oito - IA")
        self.janela.resizable(False, False)

        self.estado_inicial = gerar_estado_inicial()
        self.puzzle = Puzzle([linha[:] for linha in self.estado_inicial])

        self.botoes = [[None] * 3 for _ in range(3)]
        self.criar_interface()
        self.atualizar_tabuleiro()

    def criar_interface(self):
        titulo = tk.Label(self.janela, text="Jogo dos Oito", font=("Arial", 18, "bold"), pady=10)
        titulo.pack()

        self.frame_tabuleiro = tk.Frame(self.janela, bg="#2c3e50", padx=10, pady=10)
        self.frame_tabuleiro.pack()

        for i in range(3):
            for j in range(3):
                btn = tk.Button(
                    self.frame_tabuleiro,
                    text="",
                    width=4,
                    height=2,
                    font=("Arial", 22, "bold"),
                    bg="#3498db",
                    fg="white",
                    activebackground="#2980b9",
                    relief="flat",
                    command=lambda x=i, y=j: self.tentar_mover(x, y)
                )
                btn.grid(row=i, column=j, padx=4, pady=4)
                self.botoes[i][j] = btn

        self.label_status = tk.Label(self.janela, text="Mova as peças ou escolha um algoritmo!", font=("Arial", 10), pady=5)
        self.label_status.pack()

        frame_botoes = tk.Frame(self.janela, pady=10)
        frame_botoes.pack()

        tk.Button(
            frame_botoes,
            text="Busca em Largura",
            font=("Arial", 11),
            bg="#27ae60",
            fg="white",
            activebackground="#1e8449",
            relief="flat",
            padx=10,
            command=self.resolver_largura
        ).grid(row=0, column=0, padx=8)

        tk.Button(
            frame_botoes,
            text="Busca A*",
            font=("Arial", 11),
            bg="#8e44ad",
            fg="white",
            activebackground="#6c3483",
            relief="flat",
            padx=10,
            command=self.resolver_astar
        ).grid(row=0, column=1, padx=8)

        tk.Button(
            frame_botoes,
            text="Novo Jogo",
            font=("Arial", 11),
            bg="#e67e22",
            fg="white",
            activebackground="#ca6f1e",
            relief="flat",
            padx=10,
            command=self.novo_jogo
        ).grid(row=0, column=2, padx=8)

        tk.Button(
            frame_botoes,
            text="Resetar",
            font=("Arial", 11),
            bg="#c0392b",
            fg="white",
            activebackground="#a93226",
            relief="flat",
            padx=10,
            command=self.resetar
        ).grid(row=0, column=3, padx=8)

    def atualizar_tabuleiro(self):
        for i in range(3):
            for j in range(3):
                valor = self.puzzle.tabuleiro[i][j]
                if valor == 0:
                    self.botoes[i][j].config(text="", bg="#2c3e50")
                else:
                    self.botoes[i][j].config(text=str(valor), bg="#3498db")

    def tentar_mover(self, x, y):
        linha_vazio, coluna_vazio = self.puzzle.achar_vazio()
        direcao = None

        if x == linha_vazio - 1 and y == coluna_vazio:
            direcao = 'cima'
        elif x == linha_vazio + 1 and y == coluna_vazio:
            direcao = 'baixo'
        elif y == coluna_vazio - 1 and x == linha_vazio:
            direcao = 'esquerda'
        elif y == coluna_vazio + 1 and x == linha_vazio:
            direcao = 'direita'

        if direcao:
            resultado = self.puzzle.mover(direcao)
            if resultado:
                self.puzzle = resultado
                self.atualizar_tabuleiro()
                if self.puzzle.eh_objetivo():
                    messagebox.showinfo("Parabéns!", "Você resolveu o puzzle!")

    def resolver_largura(self):
        self.label_status.config(text="Resolvendo com Busca em Largura...")
        self.janela.update()
        caminho = busca_largura(self.puzzle)
        if caminho is None:
            messagebox.showinfo("Sem solução", "Não foi possível encontrar uma solução.")
            return
        self.label_status.config(text=f"Busca em Largura: {len(caminho)} movimentos")
        self.animar_solucao(caminho)

    def resolver_astar(self):
        self.label_status.config(text="Resolvendo com A*...")
        self.janela.update()
        caminho = busca_astar(self.puzzle)
        if caminho is None:
            messagebox.showinfo("Sem solução", "Não foi possível encontrar uma solução.")
            return
        self.label_status.config(text=f"Busca A*: {len(caminho)} movimentos")
        self.animar_solucao(caminho)

    def animar_solucao(self, caminho):
        def passo(i):
            if i < len(caminho):
                self.puzzle = self.puzzle.mover(caminho[i])
                self.atualizar_tabuleiro()
                self.janela.after(400, lambda: passo(i + 1))
            else:
                messagebox.showinfo("Resolvido!", f"Puzzle resolvido em {len(caminho)} movimentos!")
        passo(0)

    def novo_jogo(self):
        self.estado_inicial = gerar_estado_inicial()
        self.puzzle = Puzzle([linha[:] for linha in self.estado_inicial])
        self.label_status.config(text="Novo jogo gerado! Boa sorte!")
        self.atualizar_tabuleiro()

    def resetar(self):
        self.puzzle = Puzzle([linha[:] for linha in self.estado_inicial])
        self.label_status.config(text="Tabuleiro resetado ao estado inicial.")
        self.atualizar_tabuleiro()


if __name__ == "__main__":
    janela = tk.Tk()
    app = JogoDosOito(janela)
    janela.mainloop()
import t