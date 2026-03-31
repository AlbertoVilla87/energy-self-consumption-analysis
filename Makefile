.PHONY: help install sync update clean test format lint run-example jupyter

help:  ## Show this help message
	@echo "Usage: make [target]"
	@echo ""
	@echo "Available targets:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  %-15s %s\n", $$1, $$2}'

install:  ## Install dependencies with uv
	uv sync
	@echo ""
	@echo "Installation complete! Run 'make verify' to check everything is working."

verify:  ## Verify installation is correct
	uv run python scripts/verify_installation.py

sync:  ## Sync dependencies (same as install)
	uv sync

update:  ## Update all dependencies
	uv sync --upgrade

add:  ## Add a new dependency (usage: make add PKG=package-name)
	uv add $(PKG)

add-dev:  ## Add a development dependency (usage: make add-dev PKG=package-name)
	uv add --dev $(PKG)

clean:  ## Remove virtual environment and cache files
	rm -rf .venv
	rm -rf .ruff_cache
	rm -rf .mypy_cache
	rm -rf .pytest_cache
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

test:  ## Run tests with pytest
	uv run pytest

format:  ## Format code with black
	uv run black src/ examples/

lint:  ## Lint code with ruff
	uv run ruff check src/ examples/

type-check:  ## Type check with mypy
	uv run mypy src/

run-example:  ## Run the energy balance analysis example
	uv run python examples/analyze_energy_balance.py

jupyter:  ## Start Jupyter notebook server
	uv run jupyter notebook

jupyter-lab:  ## Start JupyterLab server
	uv run jupyter lab

shell:  ## Activate virtual environment shell
	@echo "Run: source .venv/bin/activate"

deps:  ## Show installed dependencies
	uv pip list

tree:  ## Show dependency tree
	uv pip list --tree

info:  ## Show project info
	@echo "Project: energy-self-consumption-analysis"
	@echo "Python version: $$(uv run python --version)"
	@echo "Virtual env: .venv"
	@echo "Package manager: uv"
