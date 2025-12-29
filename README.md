# My Project

A Python project built with uv.

## Getting Started

### Prerequisites
- Python 3.10+
- uv

### Installation

Install dependencies using uv:

```bash
uv sync
```

### Development

Run tests:
```bash
uv run pytest
```

Format code:
```bash
uv run black src tests
```

Lint code:
```bash
uv run ruff check src tests
```

Type checking:
```bash
uv run mypy src
```

## Project Structure

```
.
├── src/
│   └── my_project/
│       └── __init__.py
├── tests/
│   └── __init__.py
├── pyproject.toml
├── README.md
└── .gitignore
```
