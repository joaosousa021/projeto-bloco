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
    if u != v:
        grafo.adicionar_aresta(u, v, w)
        custo_total += w
    # O programa deverá tratar adequadamente conexões duplicadas ! Faça esse aqui joão


municipios_analisados, conexoes_disponiveis = primeira_linha.split(" ")


arestas_mst, custo_total_mst = grafo.kruskal()
relatorio = Relatorio(municipios_analisados, conexoes_disponiveis,arestas_mst, custo_total_mst, custo_total)

print("Arestas da Árvore Geradora Mínima (MST): ")
for w, u, v in arestas_mst:
  print(f"{u} --- {v} (peso: {w})")

print(f"\nCusto total da MST : {custo_total}")
# grafo.exibir_grafo(arestas_grafo_original, arestas_mst)


