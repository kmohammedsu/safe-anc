# Contributing to SafeANC

Thank you for your interest in contributing to SafeANC!

## Development Setup

1. Fork the repository
2. Clone your fork:
```bash
git clone <your-fork-url>
cd SafeANC
```

3. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

4. Install development dependencies:
```bash
pip install -r requirements-dev.txt
```

## Code Style

- Follow PEP 8 style guide
- Use type hints where possible
- Write docstrings for all functions and classes
- Maximum line length: 100 characters

## Testing

- Write unit tests for new features
- Run tests before committing:
```bash
pytest tests/
```

- Aim for >80% code coverage

## Git Workflow

1. Create a feature branch:
```bash
git checkout -b feature/your-feature-name
```

2. Make your changes
3. Commit with descriptive messages:
```bash
git commit -m "Add feature: description"
```

4. Push to your fork:
```bash
git push origin feature/your-feature-name
```

5. Create a Pull Request

## Pull Request Guidelines

- Provide clear description of changes
- Reference related issues
- Include tests for new features
- Update documentation if needed
- Ensure all tests pass

## Code Review

- All PRs require at least one approval
- Address review comments promptly
- Keep PRs focused and reasonably sized

## Questions?

Open an issue for questions or discussions.




