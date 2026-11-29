from enum import Enum
class ResultadoVerificacao(Enum):
    ENCONTRADO,
    NAO_ENCONTRAO,
    DISPENSADA

class Classificacao(Enum):
    DEFINITIVAMENTE_DESCONHECIDO,
    POSSIVELMENTE_CONHECIDO