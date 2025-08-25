.PHONY: help install test run clean db-start db-stop

help: ## Show this help message
	@echo "PDF Knowledge Assistant - Available Commands:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

install: ## Install Python dependencies
	pip install -r requirements.txt

test: ## Run basic tests
	python test_basic.py

run: ## Run the PDF assistant
	python pdf_assistant.py

run-new: ## Run with new conversation
	python pdf_assistant.py --new

db-start: ## Start PostgreSQL database with Docker
	docker-compose up -d postgres

db-stop: ## Stop PostgreSQL database
	docker-compose down

clean: ## Clean up Python cache files
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type f -name "*.pyd" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	find . -type d -name "build" -exec rm -rf {} +
	find . -type d -name "dist" -exec rm -rf {} +
