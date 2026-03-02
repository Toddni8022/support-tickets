# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] — 2024-01-01

### Added

- `src/support_tickets/` package with proper module separation:
  - `config.py` — centralised configuration and constants
  - `models.py` — `Ticket` dataclass with validation helpers
  - `database.py` — CRUD operations (`create_ticket`, `get_ticket`, `update_ticket`, `delete_ticket`, `filter_tickets`, `count_by_status`)
  - `routes.py` — Streamlit UI components (`render_add_ticket_form`, `render_ticket_table`, `render_statistics`)
  - `app.py` — application entry point (`main()`)
  - `utils.py` — utility helpers (ID generation, date formatting, JSON I/O)
- `tests/` directory with 42 unit tests covering models, database, and routes
- `data/sample_tickets.json` — 10 representative sample tickets
- `data/README.md` — data format documentation
- `docs/` directory with full documentation:
  - `setup.md`, `usage.md`, `api.md`, `database.md`, `architecture.md`
- `pyproject.toml` with project metadata and tool configuration
- `setup.py` for editable installs
- `pytest.ini` and `.coveragerc` for test configuration
- `Makefile` with `setup`, `test`, `lint`, `run`, `docker-build`, `docker-up`, `clean` targets
- `Dockerfile` and `docker-compose.yml` for containerised deployment
- `.env.example` — environment variable reference
- `.dockerignore` — Docker build exclusions
- `.editorconfig` — editor settings
- `requirements.txt` — pinned dependencies
- `.github/workflows/ci.yml` — CI pipeline (lint + test on Python 3.9–3.12)
- `CONTRIBUTING.md` — contribution guidelines
- Updated `LICENSE` to MIT
- Enhanced `README.md` with badges, features, quick start, and project structure

### Changed

- `streamlit_app.py` refactored to delegate to `support_tickets.app.main()`
- `requirements.txt` updated with pinned version ranges for all dependencies
