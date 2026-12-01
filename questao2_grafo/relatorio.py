class Relatorio:

    def __init__(self, municipios_analisados, conexoes_disponiveis, conexoes_selecionadas: list, custo_total_mst, custo_total, situacao):
        self.municipios_analisados = municipios_analisados
        self.conexoes_disponiveis = conexoes_disponiveis
        self.conexoes_selecionadas = conexoes_selecionadas
        self.custo_total_mst = custo_total_mst
        self.custo_total = custo_total
        self.situacao = situacao

    def exibir(self):
        print("=== CONECTA BRASIL ===")
        print("")
        print(f"Múnicipios analisados: {self.municipios_analisados}")
        print(f"Conexões disponíveis: {self.conexoes_disponiveis}")
        print("")
        for w, u, v in self.conexoes_selecionadas:
            print(f"{u} - {v} | Custo: {w}")
        print("")
        print("-----------------------------")
        print("")
        print(f"Total das conexões: {len(self.conexoes_selecionadas)}")
        print(f"Custo total: {self.custo_total_mst}")
        print("")
        print(f"Custo de todas as conexões: {self.custo_total}")
        economia_obtida = self.custo_total - self.custo_total_mst
        print(f"Economia obtida: {economia_obtida}")
        print(f"Economia percentual: {(economia_obtida / self.custo_total) * 100: .2f} %")
            
        print(f"Situação: { 'REDE COMPLETAMENTE CONECTADA 'if self.situacao else 'REDE NÃO COMPLETAMENTE CONECTADA'}")

    