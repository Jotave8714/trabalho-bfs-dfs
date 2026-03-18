# Trabalho Prático 1 - BFS e DFS em Grafos

Projeto desenvolvido para a disciplina de **Resolução de Problemas com Grafos**.

## Descrição

Este projeto implementa, em Python, um grafo não direcionado em que os vértices representam os estados da região Nordeste do Brasil e as arestas representam as fronteiras terrestres entre esses estados.

A partir de um estado de origem `X` e de um estado de destino `Y`, o programa utiliza os algoritmos de busca em profundidade (**DFS**) e busca em largura (**BFS**) para analisar conectividade, caminhos possíveis, quantidade de estados alcançáveis e ordem de visita.

## Objetivo

Aplicar os conceitos de grafos, busca em profundidade e busca em largura em um problema concreto, comparando o comportamento dos algoritmos na análise de conectividade, caminhos e ordem de visita.

## Requisitos do trabalho

O projeto foi construído seguindo os requisitos definidos no enunciado:

- Implementação em Python.
- Representação do grafo por lista de adjacência.
- Construção manual da lista de arestas com base nas fronteiras terrestres dos estados do Nordeste.
- Permitir informar um estado de origem e um estado de destino.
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
```

## Modelagem do grafo

Os 9 vértices do grafo representam os estados da região Nordeste.

### Mapeamento dos vértices

| ID | Estado |
|----|--------|
| 0  | MA     |
| 1  | PI     |
| 2  | CE     |
| 3  | RN     |
| 4  | PB     |
| 5  | PE     |
| 6  | AL     |
| 7  | SE     |
| 8  | BA     |

### Fronteiras terrestres consideradas

As arestas do grafo representam as seguintes fronteiras entre estados do Nordeste:

- MA - PI
- PI - CE
- PI - PE
- PI - BA
- CE - RN
- CE - PB
- CE - PE
- RN - PB
- PB - PE
- PE - AL
- PE - BA
- AL - SE
- AL - BA
- SE - BA

Total de arestas: **14**

## Arquivo de dados

O arquivo `dados/nordeste.txt` contém o grafo no formato utilizado no projeto.

### Conteúdo do arquivo `dados/nordeste.txt`

```txt
9
14
0 1
1 2
1 5
1 8
2 3
2 4
2 5
3 4
4 5
5 6
5 8
6 7
6 8
7 8
```

### Formato do arquivo

- A primeira linha indica a quantidade de vértices.
- A segunda linha indica a quantidade de arestas.
- As linhas seguintes representam as conexões entre os vértices.

## Perguntas que o programa responde

O programa responde às seguintes perguntas:

1. Dado o estado de origem `X` e o estado de destino `Y`, é possível sair de `X` e chegar a `Y` atravessando apenas fronteiras terrestres?
2. Qual caminho foi encontrado pela DFS do estado de origem `X` até o estado de destino `Y`?
3. Qual caminho foi encontrado pela BFS do estado de origem `X` até o estado de destino `Y`?
4. Quantos estados são alcançáveis a partir do estado de origem `X`?
5. Qual foi a ordem de visita dos estados na execução da DFS a partir de `X`?
6. Qual foi a ordem de visita dos estados na execução da BFS a partir de `X`?

## Dependências

Este projeto utiliza a biblioteca `algs4`.

### Instalação da dependência

```bash
pip install algs4
```

## Como executar

Entre na pasta `src` e execute o arquivo principal:

```bash
cd src
python main.py
```

## Exemplo de execução

```txt
Estados do Nordeste: MA, PI, CE, RN, PB, PE, AL, SE, BA

Estado de origem: CE
Estado de destino: BA

=======================================================
  Origem: CE  |  Destino: BA
=======================================================

[1] É possível ir de CE até BA?
    ✅ SIM

[2] Caminho encontrado pela DFS:
    CE -> PE -> BA

[3] Caminho encontrado pela BFS:
    CE -> PE -> BA

[4] Estados alcançáveis a partir de CE: 9

[5] Ordem de visita DFS:
    CE -> PE -> BA -> AL -> SE -> PI -> MA -> PB -> RN

[6] Ordem de visita BFS:
    CE -> PE -> PB -> RN -> BA -> AL -> PI -> SE -> MA
```

## Observações

- O arquivo `main.py` é o ponto de entrada do programa.
- Os arquivos `graph.py`, `depth_first_paths.py` e `breadth_first_paths.py` seguem a base utilizada no trabalho.
- A lógica complementar necessária para responder todas as perguntas do enunciado foi concentrada no `main.py`.
- Como a DFS depende da ordem de exploração dos vizinhos, o caminho encontrado por ela pode variar.
- A BFS busca um caminho com menor número de arestas em grafos não ponderados.

## Critérios atendidos

Este projeto atende aos critérios propostos no trabalho:

- Modelagem correta do grafo com base nas fronteiras terrestres entre os estados do Nordeste.
- Implementação de DFS e BFS.
- Resposta às perguntas exigidas no enunciado.
- Organização clara do código.
- Estrutura compatível com o formato exigido.

## Autor

João Victor Feijó Vasconcelos