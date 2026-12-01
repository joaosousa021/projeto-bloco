from kruskall import Grafo

with open("rede.txt", "r", encoding="utf-8") as arquivo:
    primeira_linha = arquivo.readline().strip()
    resto = arquivo.readlines()

grafo = Grafo()
for _ in resto:
    u, v, w = _.split(" ")
    w = int(w)
    if u != v:
        grafo.adicionar_aresta(u, v, w)
    # O programa deverá tratar adequadamente conexões duplicadas ! Faça esse aqui joão


# LEVAR TUDO ABAIXO PARA O RELATORIO.PÝ

municipios_analisados, conexoes_disponiveis = primeira_linha.split(" ")

# print(f"Municípios analisados: {municipios_analisados}") 
# print(f"Conexões disponíveis: {conexoes_disponiveis}")

# arestas_grafo_original = grafo.grafo.copy()
# arestas_mst, custo_total = grafo.kruskal()

# print("Arestas da Árvore Geradora Mínima (MST): ")
# for w, u, v in arestas_mst:
#   print(f"{u} --- {v} (peso: {w})")

# print(f"\nCusto total da MST : {custo_total}")
# grafo.exibir_grafo(arestas_grafo_original, arestas_mst)


