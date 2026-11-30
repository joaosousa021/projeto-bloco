.PHONY: install dev run test lint clean

# Sincroniza o ambiente virtual exatamente com o uv.lock
install:
	uv sync --frozen

# Executa o arquivo principal do projeto (ajuste o caminho se necessário)
questao_1:
	uv run python questao_1_sentinela/gerar_dados.py
	uv run python questao_1_sentinela/sentinela.py

# Remove o ambiente virtual e arquivos de cache
ifeq ($(OS),Windows_NT)
clean:
	if exist .venv rmdir /s /q .venv
	if exist __pycache__ rmdir /s /q __pycache__
	if exist .pytest_cache rmdir /s /q .pytest_cache
	if exist .ruff_cache rmdir /s /q .ruff_cache
	if exist questao_1_sentinela\dados rmdir /s /q questao_1_sentinela\dados
else
clean:
	rm -rf .venv __pycache__ .pytest_cache .ruff_cache questao_1_sentinela/dados
endif
