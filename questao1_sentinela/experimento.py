import sys
import time
from pathlib import Path

from banco import Banco
from bloom_filter import BloomFilter

PASTA = Path(__file__).parent
DADOS = PASTA / "dados"
HISTORICO = DADOS / "historico.txt"
CONSULTAS = DADOS / "consultas.txt"
RESULTADOS = PASTA / "resultados_experimentos.md"


def ler_ids(caminho):
  with open(caminho, encoding="utf-8") as arquivo:
    for linha in arquivo:
      identificador = linha.strip()
      if identificador:
        yield identificador


def executar(p, n, banco):
  filtro = BloomFilter(n, p)

  inicio = time.perf_counter()
  for identificador in ler_ids(HISTORICO):
    filtro.add(identificador)
  tempo_historico = time.perf_counter() - inicio

  consultas = 0
  dispensadas = 0
  verificacoes = 0
  alarmes = 0

  inicio = time.perf_counter()
  for identificador in ler_ids(CONSULTAS):
    consultas += 1
    if filtro.contains(identificador):
      verificacoes += 1
      if not banco.existe(identificador):
        alarmes += 1
    else:
      dispensadas += 1
  tempo_consultas = time.perf_counter() - inicio

  falsos_negativos = 0
  for identificador in ler_ids(HISTORICO):
    if not filtro.contains(identificador):
      falsos_negativos += 1

  desconhecidos = dispensadas + alarmes

  return {
    "p": p,
    "m": filtro.m,
    "k": filtro.k,
    "memoria": filtro.memoria_bytes() / 1024 / 1024,
    "tempo_historico": tempo_historico,
    "tempo_consultas": tempo_consultas,
    "consultas": consultas,
    "dispensadas": dispensadas,
    "verificacoes": verificacoes,
    "alarmes": alarmes,
    "desconhecidos": desconhecidos,
    "taxa": alarmes / desconhecidos if desconhecidos else 0,
    "falsos_negativos": falsos_negativos,
  }


def montar_tabela(resultados):
  linhas = [
    ("Taxa desejada", lambda r: f"{r['p'] * 100:g}%"),
    ("Bits (m)", lambda r: f"{r['m']}"),
    ("Funções hash (k)", lambda r: f"{r['k']}"),
    ("Memória do filtro (MB)", lambda r: f"{r['memoria']:.2f}"),
    ("Tempo do histórico (s)", lambda r: f"{r['tempo_historico']:.1f}"),
    ("Tempo das consultas (s)", lambda r: f"{r['tempo_consultas']:.1f}"),
    ("Consultas processadas", lambda r: f"{r['consultas']}"),
    ("Dispensadas", lambda r: f"{r['dispensadas']}"),
    ("Verificações definitivas", lambda r: f"{r['verificacoes']}"),
    ("Alarmes falsos", lambda r: f"{r['alarmes']}"),
    ("Consultas desconhecidas", lambda r: f"{r['desconhecidos']}"),
    ("Taxa observada", lambda r: f"{r['taxa'] * 100:.3f}%"),
    ("Falsos negativos", lambda r: f"{r['falsos_negativos']}"),
  ]
  nomes = "ABCDEFGHIJ"
  tabela = ["| Métrica | " + " | ".join(nomes[i] for i in range(len(resultados))) + " |"]
  tabela.append("|---" * (len(resultados) + 1) + "|")
  for titulo, formatar in linhas:
    tabela.append("| " + titulo + " | " + " | ".join(formatar(r) for r in resultados) + " |")
  return "\n".join(tabela)


def main():
  taxas = [float(x) for x in sys.argv[1:]] or [0.05, 0.01, 0.001]

  if not HISTORICO.exists() or not CONSULTAS.exists():
    sys.exit("Arquivos não encontrados em " + str(DADOS) + ". Rode: make questao1-dados")

  n = sum(1 for _ in ler_ids(HISTORICO))

  banco = Banco(str(DADOS / "historico.db"))
  banco.carregar(HISTORICO)

  resultados = []
  for p in taxas:
    print(f"Executando taxa {p * 100:g}%...", flush=True)
    resultados.append(executar(p, n, banco))
  banco.fechar()

  tabela = montar_tabela(resultados)
  RESULTADOS.write_text(tabela + "\n", encoding="utf-8")
  print()
  print(tabela)
  print()
  print("Tabela salva em", RESULTADOS)


if __name__ == "__main__":
  main()
