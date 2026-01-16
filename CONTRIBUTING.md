# Contributing to OmniLaunch CLI

Thank you for your interest in contributing to OmniLaunch CLI! This document provides guidelines and instructions for contributing.

## Getting Started

1. **Fork the repository**
2. **Clone your fork**
   ```bash
   git clone https://github.com/yourusername/omnilaunch-cli.git
   cd omnilaunch-cli
   ```

3. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

## Development Guidelines

### Code Style

- Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/) style guidelines
- Use type hints for function parameters and return types
- Maximum line length: 100 characters
- Use meaningful variable and function names

### Documentation

- Add docstrings to all functions and classes
- Update README.md if adding new features
- Include examples for new functionality

### Testing

- Test your changes thoroughly
- Test on testnets before mainnet
- Include edge cases in testing

### Commit Messages

Use clear, descriptive commit messages:

```
feat: Add support for Base network
fix: Fix gas estimation for EIP-1559 chains
docs: Update README with new network information
refactor: Simplify contract compilation logic
```

## Pull Request Process

1. **Update documentation** if needed
2. **Test your changes** on testnets
3. **Ensure code passes linting** (no linter errors)
4. **Create a pull request** with a clear description
5. **Respond to feedback** promptly

## Adding New Networks

To add support for a new EVM network:

1. Add network preset to `NETWORK_PRESETS` in `main.py`
2. Add explorer API class in `utils/api_connectors.py` if needed
3. Update README.md with network information
4. Test deployment on the new network

## Adding New Features

1. Create an issue first to discuss the feature
2. Get approval before starting implementation
3. Follow existing code patterns
4. Add comprehensive error handling
5. Update documentation

## Reporting Bugs

When reporting bugs, please include:

- Python version
- Operating system
- Steps to reproduce
- Expected behavior
- Actual behavior
- Error messages (if any)
- Relevant logs

## Questions?

Feel free to open an issue for questions or discussions!

Thank you for contributing! 🚀
