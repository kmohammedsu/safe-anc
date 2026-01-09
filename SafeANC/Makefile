.PHONY: help install install-dev test lint format train-siren train-anc deploy-pi docker-build clean

help:
	@echo "SafeANC - Makefile Commands"
	@echo ""
	@echo "Setup & Installation:"
	@echo "  make install ........... Install production dependencies"
	@echo "  make install-dev ....... Install dev dependencies"
	@echo ""
	@echo "Testing & Quality:"
	@echo "  make test .............. Run unit tests"
	@echo "  make lint .............. Check code with flake8"
	@echo "  make format ............ Format code with black"
	@echo "  make type-check ........ Check types with mypy"
	@echo ""
	@echo "Training:"
	@echo "  make train-siren ....... Train siren detector model"
	@echo "  make train-anc ......... Train ANC engine model"
	@echo "  make train-all ......... Train both models"
	@echo ""
	@echo "Deployment:"
	@echo "  make deploy-pi ......... Deploy to Raspberry Pi"
	@echo "  make docker-build ...... Build Docker image"
	@echo "  make docker-run ........ Run Docker container"
	@echo ""
	@echo "Utilities:"
	@echo "  make clean ............ Clean up generated files"
	@echo "  make download-data .... Download training data"

# Installation
install:
	@echo "Installing production dependencies..."
	pip install --upgrade pip setuptools wheel
	pip install -r requirements.txt

install-dev:
	@echo "Installing development dependencies..."
	pip install --upgrade pip setuptools wheel
	pip install -r requirements.txt
	pip install -r requirements-dev.txt

# Testing
test:
	@echo "Running unit tests..."
	pytest tests/ -v --tb=short --cov=src --cov-report=html

test-quick:
	@echo "Running quick tests..."
	pytest tests/ -v --tb=short

test-models:
	@echo "Testing models only..."
	pytest tests/test_models.py -v

# Code Quality
lint:
	@echo "Linting code with flake8..."
	flake8 src tests --max-line-length=100 --exclude=__pycache__

format:
	@echo "Formatting code with black..."
	black src tests --line-length=100

type-check:
	@echo "Type checking with mypy..."
	mypy src --ignore-missing-imports

# Training
train-siren:
	@echo "Training siren detector model..."
	python -m src.training.train_siren

train-anc:
	@echo "Training ANC engine model..."
	python -m src.training.train_anc

train-all: train-siren train-anc
	@echo "Training complete!"

# Deployment
deploy-pi:
	@echo "Deploying to Raspberry Pi..."
	@echo "Make sure Raspberry Pi is configured and accessible"
	scp models/*.pth pi@raspberrypi.local:/home/pi/safeanc/models/
	scp src/inference/*.py pi@raspberrypi.local:/home/pi/safeanc/src/inference/

docker-build:
	@echo "Building Docker image..."
	docker build -t safeanc:latest .

docker-run:
	@echo "Running SafeANC in Docker..."
	docker run -it --rm safeanc:latest python -m src.inference

# Data
download-data:
	@echo "Downloading training data..."
	@echo "Please visit: https://data.mendeley.com/datasets/j4ydzzv4kb"
	@echo "Extract to: data/raw/"

prepare-data:
	@echo "Preparing training data..."
	python -m src.data.prepare_dataset

# Cleanup
clean:
	@echo "Cleaning up generated files..."
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".mypy_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name "*.egg-info" -exec rm -rf {} + 2>/dev/null || true
	rm -rf build dist htmlcov .coverage
	@echo "Cleanup complete!"

# Development
notebook:
	@echo "Starting Jupyter notebook..."
	jupyter notebook

shell:
	@echo "Starting Python shell with imports..."
	python -c "import torch; from src.models import SirenDetector, ANCEngine; print('SafeANC imported successfully!')"

# Info
info:
	@echo "SafeANC Project Information"
	@echo ""
	@echo "Python version:"
	@python --version
	@echo ""
	@echo "PyTorch version:"
	@python -c "import torch; print(torch.__version__)"
	@echo ""
	@echo "Project structure:"
	@find src -type f -name "*.py" | wc -l
	@echo "Python files"
	@wc -l src/**/*.py | tail -1
	@echo "lines of code"

.DEFAULT_GOAL := help
