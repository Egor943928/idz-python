.PHONY: run test lint format audit install

install:
	pip install -r requirements.txt

run:
	python app.py

test:
	pytest --doctest-modules --cov=app tests/ -v

lint:
	ruff check .
	ruff format --check .

format:
	ruff check --fix .
	ruff format .

audit:
	safety check -r requirements.txt