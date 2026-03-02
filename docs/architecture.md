# System Architecture

## Overview

The Support Ticket System is a single-page web application built with **Streamlit**. It follows a layered architecture that separates concerns into distinct modules while remaining lightweight enough to run without a dedicated backend server.

```
┌──────────────────────────────────────────────────┐
│                 Streamlit Browser UI              │
└──────────────────────────────────────────────────┘
                          │
                          ▼
┌──────────────────────────────────────────────────┐
│             streamlit_app.py  (entry point)       │
│    calls support_tickets.app.main()               │
└──────────────────────────────────────────────────┘
                          │
          ┌───────────────┼───────────────┐
          ▼               ▼               ▼
┌─────────────┐  ┌──────────────┐  ┌──────────────┐
│  routes.py  │  │  database.py │  │   config.py  │
│  (UI comps) │  │  (CRUD ops)  │  │   (settings) │
└─────────────┘  └──────────────┘  └──────────────┘
          │               │
          ▼               ▼
┌─────────────────────────────────────────────────┐
│                   models.py                      │
│               (Ticket dataclass)                 │
└─────────────────────────────────────────────────┘
          │
          ▼
┌─────────────────────────────────────────────────┐
│                    utils.py                      │
│       (ID generation, date helpers, JSON I/O)    │
└─────────────────────────────────────────────────┘
```

## Module Responsibilities

| Module       | Responsibility                                                        |
|--------------|-----------------------------------------------------------------------|
| `app.py`     | Application entry point — assembles the Streamlit page               |
| `routes.py`  | Streamlit UI components (form, table, statistics)                     |
| `database.py`| CRUD operations on the in-memory DataFrame                            |
| `models.py`  | `Ticket` dataclass — data validation and conversion                   |
| `config.py`  | Central configuration (statuses, priorities, environment variables)   |
| `utils.py`   | Reusable helpers for ID generation, date formatting, and JSON I/O     |

## State Management

Streamlit re-renders the entire page on every user interaction. The ticket DataFrame is stored in `st.session_state.df` to persist it across re-runs within the same browser session.

```
User action → Streamlit re-run → read st.session_state.df → render UI → write back edits
```

## Technology Stack

| Layer          | Technology           |
|----------------|----------------------|
| Web framework  | Streamlit            |
| Data layer     | pandas DataFrame     |
| Charts         | Altair               |
| Numerical ops  | NumPy                |
| Language       | Python 3.9+          |
| Containerisation| Docker / Compose    |
| Testing        | pytest               |
| Linting        | ruff                 |

## Deployment

The application can be deployed in two ways:

1. **Streamlit Community Cloud** — Connect the GitHub repository; Streamlit will automatically detect `streamlit_app.py` and deploy it.
2. **Docker** — Build and run via `docker-compose up --build`. The app is exposed on port `8501`.
