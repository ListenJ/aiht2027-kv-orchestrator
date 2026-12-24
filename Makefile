.PHONY: install lint format test check docs build clean

install:
	python -m pip install -e ".[dev,docs]"

lint:
	ruff check .
	ruff format --check .
	mypy src

format:
	ruff check --fix .
	ruff format .

test:
	pytest --cov=aiht2027_kv_orchestrator --cov-report=term-missing

docs:
	mkdocs serve

check: lint test
	mkdocs build --strict

build:
	python -m build
	python -m twine check dist/*

clean:
	rm -rf build dist site .coverage .pytest_cache .mypy_cache .ruff_cache htmlcov
