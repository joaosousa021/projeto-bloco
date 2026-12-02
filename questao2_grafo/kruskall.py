import networkx as nx
import matplotlib.pyplot as plt
from minheap import MinHeap
class Grafo:
  def __init__(self, heap: MinHeap, vertices, total_municipios=None):
    self.heap = heap
    self.vertices_map = {v: i for i, v in enumerate(vertices)}
    self.num_vertices = total_municipios if total_municipios is not None else len(vertices)
    self.historico = []

  def adicionar_aresta(self, u, v, w):
    if u == v:
      return False
    if self.contains(u, v):
      return False
    if u not in self.vertices_map:
      self.vertices_map[u] = self.num_vertices
      self.num_vertices += 1
    if v not in self.vertices_map:
      self.vertices_map[v] = self.num_vertices
      self.num_vertices += 1
    self.grafo.append([w, u, v])
    return True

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
    self.historico = []
    e, custo_total = 0, 0
    pai = list(range(self.num_vertices))
    rank = [0] * self.num_vertices


    while e < self.num_vertices - 1 and len(self.heap) > 0:
      w, u, v = self.heap.extrair_min()
      x = self.find(pai, self.vertices_map[u])
      y = self.find(pai, self.vertices_map[v])
      if x != y:
        e += 1
        resultado.append([w, u, v])
        custo_total += w
        self.union(pai, rank, x, y)
        self.historico.append((u, v, w, self.num_vertices - e)) 
    conectado = (e == self.num_vertices - 1)
    return resultado, custo_total, conectado

  def getHistorico(self):
    return self.historico

  # Refazer isso de outra
  def contains(self, u ,v): 
    for _, a, b in self.grafo:
      if(a == u and b == v) or (a == v and b == u):
        return True
    return False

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

