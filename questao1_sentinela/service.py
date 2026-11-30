from banco import Banco
from bloom_filter import BloomFilter


class Service:

    def __init__(self, banco: Banco, filtro: BloomFilter):
        self.banco = banco
        self.filtro = filtro
# Método de consulta única
    def getByID(self, id):
        if self.filtro.contains(id):
            classificacao = "POSSIVELMENTE_CONHECIDO"
            if self.banco.existe(id):
                verificacao = "ENCONTRADO"
            else:
                verificacao = "NÃO_ENCONTRADO"
        else:
            classificacao = "DEFINITIVAMENTE_DESCONHECIDO"
            verificacao = "DISPENSADA"

        return id, classificacao, verificacao

