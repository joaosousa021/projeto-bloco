# Projeto de Bloco: Ciência da Computação

- Questão 1: Operação Sentinela (Bloom Filter + SQLite)
- Questão 2: Operação Conecta Brasil (Kruskal)

## Instalar

Precisa do Python 3.13. Na pasta do projeto:

```
pip install mmh3 networkx matplotlib
```

## Questão 1

Gerar os dados (2 milhões de ids no histórico e 500 mil consultas):

```
python questao1_sentinela/gerar_dados.py
```

Rodar o sentinela (o resultado de cada consulta vai para `questao1_sentinela/dados/saida.txt`):

```
python questao1_sentinela/sentinela.py
```

Para mudar a taxa de falso positivo é só passar ela no final, por exemplo `python questao1_sentinela/sentinela.py 0.01`.

## Testes

Testes do Bloom Filter:

```
python -m unittest discover -s questao1_sentinela -v
```

Experimento comparando as taxas 5%, 1% e 0,1% (precisa ter gerado os dados antes e demora alguns minutos):

```
python questao1_sentinela/experimento.py
```

## Questão 2

Lê o `questao2_grafo/rede.txt`, mostra o resultado na tela e grava o `questao2_grafo/historico.txt`:

```
python questao2_grafo/leitor.py
```

Quem tiver `uv` e `make` também pode usar `make install`, `make questao1`, `make questao1-teste`, `make questao1-experimento` e `make questao2`.
