# Projeto 4 - Jogo dos Oito (8-Puzzle)

Este projeto implementa o clássico Jogo dos Oito (8-Puzzle) com interface gráfica interativa,
permitindo ao usuário jogar manualmente ou acionar algoritmos de busca para resolver o tabuleiro automaticamente.
Foram implementados dois métodos: Busca em Largura (não informada) e Busca A* (informada).

## Estrutura do Projeto

- puzzle.py: Define a lógica do tabuleiro, movimentos, verificação do estado objetivo e geração do estado inicial.
- buscas.py: Implementa os algoritmos de Busca em Largura e A*, além da heurística de Manhattan.
- main.py: Interface gráfica com Tkinter, integração dos algoritmos e interação manual com o usuário.

## Funcionalidades

### Lógica do Tabuleiro (puzzle.py)
- Representação do tabuleiro como matriz 3x3.
- Movimentação do espaço vazio nas quatro direções: cima, baixo, esquerda e direita.
- Verificação automática do estado objetivo.
- Geração de estado inicial embaralhado a partir do estado objetivo.

### Algoritmos de Busca (buscas.py)
- Busca em Largura: método não informado que garante encontrar o menor caminho até a solução.
- Busca A*: método informado que utiliza a heurística da distância de Manhattan para encontrar a solução de forma mais eficiente.

### Interface Gráfica (main.py)
- Permite jogar manualmente clicando nas peças adjacentes ao espaço vazio.
- Botão Busca em Largura: resolve automaticamente usando o método não informado.
- Botão Busca A*: resolve automaticamente usando o método informado.
- Botão Novo Jogo: gera um novo tabuleiro embaralhado.
- Botão Resetar: volta ao estado inicial do jogo atual.
- Label de status exibindo o algoritmo utilizado e o número de movimentos da solução.

## Como Executar

1. Certifique-se de ter o Python instalado (recomendado Python 3.8+).
Não são necessárias bibliotecas externas além da biblioteca padrão do Python.

2. Execute o arquivo principal:

python main.py

## Estado Objetivo

O estado objetivo do tabuleiro é:

1 2 3
8 _ 4
7 6 5

## Observações

- A Busca em Largura sempre encontra o menor caminho, mas pode ser mais lenta em estados mais distantes do objetivo.
- A Busca A* é geralmente mais rápida por utilizar a heurística de Manhattan para guiar a busca.
- O botão Novo Jogo gera um tabuleiro diferente a cada clique, enquanto o Resetar volta ao estado inicial do jogo atual.

## Conclusão

O projeto demonstra na prática a diferença entre métodos de busca cega e informada.
A Busca A* se mostrou mais eficiente por utilizar conhecimento do problema para guiar a exploração dos estados,
enquanto a Busca em Largura, apesar de mais lenta, garante sempre a solução ótima.

## Autores

- Lucas de Oliveira Pereira
- Renan Augusto Da Silva

## Link para o vídeo de explicação

https://www.youtube.com/watch?v=WnR9UURQm-E