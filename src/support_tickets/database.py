"""Database layer — in-memory DataFrame-backed CRUD for tickets."""

from __future__ import annotations

import datetime
import random

import numpy as np
import pandas as pd

from support_tickets.config import (
    RANDOM_SEED,
    SAMPLE_ISSUE_DESCRIPTIONS,
    SAMPLE_TICKET_COUNT,
    TICKET_ID_PREFIX,
    TICKET_ID_START,
    TICKET_PRIORITIES,
    TICKET_STATUSES,
)
from support_tickets.models import Ticket
from support_tickets.utils import generate_ticket_id, parse_ticket_number, today


# Column names used in the DataFrame.
_COLUMNS = ["ID", "Issue", "Status", "Priority", "Date Submitted", "Assignee"]


def _seed_random(seed: int) -> None:
    """Seed both :mod:`numpy` and stdlib :mod:`random`."""
    np.random.seed(seed)
    random.seed(seed)


def generate_sample_data(
    count: int = SAMPLE_TICKET_COUNT,
    seed: int = RANDOM_SEED,
    start_id: int = TICKET_ID_START,
) -> pd.DataFrame:
    """Create a DataFrame of randomly generated sample tickets.

    Parameters
    ----------
    count:
        Number of rows to generate.
    seed:
        Random seed for reproducibility.
    start_id:
        The largest ticket number in the generated set.

    Returns
    -------
    pd.DataFrame
        A DataFrame with columns matching :data:`_COLUMNS`.
    """
    _seed_random(seed)

    data: dict = {
        "ID": [f"{TICKET_ID_PREFIX}-{i}" for i in range(start_id, start_id - count, -1)],
        "Issue": np.random.choice(SAMPLE_ISSUE_DESCRIPTIONS, size=count),
        "Status": np.random.choice(TICKET_STATUSES, size=count),
        "Priority": np.random.choice(TICKET_PRIORITIES, size=count),
        "Date Submitted": [
            datetime.date(2023, 6, 1) + datetime.timedelta(days=random.randint(0, 182))
            for _ in range(count)
        ],
        "Assignee": [None] * count,
    }
    return pd.DataFrame(data)


# ── CRUD helpers ──────────────────────────────────────────────────────────────


def create_ticket(df: pd.DataFrame, issue: str, priority: str) -> tuple[pd.DataFrame, Ticket]:
    """Append a new ticket to *df* and return the updated DataFrame and new Ticket.

    Parameters
    ----------
    df:
        Existing tickets DataFrame.
    issue:
        Description of the issue.
    priority:
        Priority level (``"High"``, ``"Medium"``, or ``"Low"``).

    Returns
    -------
    tuple[pd.DataFrame, Ticket]
        The updated DataFrame and the newly created :class:`~support_tickets.models.Ticket`.
    """
    if df.empty:
        last_number = TICKET_ID_START
    else:
        last_number = max(parse_ticket_number(tid) for tid in df["ID"])

    ticket = Ticket(
        id=generate_ticket_id(TICKET_ID_PREFIX, last_number),
        issue=issue,
        status="Open",
        priority=priority,
        date_submitted=today(),
    )
    new_row = pd.DataFrame([ticket.to_dict()])
    updated_df = pd.concat([new_row, df], axis=0, ignore_index=True)
    return updated_df, ticket


def get_ticket(df: pd.DataFrame, ticket_id: str) -> Ticket | None:
    """Return the :class:`~support_tickets.models.Ticket` for *ticket_id*, or ``None``.

    Parameters
    ----------
    df:
        Tickets DataFrame to search.
    ticket_id:
        The ID string to look up.

    Returns
    -------
    Ticket | None
        The matching ticket, or ``None`` if not found.
    """
    matches = df[df["ID"] == ticket_id]
    if matches.empty:
        return None
    return Ticket.from_dict(matches.iloc[0].to_dict())


def update_ticket(
    df: pd.DataFrame,
    ticket_id: str,
    **fields,
) -> pd.DataFrame:
    """Update fields of an existing ticket identified by *ticket_id*.

    Parameters
    ----------
    df:
        Tickets DataFrame.
    ticket_id:
        The ticket to update.
    **fields:
        Keyword arguments mapping column names to new values.  Accepted keys
        are ``"issue"``, ``"status"``, ``"priority"``, and ``"assignee"``.

    Returns
    -------
    pd.DataFrame
        The updated DataFrame.

    Raises
    ------
    KeyError
        If *ticket_id* is not found in *df*.
    """
    column_map = {
        "issue": "Issue",
        "status": "Status",
        "priority": "Priority",
        "assignee": "Assignee",
    }
    mask = df["ID"] == ticket_id
    if not mask.any():
        raise KeyError(f"Ticket {ticket_id!r} not found.")
    for key, value in fields.items():
        col = column_map.get(key, key)
        df = df.copy()
        df.loc[mask, col] = value
    return df


def delete_ticket(df: pd.DataFrame, ticket_id: str) -> pd.DataFrame:
    """Remove the ticket with *ticket_id* from *df*.

    Parameters
    ----------
    df:
        Tickets DataFrame.
    ticket_id:
        The ID of the ticket to remove.

    Returns
    -------
    pd.DataFrame
        The DataFrame without the removed ticket.
    """
    return df[df["ID"] != ticket_id].reset_index(drop=True)


def filter_tickets(
    df: pd.DataFrame,
    status: str | None = None,
    priority: str | None = None,
) -> pd.DataFrame:
    """Return a filtered view of *df*.

    Parameters
    ----------
    df:
        Tickets DataFrame.
    status:
        If provided, keep only rows with this status.
    priority:
        If provided, keep only rows with this priority.

    Returns
    -------
    pd.DataFrame
        Filtered DataFrame.
    """
    result = df
    if status is not None:
        result = result[result["Status"] == status]
    if priority is not None:
        result = result[result["Priority"] == priority]
    return result


def count_by_status(df: pd.DataFrame) -> dict[str, int]:
    """Return a mapping of status → ticket count.

    Parameters
    ----------
    df:
        Tickets DataFrame.

    Returns
    -------
    dict[str, int]
        Counts for each status value present in *df*.
    """
    return df.groupby("Status").size().to_dict()
