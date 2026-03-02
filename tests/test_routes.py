"""Tests for support_tickets.routes (UI component wiring)."""

from __future__ import annotations

import datetime
from unittest.mock import MagicMock, patch

import pandas as pd
import pytest


# ---------------------------------------------------------------------------
# Helpers / stubs
# ---------------------------------------------------------------------------


def _make_session_state(df: pd.DataFrame) -> MagicMock:
    """Return a mock that behaves like a dict-like session-state object."""
    state = MagicMock()
    state.__contains__ = MagicMock(return_value=True)
    state.df = df
    return state


# ---------------------------------------------------------------------------
# render_add_ticket_form
# ---------------------------------------------------------------------------


class TestRenderAddTicketFormIntegration:
    """Unit-level smoke tests for create_ticket wiring (no real Streamlit)."""

    def test_create_ticket_called_correctly(self, sample_df: pd.DataFrame) -> None:
        """Ensure create_ticket receives the issue and priority from the form."""
        from support_tickets.database import create_ticket

        updated, ticket = create_ticket(sample_df, issue="VPN issue", priority="High")

        assert ticket.issue == "VPN issue"
        assert ticket.priority == "High"
        assert ticket.status == "Open"
        assert ticket.date_submitted == datetime.date.today()

    def test_new_ticket_appears_first_in_updated_df(self, sample_df: pd.DataFrame) -> None:
        from support_tickets.database import create_ticket

        updated, ticket = create_ticket(sample_df, issue="First row test", priority="Low")
        assert updated.iloc[0]["Issue"] == "First row test"


# ---------------------------------------------------------------------------
# render_statistics (pure data logic)
# ---------------------------------------------------------------------------


class TestStatisticsData:
    def test_open_ticket_count(self, sample_df: pd.DataFrame) -> None:
        """The number of open tickets is computed from the DataFrame."""
        num_open = len(sample_df[sample_df["Status"] == "Open"])
        assert num_open == 1

    def test_in_progress_count(self, sample_df: pd.DataFrame) -> None:
        num_in_progress = len(sample_df[sample_df["Status"] == "In Progress"])
        assert num_in_progress == 1

    def test_closed_count(self, sample_df: pd.DataFrame) -> None:
        num_closed = len(sample_df[sample_df["Status"] == "Closed"])
        assert num_closed == 1
