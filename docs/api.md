# API Reference

The `support_tickets` package exposes a pure-Python API that can be used independently of the Streamlit UI.

## `support_tickets.models`

### `Ticket`

```python
@dataclass
class Ticket:
    id: str
    issue: str
    status: str
    priority: str
    date_submitted: datetime.date
    assignee: Optional[str] = None
```

#### Methods

| Method | Description |
|---|---|
| `to_dict() -> dict` | Serialise to a plain dict (suitable for DataFrame construction). |
| `from_dict(data: dict) -> Ticket` | Deserialise from a plain dict. |
| `is_open() -> bool` | Return `True` when `status == "Open"`. |
| `is_closed() -> bool` | Return `True` when `status == "Closed"`. |
| `close() -> None` | Set `status = "Closed"`. |
| `assign(assignee: str) -> None` | Set the `assignee` field. |

---

## `support_tickets.database`

### `generate_sample_data`

```python
def generate_sample_data(
    count: int = 100,
    seed: int = 42,
    start_id: int = 1100,
) -> pd.DataFrame
```

Generate a reproducible DataFrame of random sample tickets.

---

### `create_ticket`

```python
def create_ticket(
    df: pd.DataFrame,
    issue: str,
    priority: str,
) -> tuple[pd.DataFrame, Ticket]
```

Append a new ticket to the DataFrame. Returns the updated DataFrame and the new `Ticket` object.

---

### `get_ticket`

```python
def get_ticket(df: pd.DataFrame, ticket_id: str) -> Ticket | None
```

Retrieve a ticket by ID, or `None` if not found.

---

### `update_ticket`

```python
def update_ticket(
    df: pd.DataFrame,
    ticket_id: str,
    **fields,
) -> pd.DataFrame
```

Update fields of an existing ticket. Accepted keyword arguments: `issue`, `status`, `priority`, `assignee`. Raises `KeyError` if the ticket is not found.

---

### `delete_ticket`

```python
def delete_ticket(df: pd.DataFrame, ticket_id: str) -> pd.DataFrame
```

Remove a ticket from the DataFrame by ID.

---

### `filter_tickets`

```python
def filter_tickets(
    df: pd.DataFrame,
    status: str | None = None,
    priority: str | None = None,
) -> pd.DataFrame
```

Return a filtered view of the ticket DataFrame.

---

### `count_by_status`

```python
def count_by_status(df: pd.DataFrame) -> dict[str, int]
```

Return a `{status: count}` mapping.

---

## `support_tickets.utils`

| Function | Signature | Description |
|---|---|---|
| `generate_ticket_id` | `(prefix: str, last_number: int) -> str` | Build a new ticket ID string. |
| `parse_ticket_number` | `(ticket_id: str) -> int` | Extract the numeric suffix from a ticket ID. |
| `format_date` | `(date_value: datetime.date) -> str` | Return ISO 8601 date string. |
| `today` | `() -> datetime.date` | Return today's date (thin wrapper, easily mocked). |
| `load_json` | `(path) -> Any` | Load a JSON file. |
| `save_json` | `(data, path, indent=2) -> None` | Serialise data to a JSON file. |
