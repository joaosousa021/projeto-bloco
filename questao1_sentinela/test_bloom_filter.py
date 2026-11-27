import unittest

from bloom_filter import BloomFilter, calcular_m_k


class TestBloomFilter(unittest.TestCase):

  def setUp(self):
    self.filtro = BloomFilter(10000, 0.01)
    self.ids = []
    for i in range(10000):
      self.ids.append("USR-" + format(i, "08X"))
    for identificador in self.ids:
      self.filtro.add(identificador)

  def test_calculo_m_k(self):
    m, k = calcular_m_k(2000000, 0.01)
    self.assertEqual(m, 19170117)
    self.assertEqual(k, 7)

  def test_filtro_vazio(self):
    vazio = BloomFilter(100, 0.01)
    self.assertFalse(vazio.contains("USR-8F31A92C"))

  def test_sem_falso_negativo(self):
    for identificador in self.ids:
      self.assertTrue(self.filtro.contains(identificador))

  def test_taxa_de_alarme_falso(self):
    alarmes = 0
    for i in range(500000, 510000):
      if self.filtro.contains("USR-" + format(i, "08X")):
        alarmes += 1
    taxa = alarmes / 10000
    self.assertLess(taxa, 0.02)

  def test_memoria(self):
    tamanho_dos_ids = 10000 * 12
    self.assertLess(self.filtro.memoria_bytes(), tamanho_dos_ids)
