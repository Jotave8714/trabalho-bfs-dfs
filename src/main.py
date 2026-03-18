import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from graph import Graph
from depth_first_paths import DepthFirstPaths
from breadth_first_paths import BreadthFirstPaths

ESTADOS = {
    0: "MA", 1: "PI", 2: "CE", 3: "RN",
    4: "PB", 5: "PE", 6: "AL", 7: "SE", 8: "BA"
}
NOME_PARA_ID = {v: k for k, v in ESTADOS.items()}

def exibir_caminho(path) -> str:
    return " -> ".join(ESTADOS[int(x)] for x in path)

def reconstruir_caminho(edge_to, s, t):
    path = []
    x = t
    while x != s:
        path.append(x)
        x = edge_to[x]
    path.append(s)
    return list(reversed(path))

def reachable_count(G, s):
    visited = [False] * G.V
    stack = [s]
    count = 0
    while stack:
        v = stack.pop()
        if not visited[v]:
            visited[v] = True
            count += 1
            for w in G.adj[v]:
                if not visited[w]:
                    stack.append(w)
    return count

def dfs_visit_order(G, s):
    visited = [False] * G.V
    order = []
    stack = [s]
    while stack:
        v = stack.pop()
        if not visited[v]:
            visited[v] = True
            order.append(v)
            for w in G.adj[v]:
                if not visited[w]:
                    stack.append(w)
    return order

def bfs_visit_order(G, s):
    from collections import deque
    visited = [False] * G.V
    order = []
    q = deque([s])
    visited[s] = True
    while q:
        v = q.popleft()
        order.append(v)
        for w in G.adj[v]:
            if not visited[w]:
                visited[w] = True
                q.append(w)
    return order

def main():
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    arquivo = os.path.join(base, "dados", "nordeste.txt")

    f = open(arquivo)
    V = int(f.readline())
    E = int(f.readline())
    g = Graph(V)
    for _ in range(E):
        v, w = f.readline().split()
        g.add_edge(v, w)
    f.close()

    print("Estados do Nordeste:", ", ".join(ESTADOS.values()))
    origem_str = input("\nEstado de origem: ").upper().strip()
    destino_str = input("Estado de destino: ").upper().strip()

    if origem_str not in NOME_PARA_ID or destino_str not in NOME_PARA_ID:
        print("❌ Estado inválido. Use a sigla (ex: CE, BA).")
        return

    s = NOME_PARA_ID[origem_str]
    t = NOME_PARA_ID[destino_str]

    dfs = DepthFirstPaths(g, s)
    bfs = BreadthFirstPaths(g, s)

    print(f"\n{'='*55}")
    print(f"  Origem: {origem_str}  |  Destino: {destino_str}")
    print(f"{'='*55}")

    # 1. Alcançabilidade (0,10)
    print(f"\n[1] É possível ir de {origem_str} até {destino_str}?")
    print(f"    {'✅ SIM' if dfs.has_path_to(t) else '❌ NÃO'}")

    # 2. Caminho DFS (0,20)
    print(f"\n[2] Caminho encontrado pela DFS:")
    if dfs.has_path_to(t):
        print(f"    {exibir_caminho(reconstruir_caminho(dfs.edge_to, s, t))}")
    else:
        print("    Sem caminho")

    # 3. Caminho BFS (0,20)
    print(f"\n[3] Caminho encontrado pela BFS:")
    if bfs.has_path_to(t):
        print(f"    {exibir_caminho(reconstruir_caminho(bfs.edge_to, s, t))}")
    else:
        print("    Sem caminho")

    # 4. Quantos estados alcançáveis (0,20)
    print(f"\n[4] Estados alcançáveis a partir de {origem_str}: {reachable_count(g, s)}")

    # 5. Ordem de visita DFS (0,15)
    print(f"\n[5] Ordem de visita DFS:")
    print(f"    {exibir_caminho(dfs_visit_order(g, s))}")

    # 6. Ordem de visita BFS (0,15)
    print(f"\n[6] Ordem de visita BFS:")
    print(f"    {exibir_caminho(bfs_visit_order(g, s))}")

    print(f"\n{'='*55}")

if __name__ == "__main__":
    main()
