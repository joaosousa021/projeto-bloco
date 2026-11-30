import sys
import time

from banco import Banco
from bloom_filter import BloomFilter

n = 2000000
p = 0.01
if len(sys.argv) > 1:
    p = float(sys.argv[1])
if len(sys.argv) > 2:
    n = int(sys.argv[2])

filtro = BloomFilter(n, p)
banco = Banco("questao_1_sentinela/dados/historico.db")

inicio = time.time()

arquivo = open("questao_1_sentinela/dados/historico.txt", encoding="utf-8")
for linha in arquivo:
    filtro.add(linha.strip())
arquivo.close()

banco.carregar("questao_1_sentinela/dados/historico.txt")

consultas = 0
dispensadas = 0
encontrados = 0
alarmes_falsos = 0

entrada = open("questao_1_sentinela/dados/consultas.txt", encoding="utf-8")
saida = open("questao_1_sentinela/dados/saida.txt", "w", encoding="utf-8")

for linha in entrada:
    id = linha.strip()
    consultas += 1

    if filtro.contains(id):
        classificacao = "POSSIVELMENTE_CONHECIDO"
        if banco.existe(id):
            verificacao = "ENCONTRADO"
            encontrados += 1
        else:
            verificacao = "NÃO_ENCONTRADO"
            alarmes_falsos += 1
    else:
        classificacao = "DEFINITIVAMENTE_DESCONHECIDO"
        verificacao = "DISPENSADA"
        dispensadas += 1

    saida.write(id + "\n")
    saida.write("Classificação: " + classificacao + "\n")
    saida.write("Verificação definitiva: " + verificacao + "\n\n")

entrada.close()
saida.close()
banco.fechar()

tempo = time.time() - inicio
taxa = alarmes_falsos / (dispensadas + alarmes_falsos) * 100

print("consultas:", consultas)
print("dispensadas:", dispensadas)
print("encontrados:", encontrados)
print("alarmes falsos:", alarmes_falsos)
print("taxa de alarme falso:", round(taxa, 2), "%")
print("memoria do filtro:", round(filtro.memoria_bytes() / 1024 / 1024, 2), "MB")
print("tempo:", round(tempo, 1), "s")
