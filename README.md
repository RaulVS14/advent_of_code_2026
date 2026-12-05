# Advent of Code 2026

My solutions to [Advent of Code 2026](https://adventofcode.com/2026), implemented in Python.

The project focuses on solving the daily puzzles while practicing problem-solving, algorithms, data structures, and writing clean, maintainable Python code.

Project started: 5. December 2026 03:49

## Tech Stack

- **Python 3.14+**
- **uv** – dependency and environment management
- **pytest** – automated testing
- **pytest-cov** – test coverage
- **Ruff** – linting and formatting
- **mypy** – static type checking
- **pre-commit** – automated code quality checks

## Project Structure

```text
.
├── src/                  # Puzzle solutions and utilities
├── tests/                # Automated tests
├── .editorconfig         # Editor configuration
├── .pre-commit-config.yaml
├── pyproject.toml        # Project and tool configuration
├── uv.lock               # Locked dependencies
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.14 or newer
- [uv](https://docs.astral.sh/uv/)

### Installation

Clone the repository:

```bash
git clone https://github.com/RaulVS14/advent_of_code_2026.git
cd advent_of_code_2026
```

Install project dependencies:

```bash
uv sync
```

### Running Solutions

Run an individual solution using:

```bash
uv run python path/to/solution.py
```

Replace the path with the solution you want to execute.

## Development

### Running Tests

Run the test suite:

```bash
uv run pytest
```

Test coverage is measured using pytest-cov, with an 80% minimum coverage requirement.

### Code Quality

Run Ruff linting:

```bash
uv run ruff check .
```

Format code:

```bash
uv run ruff format .
```

Run static type checking:

```bash
uv run mypy src
```

### Pre-commit Hooks

Install the Git hooks:

```bash
uv run pre-commit install
```

Run all checks manually:

```bash
uv run pre-commit run --all-files
```

Pre-commit runs the following checks:

- Trailing whitespace and file formatting
- YAML, TOML and JSON validation
- Ruff linting and formatting
- Mypy static type checking
- Pytest with coverage reporting
