from pathlib import Path

class Historico:
    def __init__(self, registros: list):
        self.registros = registros

    def salvar(self, caminho=Path(__file__).parent / "historico.txt"):
        with open(caminho, "w", encoding="utf-8") as arquivo:
            for u, v, w, grupos in self.registros:
                arquivo.write(f"Conexão: {u} - {v}\n")
                arquivo.write(f"Custo: {w}\n")
                arquivo.write(f"Grupos indepdentes restantes: {grupos}\n")
                arquivo.write("\n")