# Setup & Installation

## Prerequisites

- Python 3.9 or higher
- pip (bundled with Python)
- [Optional] Docker and Docker Compose (for containerised deployment)

## Local Development

### 1. Clone the Repository

```bash
git clone https://github.com/Toddni8022/support-tickets.git
cd support-tickets
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install the Package in Editable Mode

```bash
pip install -e .
```

### 5. Configure the Application (optional)

Copy the example environment file and edit as needed:

```bash
cp .env.example .env
```

See [Configuration](../README.md#configuration) for available variables.

## Running with Docker

```bash
docker-compose up --build
```

The app is then accessible at <http://localhost:8501>.

## Running the Test Suite

```bash
pytest
```

Or use the Makefile:

```bash
make test
```

## Linting & Type Checking

```bash
make lint
```
