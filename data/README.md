# Data Directory

This directory contains sample data files used for testing and demonstration of the Support Ticket System.

## Files

### `sample_tickets.json`

A JSON array of sample support tickets. Each ticket object contains the following fields:

| Field            | Type              | Description                                      |
|------------------|-------------------|--------------------------------------------------|
| `ID`             | string            | Unique ticket identifier (e.g. `"TICKET-1001"`)  |
| `Issue`          | string            | Human-readable description of the issue           |
| `Status`         | string (enum)     | `"Open"`, `"In Progress"`, or `"Closed"`         |
| `Priority`       | string (enum)     | `"High"`, `"Medium"`, or `"Low"`                 |
| `Date Submitted` | string (ISO 8601) | Date the ticket was created, `"YYYY-MM-DD"`      |
| `Assignee`       | string \| null    | Email of the assigned technician, or `null`      |

### Example

```json
{
  "ID": "TICKET-1001",
  "Issue": "Network connectivity issues in the office",
  "Status": "Open",
  "Priority": "High",
  "Date Submitted": "2023-06-05",
  "Assignee": null
}
```

## Loading Sample Data

```python
from support_tickets.utils import load_json
import pandas as pd

tickets = load_json("data/sample_tickets.json")
df = pd.DataFrame(tickets)
```
