# Projeto Final de Algoritmos e Estruturas de Dados: relatório técnico

## Visão geral

O projeto resolve dois problemas, ambos em Python 3:

| Questão | Problema | Solução | Pasta |
|---|---|---|---|
| 1. Operação Sentinela | Descartar identificadores desconhecidos antes de consultar a base | Filtro de Bloom e verificação em SQLite | `questao1_sentinela/` |
| 2. Operação Conecta Brasil | Interligar municípios com o menor custo | Kruskal com heap mínima e Union-Find | `questao2_grafo/` |

### Como executar

O ambiente é gerenciado com `uv`, e os comandos estão no `Makefile`.

| Comando | O que faz |
|---|---|
| `make install` | Instala as dependências |
| `make questao1` | Gera os dados e executa a questão 1 |
| `make questao1-teste` | Executa os testes do filtro |
| `make questao1-experimento` | Compara as três taxas (requer os dados gerados) |
| `make questao2` | Executa a questão 2 sobre `rede.txt` |

---

# Questão 1 – Operação Sentinela

## 1.a) Estratégia adotada

A camada preliminar é um **filtro de Bloom** implementado no projeto (`bloom_filter.py`): um vetor de m bits, inicialmente zerados, e k funções de hash.

- **Inserção:** para cada identificador são calculadas k posições, e os bits correspondentes são ligados.
- **Consulta:** as mesmas k posições são verificadas. Se algum bit está desligado, o resultado é `DEFINITIVAMENTE_DESCONHECIDO`. Se todos estão ligados, é `POSSIVELMENTE_CONHECIDO`.

As k funções são obtidas com o MurmurHash3 (`mmh3`), usando as sementes 0 a k − 1, com o resultado reduzido módulo m. Os bits são armazenados em um `bytearray`, 8 por byte.

**Por que não há falso negativo.** A inserção de um identificador liga todas as suas posições, e sem remoções nenhum bit volta a zero. A consulta posterior encontra todas ligadas. Já um identificador nunca inserido pode ter todas as suas posições ligadas por outros, o que gera um alarme falso.

Os identificadores `POSSIVELMENTE_CONHECIDO` seguem para a verificação definitiva em uma tabela SQLite em que o identificador é a chave primária, e portanto indexado. Os arquivos de entrada são lidos linha a linha.

## 1.b) Dimensionamento

Os parâmetros são a quantidade esperada de registros n e a taxa desejada de alarmes falsos p:

- Número de bits: m = ⌈−n · ln p / (ln 2)²⌉
- Número de hashes: k = ⌈(m / n) · ln 2⌉
- Taxa teórica resultante: (1 − e^(−kn/m))^k

Eles podem ser alterados sem modificar o código: `uv run python questao1_sentinela/sentinela.py 0.01 2000000` (taxa e quantidade).

| n = 2.000.000 | A (5%) | B (1%) | C (0,1%) |
|---|---|---|---|
| Bits por identificador | 6,24 | 9,59 | 14,38 |
| Hashes (k) | 5 | 7 | 10 |
| Memória (MB) | 1,49 | 2,29 | 3,43 |
| Taxa teórica | 5,10% | 1,00% | 0,10% |

A memória cresce linearmente com n e com o logaritmo de 1/p: cada divisão de p por 10 acrescenta cerca de 4,8 bits por identificador. Se forem inseridos mais registros que o previsto, a taxa de alarmes falsos aumenta, mas continua sem haver falsos negativos.

Na configuração A, o arredondamento de k para um inteiro deixa a taxa teórica um pouco acima dos 5% desejados. Para respeitar esse máximo seria preciso aumentar m.

## 1.c) Análise de complexidade

Com n identificadores, m bits e k hashes. Os identificadores têm tamanho fixo e curto, então cada hash tem custo constante.

| Operação | Tempo |
|---|---|
| Inserção no filtro | O(k) |
| Consulta ao filtro | O(k) no pior caso; para no primeiro bit desligado |
| Construção do filtro | O(n · k) |
| Verificação no SQLite | O(log n) |

O espaço do filtro é **O(m)** bits, ou O(n · log(1/p)), e não depende do tamanho dos identificadores. A base SQLite ocupa O(n), mas fica em disco.

## 1.d) Resultados experimentais

**Dados:** 2.000.000 de identificadores históricos e 500.000 consultas, sendo 150.000 conhecidos e 350.000 desconhecidos (`gerar_dados.py`, semente 42).

**Medidas:** o tempo do histórico inclui a leitura e a inserção no filtro. O tempo das consultas inclui a leitura, o filtro e a verificação no SQLite, sem a gravação da saída. A taxa observada é a razão entre os alarmes falsos e as consultas realmente desconhecidas. Os tempos são de uma execução.

| Métrica | A | B | C |
|---|---|---|---|
| Taxa desejada | 5% | 1% | 0,1% |
| Memória do filtro (MB) | 1,49 | 2,29 | 3,43 |
| Tempo do histórico (s) | 6,0 | 9,5 | 13,8 |
| Tempo das 500.000 consultas (s) | 18,3 | 16,5 | 15,9 |
| Consultas dispensadas | 332.264 | 346.483 | 349.666 |
| Verificações definitivas | 167.736 | 153.517 | 150.334 |
| Alarmes falsos | 17.736 | 3.517 | 334 |
| Taxa observada | 5,067% | 1,005% | 0,095% |
| Falsos negativos | 0 | 0 | 0 |

**Análise.**

- As taxas observadas ficaram próximas das teóricas. A configuração A superou levemente o máximo de 5%.
- O filtro dispensou entre 66,5% e 69,9% das consultas, perto do máximo possível de 70% para estes dados.
- Passar de A para B custa 0,80 MB e reduz os alarmes falsos em cerca de 5 vezes. Passar de B para C custa 1,14 MB e os reduz em cerca de 10 vezes.
- O tempo de construção cresce com k.
- O tempo de consulta diminuiu de A para C, mas os tempos variam bastante entre execuções, e essa diferença não permite uma conclusão.

## 1.e) Discussão técnica

**Vantagens**

- Memória pequena: 1,49 a 3,43 MB, contra cerca de 22,9 MB só para os caracteres dos identificadores.
- Nenhum identificador registrado é descartado.
- Evita a maior parte das consultas desnecessárias à base.

**Limitações**

- Não permite remover identificadores.
- A capacidade é definida na criação: crescer além de n exige reconstruir o filtro.
- O filtro é reconstruído a cada execução, pois não é salvo em disco.
- Compara apenas identificadores exatamente iguais.
- O MurmurHash3 não é criptográfico. Com sementes conhecidas, um atacante pode fabricar identificadores que gerem alarmes falsos e sobrecarreguem a base.

**Uso em um sistema real.** A solução é adequada quando a maioria das consultas é de identificadores desconhecidos e a verificação definitiva é cara, como em uma base remota. Quando quase todas as consultas são de identificadores conhecidos, o filtro só acrescenta trabalho. O ganho de tempo em relação a consultar a base diretamente não foi medido neste projeto.

---

# Questão 2 – Operação Conecta Brasil

## 2.a) Modelagem do problema

A rede é um grafo não direcionado e ponderado G = (V, E). Cada município é um vértice, cada conexão possível é uma aresta e o custo de implantação é o peso. O problema é encontrar a árvore geradora mínima (MST): o conjunto de arestas de menor custo total que conecta todos os vértices sem formar ciclos.

O arquivo `rede.txt` informa N e M na primeira linha, seguidos de uma conexão `A B C` por linha. A representação usa três estruturas:

- **Heap mínima** (`MinHeap`): guarda as arestas como tuplas `(custo, A, B)` e entrega sempre a mais barata.
- **Conjuntos de vizinhos** (`HashVertice`): um dicionário de município para o conjunto de vizinhos, usado para descartar conexões de um município com ele mesmo e pares repetidos.
- **Mapa de índices** (`vertices_map`): traduz o identificador do município para um índice usado nos vetores do Union-Find.

O número de municípios vem da primeira linha do arquivo, e assim municípios sem nenhuma conexão também são contados.

Na implementação atual, quando um mesmo par aparece mais de uma vez, é mantida a primeira ocorrência, mesmo que uma posterior seja mais barata.

## 2.b) Estratégia de seleção

Foi usado o algoritmo de Kruskal:

1. Inserir as conexões na heap.
2. Retirar a conexão mais barata.
3. Se os dois municípios estão em grupos diferentes, selecionar a conexão e unir os grupos. Caso contrário, descartá-la, pois formaria um ciclo.
4. Repetir até selecionar N − 1 conexões ou esvaziar a heap.

**Por que o custo é mínimo.** Pela propriedade de corte, se os vértices são divididos em dois conjuntos, a aresta mais barata que liga um ao outro pertence a alguma MST. Quando Kruskal seleciona uma aresta, ela liga o grupo de um de seus extremos ao restante do grafo, e nenhuma aresta mais barata faz essa ligação: se fizesse, já teria sido examinada e teria unido o grupo. Logo, cada escolha pode ser estendida até uma solução ótima. Com empates de custo podem existir várias MSTs, todas com o mesmo custo total.

Se a heap esvazia antes de N − 1 seleções, não existe solução que conecte todos os municípios.

## 2.c) Gerenciamento da conectividade

Os grupos são representados por uma estrutura Union-Find. Cada grupo é uma árvore: o vetor `pai` indica o pai de cada vértice, e a raiz, que aponta para si mesma, identifica o grupo. No início, cada município é seu próprio grupo.

- **Identificação (`find`)**: sobe de pai em pai até a raiz. Dois municípios estão no mesmo grupo quando têm a mesma raiz.
- **Consolidação (`union`)**: faz a raiz de um grupo apontar para a raiz do outro.

A cada conexão selecionada, o número de grupos independentes diminui em 1. Esse valor, N menos o número de conexões já selecionadas, é gravado em `historico.txt`.

## 2.d) Otimizações implementadas

**União por rank.** O vetor `rank` guarda a altura de cada árvore. Na união, a árvore mais baixa é pendurada na mais alta. A altura só aumenta quando as duas têm o mesmo rank, e por isso uma árvore de altura r tem pelo menos 2^r vértices. A altura fica limitada a log₂ N.

**Parada antecipada.** O laço termina assim que N − 1 conexões são selecionadas.

**Efeito no desempenho.** Para medi-lo, um programa auxiliar executou as operações de união sobre as 250.000 conexões do cenário C, já ordenadas, processando todas, sem parada antecipada.

| Variante | Altura máxima final | Passos médios por `find` | Tempo |
|---|---|---|---|
| Sem otimização | 7.939 | 4.212,31 | 174,18 s |
| União por rank (usada) | 7 | 1,89 | 0,22 s |
| Rank e compressão de caminho | 2 | 0,95 | 0,18 s |

A união por rank reduziu o tempo em centenas de vezes. A compressão de caminho, que **não** faz parte da implementação atual, traria um ganho adicional pequeno nesta carga. Sem otimização, a altura obtida também ultrapassaria o limite de recursão padrão do Python se o `find` fosse recursivo.

## 2.e) Análise de complexidade

Considerando N municípios e M conexões:

| Etapa | Tempo |
|---|---|
| Leitura e descarte de repetidas | O(M) em média |
| Inserção na heap | O(M log M) no pior caso |
| Inicialização do Union-Find | O(N) |
| Retiradas da heap (até M) | O(M log M) |
| Operações `find` e `union` (até M) | O(M log N) |

O total é **O(N + M log M)**. Sem pares repetidos, M ≤ N(N − 1)/2, então log M ≤ 2 log N, e o total também pode ser escrito como O(N + M log N).

O espaço é **O(N + M)**: a heap e os conjuntos de vizinhos crescem com M, e os vetores `pai` e `rank` crescem com N.

## 2.f) Resultados experimentais

**Ambiente:** Python 3.13.9, processador Intel64 Family 6 Model 186, 12 processadores lógicos, Windows 11.

**Dados:** redes geradas aleatoriamente (semente 42), conectadas, sem pares repetidos e com custos inteiros de 1 a 10.000.

**Medidas:** o tempo inclui leitura, montagem das estruturas, Kruskal e gravação do histórico, e é a mediana de três execuções. A memória é o pico medido com `tracemalloc` em uma execução separada.

| Cenário | A | B | C |
|---|---|---|---|
| Municípios | 100 | 5.000 | 50.000 |
| Conexões disponíveis | 500 | 25.000 | 250.000 |
| Tempo total (s) | 0,004 | 0,25 | 4,75 |
| Pico de memória (MB) | 0,20 | 10,29 | 106,85 |
| Conexões selecionadas | 99 | 4.999 | 49.999 |
| Custo final | 121.005 | 5.971.762 | 59.703.831 |
| Conexões descartadas | 401 | 20.001 | 200.001 |

Nos três cenários, o custo final coincidiu com o de uma implementação independente do algoritmo de Prim, usada apenas para conferência.

**Rede desconectada.** Em um teste com 5 municípios e as conexões 1–2 e 3–4, o programa selecionou 2 conexões e informou que a rede não está completamente conectada.

**Escalabilidade.** De B para C a entrada cresce 10 vezes, o tempo cresce cerca de 19 vezes e a memória cerca de 10 vezes. A memória acompanha o O(N + M). O tempo cresce mais do que o fator de aproximadamente 12 esperado de M log M. Uma causa possível é o custo de acesso à memória em estruturas maiores, o que não foi verificado.

## 2.g) Limitações

O menor custo de implantação não é o único critério em uma rede real:

- **Redundância.** Uma árvore não tem caminhos alternativos: o rompimento de um único cabo divide a rede. Serviços essenciais costumam exigir anéis ou rotas de reserva.
- **Latência.** A MST minimiza o custo total, não a distância entre dois municípios. A comunicação entre cidades vizinhas pode passar por um caminho longo.
- **Capacidade.** Trechos centrais concentram o tráfego de muitos municípios e podem se tornar gargalos.
- **Prioridades.** Hospitais, centros administrativos e áreas mais populosas podem justificar conexões mais caras.
- **Custo ao longo do tempo.** Manutenção, risco de danos e expansão futura não aparecem em um custo único de implantação.
- **Prazos e licenças.** A conexão mais barata pode demorar mais para ser autorizada.
