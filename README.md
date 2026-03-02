# 🎫 Support Tickets

[![CI](https://github.com/Toddni8022/support-tickets/actions/workflows/ci.yml/badge.svg)](https://github.com/Toddni8022/support-tickets/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

An IT support ticket management system built with **Streamlit**. Create, track, update, and visualise support tickets from a clean, interactive dashboard — no backend server required.

**Live Demo:** [support-tickets-template.streamlit.app](https://support-tickets-template.streamlit.app/)

---

## Features

- 🎟️ **Create tickets** — submit new issues with priority levels
- ✏️ **Edit tickets** — inline editing of status, priority, and assignee
- 📊 **Visualise** — charts showing ticket status by month and priority distribution
- 📈 **Metrics** — open ticket count, response time, and resolution time at a glance
- 🔍 **Filter** — programmatic filtering by status and priority via the Python API
- 🐳 **Docker** — one-command containerised deployment
- ✅ **Tested** — 42 unit tests with pytest

---

## Project Structure

```
support-tickets/
├── src/
│   └── support_tickets/
│       ├── __init__.py       # Public package API
│       ├── app.py            # Streamlit application entry point
│       ├── config.py         # Configuration and constants
│       ├── database.py       # CRUD operations (DataFrame-backed)
│       ├── models.py         # Ticket dataclass
│       ├── routes.py         # Streamlit UI components
│       └── utils.py          # Utility helpers
├── tests/
│   ├── conftest.py           # Shared fixtures
│   ├── test_models.py
│   ├── test_database.py
│   └── test_routes.py
├── data/
│   ├── sample_tickets.json   # Sample data for testing/demo
│   └── README.md             # Data format documentation
├── docs/
│   ├── setup.md              # Installation guide
│   ├── usage.md              # Usage guide
│   ├── api.md                # API reference
│   ├── database.md           # Database schema
│   └── architecture.md       # System architecture
├── .github/workflows/ci.yml  # CI pipeline
├── streamlit_app.py          # Streamlit entry point
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
├── requirements.txt
└── Makefile
```

---

## Prerequisites

- Python 3.9 or higher
- pip

---

## Installation

```bash
git clone https://github.com/Toddni8022/support-tickets.git
cd support-tickets
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install -e .
```

---

## Quick Start

```bash
streamlit run streamlit_app.py
```

Open <http://localhost:8501> in your browser.

---

## Usage Examples

### Streamlit Dashboard

1. **Add a ticket** — fill in the issue description and priority, then click *Submit*.
2. **Edit a ticket** — double-click any cell in the table to edit it inline.
3. **View statistics** — scroll down to see the metrics and charts update in real time.

### Python API

```python
from support_tickets.database import generate_sample_data, create_ticket, filter_tickets

# Generate 50 sample tickets
df = generate_sample_data(count=50, seed=42)

# Create a new ticket
df, ticket = create_ticket(df, issue="VPN not working", priority="High")
print(ticket.id)  # TICKET-1051

# Filter to open, high-priority tickets
urgent = filter_tickets(df, status="Open", priority="High")
```

---

## API Endpoints

See [docs/api.md](docs/api.md) for the full Python API reference.

---

## Database Schema

See [docs/database.md](docs/database.md) for the full schema documentation.

| Column           | Type        | Description                          |
|------------------|-------------|--------------------------------------|
| `ID`             | str         | Unique ticket ID (e.g. `TICKET-1001`)|
| `Issue`          | str         | Issue description                    |
| `Status`         | str (enum)  | `Open`, `In Progress`, `Closed`      |
| `Priority`       | str (enum)  | `High`, `Medium`, `Low`              |
| `Date Submitted` | date        | Date the ticket was created          |
| `Assignee`       | str \| None | Assigned technician (optional)       |

---

## Configuration

Copy `.env.example` to `.env` and edit as needed:

```bash
cp .env.example .env
```

| Variable              | Default          | Description                      |
|-----------------------|------------------|----------------------------------|
| `APP_TITLE`           | `Support Tickets`| Application title                |
| `SAMPLE_TICKET_COUNT` | `100`            | Number of sample tickets to seed |
| `RANDOM_SEED`         | `42`             | Random seed for reproducibility  |

---

## Docker

```bash
# Build and start
docker-compose up --build

# Stop
docker-compose down
```

App is accessible at <http://localhost:8501>.

---

## Running Tests

```bash
make test
# or
pytest --cov=src/support_tickets tests/
```

---

## Linting

```bash
make lint
```

---

## Roadmap

- [ ] Persistent storage (SQLite / PostgreSQL)
- [ ] User authentication
- [ ] Email notifications on ticket creation / update
- [ ] CSV / JSON export
- [ ] REST API layer (FastAPI)
- [ ] Advanced search and filtering in the UI

---

## Contributing

Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details on the development workflow and code style.

---

## License

This project is licensed under the [MIT License](LICENSE).

