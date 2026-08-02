.PHONY: install run test lint audit check

install:
	python -m pip install -r requirements-dev.txt

run:
	flask --app wsgi run --debug

test:
	python -m pytest

lint:
	ruff check .

audit:
	pip-audit -r requirements.txt

check: lint test
