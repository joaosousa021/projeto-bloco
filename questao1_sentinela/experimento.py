import random
import time

from bloom_filter import BloomFilter

N = 2000000
QTD_DESCONHECIDOS = 350000

random.seed(42)
numeros = random.sample(range(16 ** 8), N + QTD_DESCONHECIDOS)

conhecidos = []
for x in numeros[:N]:
  conhecidos.append("USR-" + format(x, "08X"))

desconhecidos = []
for x in numeros[N:]:
  desconhecidos.append("USR-" + format(x, "08X"))

print("Inseridos:", N, "| Consultas de ids que nao existem:", QTD_DESCONHECIDOS)
print()

for p in [0.05, 0.01, 0.001]:
  filtro = BloomFilter(N, p)

  inicio = time.time()
  for identificador in conhecidos:
    filtro.add(identificador)
  tempo = time.time() - inicio

  falsos_negativos = 0
  for identificador in conhecidos[:100000]:
    if not filtro.contains(identificador):
      falsos_negativos += 1

  alarmes = 0
  for identificador in desconhecidos:
    if filtro.contains(identificador):
      alarmes += 1
  taxa = alarmes / len(desconhecidos) * 100

  print("Taxa desejada:", p * 100, "%")
  print("  m =", filtro.m, "bits | k =", filtro.k)
  print("  memoria:", round(filtro.memoria_bytes() / 1024 / 1024, 2), "MB")
  print("  tempo de insercao:", round(tempo, 2), "s")
  print("  falsos negativos:", falsos_negativos)
  print("  alarmes falsos:", alarmes)
  print("  taxa observada:", round(taxa, 3), "%")
  print()

print("Para comparar: so os caracteres dos ids dariam", round(N * 12 / 1024 / 1024, 1), "MB")
