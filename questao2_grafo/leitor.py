from pathlib import Path
from historico import Historico
from kruskall import Grafo
from relatorio import Relatorio
from minheap import MinHeap
from listavertice import HashVertice

with open(Path(__file__).parent / "rede.txt", "r", encoding="utf-8") as arquivo:
    primeira_linha = arquivo.readline().strip()
    resto = arquivo.readlines()

listaVertice = HashVertice()
heap = MinHeap()
custo_total = 0

for _ in resto:
    u, v, w = _.split(" ")
    w = int(w)
    if listaVertice.adicionar(u, v):
        heap.inserir((w, u, v))
        custo_total += w

municipios_analisados, conexoes_disponiveis = primeira_linha.split()

grafo = Grafo(heap, listaVertice.vertices(), int(municipios_analisados))
arestas_mst, custo_total_mst, situacao = grafo.kruskal()

Historico(grafo.getHistorico()).salvar()

relatorio = Relatorio(municipios_analisados, conexoes_disponiveis,arestas_mst, custo_total_mst, custo_total, situacao)


relatorio.exibir()
