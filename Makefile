.PHONY: install test run clean lint format migration upgrade

# Install dependencies
install:
	pip install -r requirements.txt

# Run tests
test:
	pytest

# Run tests with coverage
test-cov:
	pytest --cov=app --cov-report=html

# Run the application
run:
	uvicorn app.main:app --reload

# Run the application in production mode
run-prod:
	uvicorn app.main:app --host 0.0.0.0 --port 8000

# Clean cache and temporary files
clean:
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	rm -rf .pytest_cache
	rm -rf htmlcov
	rm -f test_db.sqlite

# Lint code
lint:
	flake8 app tests --max-line-length=100 --exclude=alembic

# Format code
format:
	black app tests --line-length=100
	isort app tests

# Create database migration
migration:
	alembic revision --autogenerate -m "$(msg)"

# Apply database migrations
upgrade:
	alembic upgrade head

# Initialize database with sample data
init-db:
	python -m app.initial_data

# Docker commands
docker-build:
	docker-compose build

docker-up:
	docker-compose up -d

docker-down:
	docker-compose down

docker-logs:
	docker-compose logs -f

# Development setup
setup-dev: install init-db
	@echo "Development environment ready!"
	@echo "Run 'make run' to start the server"

# Production setup
setup-prod: install upgrade init-db
	@echo "Production environment ready!"
	@echo "Run 'make run-prod' to start the server"