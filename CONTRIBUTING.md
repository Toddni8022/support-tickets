# Contributing to Support Tickets

Thank you for your interest in contributing! This document outlines the process for contributing to this project.

## Getting Started

1. **Fork** the repository on GitHub.
2. **Clone** your fork locally:
   ```bash
   git clone https://github.com/<your-username>/support-tickets.git
   cd support-tickets
   ```
3. **Create a virtual environment** and install dependencies:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   make setup
   ```

## Making Changes

1. **Create a branch** from `main`:
   ```bash
   git checkout -b feature/my-feature
   ```
2. **Make your changes** following the code style below.
3. **Add or update tests** for any new functionality.
4. **Run the test suite** to make sure everything passes:
   ```bash
   make test
   ```
5. **Run the linter**:
   ```bash
   make lint
   ```

## Code Style

- This project uses [ruff](https://docs.astral.sh/ruff/) for linting and formatting.
- Line length is 100 characters.
- All public functions and classes must have docstrings.
- Type annotations are encouraged.

## Submitting a Pull Request

1. **Push** your branch to your fork.
2. Open a **Pull Request** against the `main` branch of the upstream repository.
3. Fill in the PR template describing your changes.
4. Wait for a code review and address any feedback.

## Reporting Issues

Please use the [GitHub issue tracker](https://github.com/Toddni8022/support-tickets/issues) to report bugs or suggest features. When reporting a bug, include:

- Python version (`python --version`)
- Steps to reproduce
- Expected vs actual behaviour
- Any relevant error messages or screenshots

## License

By contributing you agree that your contributions will be licensed under the [MIT License](LICENSE).
