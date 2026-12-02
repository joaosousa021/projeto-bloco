import os
import random
from pathlib import Path

QTD_HISTORICO = 2000000
QTD_CONSULTAS = 500000
PORCENTAGEM_CONHECIDOS = 0.3
PASTA = Path(__file__).parent / "dados"

random.seed(42)
os.makedirs(PASTA, exist_ok=True)

qtd_conhecidos = int(QTD_CONSULTAS * PORCENTAGEM_CONHECIDOS)
qtd_desconhecidos = QTD_CONSULTAS - qtd_conhecidos

numeros = random.sample(range(16 ** 8), QTD_HISTORICO + qtd_desconhecidos)
historico = numeros[:QTD_HISTORICO]
desconhecidos = numeros[QTD_HISTORICO:]
conhecidos = random.sample(historico, qtd_conhecidos)

consultas = conhecidos + desconhecidos
random.shuffle(consultas)

with open(os.path.join(PASTA, "historico.txt"), "w") as arquivo:
  for x in historico:
    arquivo.write("USR-" + format(x, "08X") + "\n")

with open(os.path.join(PASTA, "consultas.txt"), "w") as arquivo:
  for x in consultas:
    arquivo.write("USR-" + format(x, "08X") + "\n")

print("historico.txt:", len(historico), "ids")
print("consultas.txt:", len(consultas), "ids (", qtd_conhecidos, "estao no historico )")
