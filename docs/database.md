# Database Schema

The Support Ticket System uses an **in-memory pandas DataFrame** as its primary data store during a Streamlit session. Data is not persisted between restarts by default (see [Roadmap](../README.md#roadmap) for planned persistence support).

## Ticket Record

| Column           | Pandas dtype  | Allowed Values                          | Notes                           |
|------------------|---------------|-----------------------------------------|---------------------------------|
| `ID`             | `object` (str)| `TICKET-{n}` where n ≥ 1               | Auto-generated; read-only       |
| `Issue`          | `object` (str)| Any non-empty string                    | Free-text issue description     |
| `Status`         | `object` (str)| `Open`, `In Progress`, `Closed`         | Editable via the UI             |
| `Priority`       | `object` (str)| `High`, `Medium`, `Low`                 | Editable via the UI             |
| `Date Submitted` | `object` (date)| ISO 8601 date (`YYYY-MM-DD`)            | Set at creation; read-only      |
| `Assignee`       | `object` (str \| None) | Email address or `null`        | Optional; `None` by default     |

## Ticket ID Format

Ticket IDs follow the pattern `TICKET-{n}` where `n` is a positive integer.

- The first generated ticket is `TICKET-1101` (matching the bundled sample data).
- Each subsequent ticket increments `n` by 1.

## Sample Data

On first load the application calls `generate_sample_data()` to populate the session with 100 randomly generated tickets spanning ticket IDs `TICKET-1001` through `TICKET-1100`.

The `data/sample_tickets.json` file contains a small representative subset of 10 tickets that can be loaded for testing or demonstrations.

## Data Flow

```
generate_sample_data()
        │
        ▼
 st.session_state.df  ◄──── create_ticket() / update_ticket() / delete_ticket()
        │
        ▼
   Streamlit UI (render_ticket_table, render_statistics)
```
