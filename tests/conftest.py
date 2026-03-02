"""Shared pytest fixtures for the Support Ticket test suite."""

from __future__ import annotations

import datetime

import pandas as pd
import pytest

from support_tickets.models import Ticket


@pytest.fixture()
def sample_ticket() -> Ticket:
    """Return a simple open ticket for use in tests."""
    return Ticket(
        id="TICKET-1001",
        issue="Test issue",
        status="Open",
        priority="High",
        date_submitted=datetime.date(2024, 1, 15),
    )


@pytest.fixture()
def sample_df() -> pd.DataFrame:
    """Return a small DataFrame of three tickets for use in tests."""
    return pd.DataFrame(
        [
            {
                "ID": "TICKET-1003",
                "Issue": "Network down",
                "Status": "Open",
                "Priority": "High",
                "Date Submitted": datetime.date(2024, 1, 1),
                "Assignee": None,
            },
            {
                "ID": "TICKET-1002",
                "Issue": "Printer issue",
                "Status": "In Progress",
                "Priority": "Medium",
                "Date Submitted": datetime.date(2024, 1, 2),
                "Assignee": "alice",
            },
            {
                "ID": "TICKET-1001",
                "Issue": "Login failure",
                "Status": "Closed",
                "Priority": "Low",
                "Date Submitted": datetime.date(2024, 1, 3),
                "Assignee": None,
            },
        ]
    )
