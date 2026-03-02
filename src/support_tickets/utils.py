"""Utility functions for the Support Ticket System."""

from __future__ import annotations

import datetime
import json
import os
from pathlib import Path
from typing import Any


def generate_ticket_id(prefix: str, last_number: int) -> str:
    """Return a new ticket ID string based on the last used number.

    Parameters
    ----------
    prefix:
        The text prefix for the ticket ID (e.g. ``"TICKET"``).
    last_number:
        The highest ticket number currently in use.

    Returns
    -------
    str
        A new ticket ID such as ``"TICKET-1101"``.
    """
    return f"{prefix}-{last_number + 1}"


def parse_ticket_number(ticket_id: str) -> int:
    """Extract the numeric part from a ticket ID string.

    Parameters
    ----------
    ticket_id:
        A ticket ID such as ``"TICKET-1101"``.

    Returns
    -------
    int
        The numeric portion of the ID.

    Raises
    ------
    ValueError
        If the ticket ID does not contain a ``"-"`` separator.
    """
    parts = ticket_id.split("-")
    if len(parts) < 2:
        raise ValueError(f"Invalid ticket ID format: {ticket_id!r}")
    return int(parts[-1])


def format_date(date_value: datetime.date) -> str:
    """Return an ISO-formatted date string (``YYYY-MM-DD``).

    Parameters
    ----------
    date_value:
        Any :class:`datetime.date` object.

    Returns
    -------
    str
        The date formatted as ``YYYY-MM-DD``.
    """
    return date_value.isoformat()


def today() -> datetime.date:
    """Return today's date.

    Thin wrapper kept for easier mocking in tests.
    """
    return datetime.date.today()


def load_json(path: str | os.PathLike) -> Any:
    """Load and return the contents of a JSON file.

    Parameters
    ----------
    path:
        Path to the JSON file.

    Returns
    -------
    Any
        The parsed JSON value.

    Raises
    ------
    FileNotFoundError
        If the file does not exist.
    """
    file_path = Path(path)
    with file_path.open(encoding="utf-8") as fh:
        return json.load(fh)


def save_json(data: Any, path: str | os.PathLike, indent: int = 2) -> None:
    """Serialise *data* to a JSON file.

    Parameters
    ----------
    data:
        JSON-serialisable object to write.
    path:
        Destination file path.
    indent:
        Number of spaces used for indentation.
    """
    file_path = Path(path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    with file_path.open("w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=indent, default=str)
