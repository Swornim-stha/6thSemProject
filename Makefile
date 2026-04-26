.PHONY: help setup install dev backend frontend clean

help:
	@echo "=================================="
	@echo "Book Recommender - Available Commands"
	@echo "=================================="
	@echo "make setup       - Initial project setup (create venv, install deps)"
	@echo "make dev         - Start both backend and frontend"
	@echo "make backend     - Start only backend"
	@echo "make frontend    - Start only frontend"
	@echo "make install     - Install backend dependencies"
	@echo "make clean       - Clean up cache and build files"
	@echo ""

setup:
	@echo "Setting up project..."
	cd backend && python3 -m venv venv && . venv/bin/activate && pip install -r requirements.txt
	cd frontend && npm install
	@echo "Setup complete!"

install:
	@echo "Installing dependencies..."
	cd backend && . venv/bin/activate && pip install -r requirements.txt
	cd frontend && npm install

dev:
	@echo "Starting development servers..."
	./start-dev.sh

backend:
	@echo "Starting backend only..."
	cd backend && . venv/bin/activate && python app.py

frontend:
	@echo "Starting frontend only..."
	cd frontend && npm run dev

clean:
	@echo "Cleaning up..."
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -name ".DS_Store" -delete
	cd frontend && rm -rf node_modules dist build .next out
	@echo "Clean complete!"

.DEFAULT_GOAL := help
