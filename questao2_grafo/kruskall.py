import networkx as nx
import matplotlib.pyplot as plt

class Grafo:
  def __init__(self):
    self.grafo = []
    self.vertices_map = {}
    self.num_vertices = 0

  def adicionar_aresta(self, u, v, w):
    if u not in self.vertices_map:
      self.vertices_map[u] = self.num_vertices
      self.num_vertices += 1
    if v not in self.vertices_map:
      self.vertices_map[v] = self.num_vertices
      self.num_vertices += 1
    self.grafo.append([w, u, v])

  def find(self, pai, i):
    if pai[i] == i:
      return i
    return self.find(pai, pai[i])

  def union(self, pai, rank, x, y):
    raiz_x = self.find(pai, x)
    raiz_y = self.find(pai, y)

    if rank[raiz_x] < rank[raiz_y]:
      pai[raiz_x] = raiz_y
    elif rank[raiz_x] > rank[raiz_y]:
      pai[raiz_y] = raiz_x
    else:
      pai[raiz_y] = raiz_x
      rank[raiz_x] += 1

  def kruskal(self):
    resultado = []
    i, e, custo_total = 0, 0, 0
    inverso_map = {indice: letra for letra, indice in self.vertices_map.items()}
    self.grafo = sorted(self.grafo, key=lambda item: item[0])

    pai = []
    rank = []

    for no in range(self.num_vertices):
      pai.append(no)
      rank.append(0)

    while e < self.num_vertices - 1:
      w, u, v = self.grafo[i]
      i += 1
      x = self.find(pai, self.vertices_map[u])
      y = self.find(pai, self.vertices_map[v])
      if x != y:
        e += 1
        resultado.append([w, u, v])
        custo_total += w
        self.union(pai, rank, x, y)
    return resultado, custo_total

  def exibir_grafo(self, arestas_grafo, arestas_mst):
    G = nx.Graph()
    all_vertices = set()
    for w, u, v in arestas_grafo:
      all_vertices.add(u)
      all_vertices.add(v)
    G.add_nodes_from(list(all_vertices))
    pos = nx.spring_layout(G)
    for w, u, v in arestas_grafo:
      G.add_edge(u, v, weight=w, color='gray')
    for w, u, v in arestas_grafo:
      G.add_edge(u, v, weight=w, color='blue', is_mst=True)
    arestas_originais = [(u, v) for w, u, v in arestas_grafo]
    arestas_mst_plot = [(u, v) for w, u, v in arestas_mst]

    nx.draw_networkx_nodes(G, pos, node_color='lightgreen', node_size=700)
    nx.draw_networkx_edges(G, pos, edgelist=arestas_originais, edge_color='gray', width= 1.0, alpha=0.5)
    nx.draw_networkx_edges(G, pos, edgelist=arestas_mst_plot, edge_color='blue', width= 1.0, alpha=0.5)
    pesos_arestas = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_labels(G, pos, font_size=12, font_family='sans-serif')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=pesos_arestas, font_size=12, font_color='red')
    plt.title("Grafo Original e sua Árvore Geradora Mínima (MST)")
    plt.show()

# # exemplo:
# g = Grafo()
# g.adicionar_aresta('A', 'B', 4)
# g.adicionar_aresta('A', 'I', 4)
# g.adicionar_aresta('A', 'M', 7)
# g.adicionar_aresta('B', 'C', 4)
# g.adicionar_aresta('B', 'L', 6)
# g.adicionar_aresta('C', 'D', 3)
# g.adicionar_aresta('C', 'M', 6)
# g.adicionar_aresta('D', 'E', 1)
# g.adicionar_aresta('D', 'L', 2)
# g.adicionar_aresta('E', 'F', 3)
# g.adicionar_aresta('F', 'J', 2)
# g.adicionar_aresta('G', 'H', 7)
# g.adicionar_aresta('G', 'J', 2)
# g.adicionar_aresta('G', 'M', 5)
# g.adicionar_aresta('H', 'I', 3)
# g.adicionar_aresta('I', 'J', 6)
# g.adicionar_aresta('J', 'L', 4)

# arestas_grafo_original = g.grafo.copy()
# arestas_mst, custo_total = g.kruskal()

# print("Arestas da Árvore Geradora Mínima (MST): ")
# for w, u, v in arestas_mst:
#   print(f"{u} --- {v} (peso: {w})")

# print(f"\nCusto total da MST : {custo_total}")
# g.exibir_grafo(arestas_grafo_original, arestas_mst)