from enum import Enum
class ResultadoVerificacao(Enum):
    ENCONTRADO = "encontrado"
    NAO_ENCONTRAO = "não encontrado"
    DISPENSADA = "dispensada"

class Classificacao(Enum):
    DEFINITIVAMENTE_DESCONHECIDO = "definitivamente desconhecido"
    POSSIVELMENTE_CONHECIDO = "possivelmente conhecido"