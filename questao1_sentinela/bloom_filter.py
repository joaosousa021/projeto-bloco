import math
import mmh3


def calcular_m_k(n, p):
  m = math.ceil(-(n * math.log(p)) / (math.log(2) ** 2))
  k = math.ceil((m / n) * math.log(2))
  return m, k


class BloomFilter():

  def __init__(self, n=2000000, p=0.01):
    self.n = n
    self.p = p
    self.m, self.k = calcular_m_k(n, p)
    self.bit_array = bytearray(math.ceil(self.m / 8))

  def funcao_hash(self, item, semente):
    return mmh3.hash(item, semente) % self.m

  def ligar_bit(self, posicao):
    byte = posicao // 8
    bit = posicao % 8
    self.bit_array[byte] = self.bit_array[byte] | (1 << bit)

  def bit_ligado(self, posicao):
    byte = posicao // 8
    bit = posicao % 8
    return (self.bit_array[byte] & (1 << bit)) != 0

  def add(self, item):
    for semente in range(self.k):
      self.ligar_bit(self.funcao_hash(item, semente))

  def contains(self, item):
    for semente in range(self.k):
      if not self.bit_ligado(self.funcao_hash(item, semente)):
        return False
    return True

  def memoria_bytes(self):
    return len(self.bit_array)
