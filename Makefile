.PHONY: help install install-dev test test-cov lint format type-check security-check clean docker-build docker-up docker-down migrate migrate-create migrate-upgrade migrate-downgrade run dev

PYTHON = python3
PIP = pip
PYTEST = pytest
ALEMBIC = alembic

help:
	@echo "Available commands:"
	@echo "  install          Install production dependencies"
	@echo "  install-dev      Install development dependencies"
	@echo "  test             Run tests"
	@echo "  test-cov         Run tests with coverage"
	@echo "  lint             Run linters"
	@echo "  format           Format code with black and isort"
	@echo "  type-check       Run mypy type checking"
	@echo "  security-check   Run security scans"
	@echo "  clean            Clean cache files"
	@echo "  docker-build     Build Docker image"
	@echo "  docker-up        Start Docker containers"
	@echo "  docker-down      Stop Docker containers"
	@echo "  migrate          Run database migrations"
	@echo "  migrate-create   Create new migration"
	@echo "  run              Run production server"
	@echo "  dev              Run development server with auto-reload"

install:
	$(PIP) install -r requirements.txt

install-dev:
	$(PIP) install -r requirements-dev.txt
	pre-commit install

test:
	$(PYTEST) tests/ -v

test-cov:
	$(PYTEST) tests/ --cov=src --cov-report=term-missing --cov-report=html

lint:
	flake8 src tests
	black --check src tests
	isort --check-only src tests

format:
	black src tests
	isort src tests

type-check:
	mypy src

security-check:
	bandit -r src -f json -o bandit-report.json || true
	safety check

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type f -name "*.pyd" -delete
	find . -type f -name ".coverage" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
	find . -type d -name ".mypy_cache" -exec rm -rf {} +
	rm -rf htmlcov/ .coverage

docker-build:
	docker build -t eventhub-api:latest .

docker-up:
	docker-compose up -d

docker-down:
	docker-compose down

migrate:
	$(ALEMBIC) upgrade head

migrate-create:
	@read -p "Enter migration message: " msg; \
	$(ALEMBIC) revision --autogenerate -m "$$msg"

migrate-upgrade:
	$(ALEMBIC) upgrade +1

migrate-downgrade:
	$(ALEMBIC) downgrade -1

run:
	uvicorn src.main:app --host [IP_REDACTED] --port 8000

dev:
	uvicorn src.main:app --host [IP_REDACTED] --port 8000 --reload --reload-dir src
