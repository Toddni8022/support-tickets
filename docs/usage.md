# Usage Guide

## Starting the Application

```bash
streamlit run streamlit_app.py
```

The application opens automatically at <http://localhost:8501>.

## Creating a Ticket

1. Scroll to the **Add a ticket** section.
2. Enter a description of the issue in the text area.
3. Select a priority level (**High**, **Medium**, or **Low**).
4. Click **Submit**.

The new ticket appears at the top of the ticket table and is immediately reflected in the statistics charts.

## Viewing and Editing Tickets

The **Existing tickets** section displays all tickets in an interactive table.

- **Edit a cell** — double-click any editable cell.
- **Change Status** — click the Status dropdown for a row.
- **Change Priority** — click the Priority dropdown for a row.
- **Sort** — click any column header to sort ascending/descending.

> The columns **ID** and **Date Submitted** are read-only.

Changes are applied in real time and the charts below update automatically.

## Statistics Dashboard

The **Statistics** section shows:

| Metric                          | Description                                          |
|---------------------------------|------------------------------------------------------|
| Number of open tickets          | Count of tickets whose Status is "Open"              |
| First response time (hours)     | Average time from submission to first response       |
| Average resolution time (hours) | Average time from submission to closure              |

Two charts are provided:

- **Ticket status per month** — grouped bar chart showing how many tickets are in each status per calendar month.
- **Current ticket priorities** — arc/pie chart of the priority distribution.

## Using the Python API Directly

```python
import pandas as pd
from support_tickets.database import generate_sample_data, create_ticket, filter_tickets

# Generate sample data
df = generate_sample_data(count=50, seed=42)

# Create a new ticket
df, ticket = create_ticket(df, issue="VPN not working", priority="High")
print(ticket.id)  # e.g. TICKET-1051

# Filter to open, high-priority tickets
urgent = filter_tickets(df, status="Open", priority="High")
print(urgent)
```
