# Heap Minima
class MinHeap:
    def __init__(self):
        self._heap = []

    def _get_pai_index(self, index):
        return (index - 1) // 2

    def _get_filhoE_index(self, index):
        return 2 * index + 1

    def _get_filhoD_index(self, index):
        return 2 * index + 2

    def _troca(self, i, j):
        self._heap[i], self._heap[j] = self._heap[j], self._heap[i]

    def _heapify_sobe(self, index):
        pai_index = self._get_pai_index(index)

        while index > 0 and self._heap[index] < self._heap[pai_index]:
            self._troca(index, pai_index)
            index = pai_index
            pai_index = self._get_pai_index(index)

    def _heapify_desce(self, index):
        ultimo_index = len(self._heap) - 1

        while True:
            filhoE_index = self._get_filhoE_index(index)
            filhoD_index = self._get_filhoD_index(index)
            menor = index

            if (filhoE_index <= ultimo_index
                    and self._heap[filhoE_index] < self._heap[menor]):
                menor = filhoE_index

            if (filhoD_index <= ultimo_index
                    and self._heap[filhoD_index] < self._heap[menor]):
                menor = filhoD_index

            if menor != index:
                self._troca(index, menor)
                index = menor
            else:
                break

    def inserir(self, valor):
        self._heap.append(valor)
        self._heapify_sobe(len(self._heap) - 1)

    def extrair_min(self):
        if not self._heap:
            return None

        if len(self._heap) == 1:
            return self._heap.pop()

        raiz = self._heap[0]
        self._heap[0] = self._heap.pop()
        self._heapify_desce(0)

        return raiz

    def olhar(self):
        if self._heap:
            return self._heap[0]
        return None

    def __len__(self):
        return len(self._heap)

    def imprimir(self):
        for valor in self._heap:
            print(valor, end=" ")

