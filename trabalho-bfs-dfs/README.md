# Trabalho Prático 1 - BFS e DFS em Grafos

Projeto desenvolvido para a disciplina de **Resolução de Problemas com Grafos**.

O programa modela um grafo em que os vértices representam os estados da região Nordeste do Brasil e as arestas representam as fronteiras terrestres entre esses estados. A partir de um estado de origem e um estado de destino, o sistema executa os algoritmos de busca em profundidade (**DFS**) e busca em largura (**BFS**) para analisar conectividade, caminhos e ordem de visita.

## Objetivo

Aplicar os conceitos de grafos, busca em profundidade e busca em largura em um problema concreto, comparando o comportamento dos algoritmos na análise de conectividade, caminhos e ordem de visita.

## Requisitos do trabalho

O projeto foi desenvolvido seguindo os requisitos do enunciado:

- Implementação em Python.
- Representação do grafo por lista de adjacência.
- Construção manual da lista de arestas com base nas fronteiras terrestres dos estados do Nordeste.
- Permitir informar estado de origem e estado de destino.
- Exibir os resultados de forma clara.

## Estrutura do projeto

```text
trabalho-bfs-dfs/
├── README.md
├── dados/
│   └── nordeste.txt
└── src/
    ├── main.py
    ├── graph.py
    ├── depth_first_paths.py
    └── breadth_first_paths.py
