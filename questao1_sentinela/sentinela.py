import sys
import time

from banco import Banco
from bloom_filter import BloomFilter
from service import Service
n = 2000000
p = 0.05
if len(sys.argv) > 1:
    p = float(sys.argv[1])
if len(sys.argv) > 2:
    n = int(sys.argv[2])

filtro = BloomFilter(n, p)
banco = Banco("dados/historico.db")
service = Service(banco, filtro)

inicio = time.time()

arquivo = open("dados/historico.txt", encoding="utf-8")
for linha in arquivo:
    filtro.add(linha.strip())
arquivo.close()

banco.carregar("dados/historico.txt")

consultas = 0
dispensadas = 0
encontrados = 0
alarmes_falsos = 0

entrada = open("dados/consultas.txt", encoding="utf-8")
saida = open("dados/saida.txt", "w", encoding="utf-8")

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

print("-|"*50)
id_busca = "USR-F25FAD37"
print(f"Consulta única de ID: {id_busca}")
id_busca, classificacao_id, verificacao_id = service.getByID(id_busca)
print(id_busca)
print(f"Classificação: {classificacao_id}")
print(f"Verificação definitiva: {verificacao_id}")