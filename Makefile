# Makefile for OmniLaunch CLI
.PHONY: help install install-dev test validate clean run

help:
	@echo "OmniLaunch CLI - Makefile Commands"
	@echo ""
	@echo "  make install      - Install dependencies"
	@echo "  make install-dev  - Install development dependencies"
	@echo "  make test         - Run tests"
	@echo "  make validate     - Validate setup"
	@echo "  make test-network - Test network connections"
	@echo "  make clean        - Clean build artifacts"
	@echo "  make run          - Run the CLI"

install:
	pip install -r requirements.txt

install-dev:
	pip install -r requirements.txt
	pip install pytest pytest-cov black flake8 mypy

test:
	python -m pytest tests/ -v

validate:
	python scripts/validate_setup.py

test-network:
	python scripts/test_network_connection.py

clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info
	find . -type d -name __pycache__ -exec rm -r {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete

run:
	python main.py
