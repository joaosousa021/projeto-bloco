import sqlite3


class Banco:

    def __init__(self, caminho):
        self.conexao = sqlite3.connect(caminho)
        self.conexao.execute(
            "CREATE TABLE IF NOT EXISTS historico (id TEXT PRIMARY KEY)"
        )

    def carregar(self, caminho_arquivo):
        self.conexao.execute("DELETE FROM historico")
        lote = []
        with open(caminho_arquivo, encoding="utf-8") as arquivo:
            for linha in arquivo:
                identificador = linha.strip()
                if identificador == "":
                    continue
                lote.append((identificador,))
                if len(lote) == 50000:
                    self.conexao.executemany(
                        "INSERT OR IGNORE INTO historico (id) VALUES (?)", lote
                    )
                    lote = []
        if len(lote) > 0:
            self.conexao.executemany(
                "INSERT OR IGNORE INTO historico (id) VALUES (?)", lote
            )
        self.conexao.commit()

    def existe(self, identificador):
        resultado = self.conexao.execute(
            "SELECT 1 FROM historico WHERE id = ?", (identificador,)
        ).fetchone()
        return resultado is not None

    def total(self):
        return self.conexao.execute("SELECT COUNT(*) FROM historico").fetchone()[0]

    def fechar(self):
        self.conexao.close()
