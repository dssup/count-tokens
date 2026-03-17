# AGENTS.md - Agentic Coding Guidelines

This document provides guidelines for agents working in this repository.

## Project Overview

A CLI tool to count tokens in text for different LLM models using Hugging Face tokenizers. Single Python file: `count-tokens.py`.

## Build/Lint/Test Commands

### Installation
```bash
pip install -r requirements.txt
```

If you encounter "externally-managed-environment" error:
```bash
pip install -r requirements.txt --break-system-packages
```

### Running the Tool
```bash
# Count tokens from stdin
echo "Hello, world!" | python count-tokens.py

# Use a specific model
python count-tokens.py --model bert-base-uncased

# Read from one or more files
python count-tokens.py input.txt
python count-tokens.py file1.txt file2.txt file3.txt

# List available models
python count-tokens.py --list-models
```

### Linting
No formal linter is configured. If adding one, consider:
- `flake8` for style guide enforcement
- `ruff` for fast linting (recommended)

Run manually:
```bash
flake8 count-tokens.py
ruff check count-tokens.py
```

### Testing
No test framework is currently set up. To add tests:
```bash
pip install pytest
pytest tests/  # or pytest count-tokens.py for single file
```

Run a single test:
```bash
pytest tests/ -k test_name
# or
python -m pytest tests/test_file.py::test_function_name
```

## Code Style Guidelines

### General
- Python 3, use Python 3 syntax (type hints, f-strings)
- Keep functions small and focused
- No unnecessary comments - code should be self-documenting

### Imports
- Standard library first, then third-party
- Group: stdlib, third-party, local
- Example:
```python
import sys
import argparse
from tokenizers import Tokenizer
```

### Formatting
- Line length: 100 characters max (soft limit at 120)
- Use 4 spaces for indentation (not tabs)
- Use f-strings for string formatting
- Add spaces around operators: `a + b`, not `a+b`

### Types
- Use type hints for function arguments and return values
- Use `str`, `int`, `bool` (not `String`, `List`, etc.)
- Example:
```python
def process_text(text: str, model: str = "gpt2") -> int:
    ...
```

### Naming Conventions
- Variables/functions: `snake_case` (e.g., `token_count`, `load_tokenizer`)
- Constants: `UPPER_SNAKE_CASE` (e.g., `DEFAULT_MODEL`, `MODELS`)
- Classes: `PascalCase` (not currently used, but follow if adding)
- CLI argument names: `snake_case` with dashes (handled by argparse)

### Error Handling
- Print errors to stderr: `print(f"Error: {message}", file=sys.stderr)`
- Exit with code 1 on errors: `sys.exit(1)`
- Use specific exception types when possible (e.g., `FileNotFoundError`)
- Wrap potentially failing operations in try/except blocks
- Example:
```python
try:
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
except FileNotFoundError:
    print(f"Error: File '{filepath}' not found", file=sys.stderr)
    sys.exit(1)
```

### CLI Patterns
- Use `argparse.ArgumentParser` for CLI tools
- Use `action="store_true"` for boolean flags
- Use `type=str` for string arguments
- Set sensible defaults
- Add help text to all arguments

### File Handling
- Always specify encoding when opening files: `encoding='utf-8'`
- Use context managers (`with open(...) as f:`)

### Constants
- Define at module level in `UPPER_SNAKE_CASE`
- Group related constants (e.g., model lists)
- Keep hardcoded values as constants if used more than once

## Adding Dependencies

When adding new dependencies:
1. Add to `requirements.txt`
2. Document installation in README.md if it's a user-facing feature

## Future Considerations

If expanding this project:
- Add a `pyproject.toml` or `setup.py` for proper packaging
- Add `pytest` for testing
- Add `ruff` or `flake8` for linting
- Add type checking with `mypy`
- Consider using `click` or `typer` instead of `argparse` for more complex CLIs
