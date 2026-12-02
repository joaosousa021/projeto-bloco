export PYTHONUTF8 = 1

.PHONY: install questao1 questao1-dados questao1-teste questao1-experimento questao2 clean

install:
	uv sync

questao1-dados:
	uv run python questao1_sentinela/gerar_dados.py

questao1: questao1-dados
	uv run python questao1_sentinela/sentinela.py

questao1-teste:
	cd questao1_sentinela && uv run python -m unittest test_bloom_filter -v

questao1-experimento:
	uv run python questao1_sentinela/experimento.py

questao2:
	uv run python questao2_grafo/leitor.py

ifeq ($(OS),Windows_NT)
clean:
	if exist .venv rmdir /s /q .venv
	if exist questao1_sentinela\dados rmdir /s /q questao1_sentinela\dados
else
clean:
	rm -rf .venv .pytest_cache .ruff_cache questao1_sentinela/dados
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
endif
