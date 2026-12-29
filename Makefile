UV ?= uv
UVX ?= uvx
RUN ?= $(UV) run --locked
PYTHON ?= python
RUFF ?= ruff
MYPY ?= mypy
PYTEST ?= pytest
SPHINXBUILD ?= sphinx-build
PIP_AUDIT ?= $(UVX) pip-audit

.DEFAULT_GOAL := help
# The tasks share a uv environment with different dependency sets.
.NOTPARALLEL:
.PHONY: help venv install test cover fmt lint check migrations build docs audit clean

help: ## Show this help
	@awk -F ':.*## ' '/^[a-zA-Z0-9_-]+:.*## / {printf "  %-12s %s\n", $$1, $$2}' $(MAKEFILE_LIST) | sort

venv: ## Create the virtual environment
	$(UV) venv --allow-existing

install: ## Install the locked development dependencies
	$(UV) sync --locked --group dev

test: ## Run the tests against the example project
	$(RUN) $(PYTEST)

cover: ## Run the tests and write an HTML coverage report
	$(RUN) $(PYTEST) --cov-report=html

fmt: ## Format the code with Ruff
	$(RUN) $(RUFF) format .

lint: ## Check lint, formatting and types
	$(RUN) $(RUFF) check .
	$(RUN) $(RUFF) format --check .
	$(RUN) $(MYPY)

migrations: ## Check the example project and look for missing migrations
	cd example && $(RUN) $(PYTHON) manage.py check
	cd example && $(RUN) $(PYTHON) manage.py makemigrations --check --dry-run terms

build: ## Build the source distribution and wheel
	$(UV) build

docs: ## Build the HTML documentation with warnings as errors
	$(RUN) --extra docs $(SPHINXBUILD) -W -b html docs docs/_build/html

audit: ## Audit the locked runtime dependencies
	@set -e; requirements=$$(mktemp); \
		trap 'rm -f "$$requirements"' EXIT; \
		$(UV) export --locked --no-dev --no-emit-project --no-hashes > "$$requirements"; \
		$(PIP_AUDIT) --strict -r "$$requirements"

check: install lint migrations test docs audit ## Run all CI checks for the current Python version

clean: ## Remove build outputs, coverage reports and tool caches
	rm -rf build dist docs/_build htmlcov .coverage .mypy_cache .pytest_cache .ruff_cache
