.PHONY: help install dev build start stop clean test lint format

help:
	@echo "NutriPlan Agent - Make Commands"
	@echo "================================"
	@echo "install     - Install all dependencies"
	@echo "dev         - Run development servers"
	@echo "build       - Build Docker containers"
	@echo "start       - Start all services with Docker Compose"
	@echo "stop        - Stop all services"
	@echo "clean       - Clean up containers and volumes"
	@echo "test        - Run tests"
	@echo "lint        - Run linters"
	@echo "format      - Format code"

install:
	@echo "Installing backend dependencies..."
	pip install -e ".[dev]"
	@echo "Installing frontend dependencies..."
	cd frontend && npm install

dev:
	@echo "Starting development servers..."
	@echo "Backend will run on http://localhost:8000"
	@echo "Frontend will run on http://localhost:3000"
	make -j 2 dev-backend dev-frontend

dev-backend:
	cd backend && uvicorn src.main:app --reload --host 0.0.0.0 --port 8000

dev-frontend:
	cd frontend && npm run dev

build:
	@echo "Building Docker containers..."
	docker-compose build

start:
	@echo "Starting all services..."
	docker-compose up -d
	@echo "Services started!"
	@echo "Backend: http://localhost:8000"
	@echo "Frontend: http://localhost:3000"
	@echo "API Docs: http://localhost:8000/docs"

stop:
	@echo "Stopping all services..."
	docker-compose down

clean:
	@echo "Cleaning up..."
	docker-compose down -v
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type d -name .pytest_cache -exec rm -rf {} +
	find . -type d -name node_modules -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

test:
	@echo "Running tests..."
	pytest

lint:
	@echo "Running linters..."
	ruff check backend/
	cd frontend && npm run lint

format:
	@echo "Formatting code..."
	black backend/
	ruff check --fix backend/
	cd frontend && npm run format
