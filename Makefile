.PHONY: help venv venv-guard install activate format lint run
SOURCES := run.py coded_tools
.DEFAULT_GOAL := help

RUFF_FORMAT_CHECK := --check --diff
RUFF_LINT_CHECK   := --output-format=full
RUFF_IMPORTS_FIX  := --select I --fix

venv:
	@if [ ! -d "venv" ]; then \
		echo "Creating virtual environment in ./venv..."; \
		python3 -m venv venv; \
		echo "Virtual environment created."; \
	else \
		echo "Virtual environment already exists."; \
	fi

venv-guard:
	@if [ -z "$$VIRTUAL_ENV" ] && [ -z "$$CONDA_DEFAULT_ENV" ] && \
	  ! (pipenv --venv >/dev/null 2>&1) && ! (uv venv list >/dev/null 2>&1); then \
		echo ""; \
		echo "Error: This task must be run inside an active Python virtual environment."; \
		echo "Please activate one before continuing."; \
		echo ""; \
		echo "Examples:"; \
		echo "  venv:   source venv/bin/activate"; \
		echo "  Conda:  conda activate <env_name>"; \
		echo ""; \
		exit 1; \
	fi

install: venv ## Install all dependencies into the virtual environment
	@echo "Installing dependencies..."
	@. venv/bin/activate && pip install --upgrade pip
	@. venv/bin/activate && pip install -r requirements.txt
	@echo "Done."

activate: ## Show how to activate the virtual environment
	@if [ ! -d "venv" ]; then \
		echo "No virtual environment found. Run: make install"; \
	else \
		echo "Run: source venv/bin/activate"; \
	fi

format: venv-guard ## Auto-format source files with ruff
	ruff check $(RUFF_IMPORTS_FIX) $(SOURCES)
	ruff format $(SOURCES)

lint: venv-guard ## Check formatting and lint source files
	ruff format $(SOURCES) $(RUFF_FORMAT_CHECK)
	ruff check $(SOURCES) $(RUFF_LINT_CHECK)
	pylint $(SOURCES)

run: ## Start the DARC neuro-san server and nsflow UI
	python run.py

help: ## Show this help message
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | \
	awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-15s\033[m %s\n", $$1, $$2}'
