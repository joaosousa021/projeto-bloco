import networkx as nx
import matplotlib.pyplot as plt

class Grafo:
  def __init__(self, num_vertices):
    self.infinito_positivo = float("inf")
    self.num_vertices = num_vertices
    # cria uma matriz n x n (vetor de vetores)
    self.matriz_adjacencias = [[0] * num_vertices for _ in range(num_vertices)]
    # self.matriz_adjacencias = [[self.infinito_positivo] * num_vertices for _ in range(num_vertices)]

  def adicionar_aresta(self, u, v, peso = 1):
    #para um grafo não orientaado a matriz é simetrica
    self.matriz_adjacencias[u][v] = peso
    self.matriz_adjacencias[v][u] = peso

  def remover_areasta(self, u, v):
    if 0 <= u < self.num_vertices and 0 <= v < self.num_vertices:
      self.matriz_adjacencias[u][v] = 0
      self.matriz_adjacencias[v][u] = 0
    else:
      return


  def imprimir_matriz(self):
    for linha in self.matriz_adjacencias:
      print(linha)


# testando ...
# g = Grafo(5)
# g.adicionar_aresta(0, 1, 1)
# g.adicionar_aresta(0, 2, 2)
# g.adicionar_aresta(0, 4, 3)
# g.adicionar_aresta(1, 4, 4)
# g.adicionar_aresta(2, 3, 5)
# g.adicionar_aresta(2, 4, 6)
# g.adicionar_aresta(3, 4, 7)


# print("Matriz de Adjacêncis")
# g.imprimir_matriz()

# # converter matriz em um objeto netwworkx
# nx_graph = nx.Graph()

# nx_graph.add_nodes_from(range(g.num_vertices))
# for i in range(g.num_vertices):
#   for j in range(i+1, g.num_vertices):
#     if g.matriz_adjacencias[i][j] != 0:
#       nx_graph.add_edge(i, j, weight=g.matriz_adjacencias[i][j])

# #  desenhar o grafo
# pos = nx.spring_layout(nx_graph) # define uma posição boa para a visualização
# nx.draw(nx_graph, pos, with_labels=True, node_color='lightgreen', node_size=1500, edge_color='gray', linewidths=1, font_size=15)
# nx.draw_networkx_edge_labels(
#     nx_graph,
#     pos,
#     edge_labels=nx.get_edge_attributes(nx_graph, 'weight')
# )
# plt.title("Grafo a partir de Matriz de Adjacências")
# plt.show()