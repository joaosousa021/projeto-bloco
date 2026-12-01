from kruskall import Grafo
from relatorio import Relatorio

with open("rede.txt", "r", encoding="utf-8") as arquivo:
    primeira_linha = arquivo.readline().strip()
    resto = arquivo.readlines()

grafo = Grafo()
custo_total = 0
for _ in resto:
    u, v, w = _.split(" ")
    w = int(w)
    if grafo.adicionar_aresta(u, v, w):
        custo_total += w


# Bruno no método Adicionar_Aresta você tem que adicionar duas tratativas, caso no rede.txt
# Tenha em uma linha 6 7 1 e na outrao 6 7 8, a que deve valer é a primeira a ser inserida e também
# Caso seja inserida uma 7 6 5, a que deve valer é a primeira

# Outra tratativa que tem 

municipios_analisados, conexoes_disponiveis = primeira_linha.split(" ")

arestas_grafo_original = grafo.grafo.copy()
arestas_mst, custo_total_mst, situacao = grafo.kruskal()
relatorio = Relatorio(municipios_analisados, conexoes_disponiveis,arestas_mst, custo_total_mst, custo_total, situacao)


relatorio.exibir()

grafo.exibir_grafo(arestas_grafo_original, arestas_mst)