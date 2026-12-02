from pathlib import Path

from kruskall import Grafo
from relatorio import Relatorio

with open(Path(__file__).parent / "rede.txt", "r", encoding="utf-8") as arquivo:
    primeira_linha = arquivo.readline().strip()
    resto = arquivo.readlines()

grafo = Grafo()
custo_total = 0
for _ in resto:
    u, v, w = _.split(" ")
    w = int(w)
    if grafo.adicionar_aresta(u, v, w):
        custo_total += w

municipios_analisados, conexoes_disponiveis = primeira_linha.split(" ")

arestas_grafo_original = grafo.grafo.copy()
arestas_mst, custo_total_mst, situacao = grafo.kruskal()
relatorio = Relatorio(municipios_analisados, conexoes_disponiveis,arestas_mst, custo_total_mst, custo_total, situacao)


relatorio.exibir()

# grafo.exibir_grafo(arestas_grafo_original, arestas_mst)