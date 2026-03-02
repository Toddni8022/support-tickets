.PHONY: help setup test lint run docker-build docker-up clean

help:
	@echo "Available targets:"
	@echo "  setup        Install dependencies in a virtual environment"
	@echo "  test         Run the test suite with coverage"
	@echo "  lint         Run ruff linter"
	@echo "  run          Start the Streamlit application"
	@echo "  docker-build Build the Docker image"
	@echo "  docker-up    Start the application with Docker Compose"
	@echo "  clean        Remove build and cache artefacts"

setup:
	python -m pip install --upgrade pip
	pip install -r requirements.txt
	pip install -e .

test:
	pytest --cov=src/support_tickets --cov-report=term-missing tests/

lint:
	ruff check src/ tests/
	ruff format --check src/ tests/

run:
	streamlit run streamlit_app.py

docker-build:
	docker build -t support-tickets .

docker-up:
	docker-compose up --build

clean:
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	rm -rf .pytest_cache htmlcov .coverage dist build *.egg-info src/*.egg-info
