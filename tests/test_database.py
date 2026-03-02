"""Tests for support_tickets.database."""

from __future__ import annotations

import datetime

import pandas as pd
import pytest

from support_tickets.database import (
    count_by_status,
    create_ticket,
    delete_ticket,
    filter_tickets,
    generate_sample_data,
    get_ticket,
    update_ticket,
)


class TestGenerateSampleData:
    def test_returns_dataframe(self) -> None:
        df = generate_sample_data(count=10, seed=0)
        assert isinstance(df, pd.DataFrame)

    def test_correct_row_count(self) -> None:
        df = generate_sample_data(count=25, seed=0)
        assert len(df) == 25

    def test_expected_columns(self) -> None:
        df = generate_sample_data(count=5, seed=0)
        for col in ("ID", "Issue", "Status", "Priority", "Date Submitted"):
            assert col in df.columns

    def test_ids_are_unique(self) -> None:
        df = generate_sample_data(count=10, seed=0)
        assert df["ID"].nunique() == 10

    def test_reproducible_with_same_seed(self) -> None:
        df1 = generate_sample_data(count=10, seed=99)
        df2 = generate_sample_data(count=10, seed=99)
        pd.testing.assert_frame_equal(df1, df2)

    def test_different_seeds_differ(self) -> None:
        df1 = generate_sample_data(count=10, seed=1)
        df2 = generate_sample_data(count=10, seed=2)
        assert not df1["Status"].equals(df2["Status"]) or not df1["Priority"].equals(
            df2["Priority"]
        )


class TestCreateTicket:
    def test_creates_new_ticket(self, sample_df: pd.DataFrame) -> None:
        updated_df, ticket = create_ticket(sample_df, issue="Disk full", priority="High")
        assert ticket.issue == "Disk full"
        assert ticket.priority == "High"
        assert ticket.status == "Open"

    def test_ticket_prepended(self, sample_df: pd.DataFrame) -> None:
        original_len = len(sample_df)
        updated_df, _ = create_ticket(sample_df, issue="New issue", priority="Low")
        assert len(updated_df) == original_len + 1
        assert updated_df.iloc[0]["Issue"] == "New issue"

    def test_new_ticket_id_is_highest(self, sample_df: pd.DataFrame) -> None:
        _, ticket = create_ticket(sample_df, issue="Any", priority="Medium")
        numbers = [int(tid.split("-")[1]) for tid in sample_df["ID"]]
        assert int(ticket.id.split("-")[1]) == max(numbers) + 1

    def test_create_on_empty_df(self) -> None:
        empty_df = pd.DataFrame(
            columns=["ID", "Issue", "Status", "Priority", "Date Submitted", "Assignee"]
        )
        updated_df, ticket = create_ticket(empty_df, issue="First ticket", priority="High")
        assert len(updated_df) == 1
        assert ticket.issue == "First ticket"


class TestGetTicket:
    def test_existing_ticket_returned(self, sample_df: pd.DataFrame) -> None:
        ticket = get_ticket(sample_df, "TICKET-1002")
        assert ticket is not None
        assert ticket.issue == "Printer issue"

    def test_missing_ticket_returns_none(self, sample_df: pd.DataFrame) -> None:
        result = get_ticket(sample_df, "TICKET-9999")
        assert result is None


class TestUpdateTicket:
    def test_update_status(self, sample_df: pd.DataFrame) -> None:
        updated = update_ticket(sample_df, "TICKET-1003", status="Closed")
        assert updated[updated["ID"] == "TICKET-1003"]["Status"].iloc[0] == "Closed"

    def test_update_assignee(self, sample_df: pd.DataFrame) -> None:
        updated = update_ticket(sample_df, "TICKET-1001", assignee="carol")
        assert updated[updated["ID"] == "TICKET-1001"]["Assignee"].iloc[0] == "carol"

    def test_raises_on_missing_id(self, sample_df: pd.DataFrame) -> None:
        with pytest.raises(KeyError):
            update_ticket(sample_df, "TICKET-9999", status="Closed")

    def test_original_df_not_mutated(self, sample_df: pd.DataFrame) -> None:
        original_status = sample_df[sample_df["ID"] == "TICKET-1003"]["Status"].iloc[0]
        update_ticket(sample_df, "TICKET-1003", status="Closed")
        assert sample_df[sample_df["ID"] == "TICKET-1003"]["Status"].iloc[0] == original_status


class TestDeleteTicket:
    def test_deletes_existing_row(self, sample_df: pd.DataFrame) -> None:
        updated = delete_ticket(sample_df, "TICKET-1002")
        assert "TICKET-1002" not in updated["ID"].values

    def test_row_count_decreases(self, sample_df: pd.DataFrame) -> None:
        original_len = len(sample_df)
        updated = delete_ticket(sample_df, "TICKET-1002")
        assert len(updated) == original_len - 1

    def test_delete_missing_id_is_noop(self, sample_df: pd.DataFrame) -> None:
        updated = delete_ticket(sample_df, "TICKET-9999")
        assert len(updated) == len(sample_df)


class TestFilterTickets:
    def test_filter_by_status(self, sample_df: pd.DataFrame) -> None:
        result = filter_tickets(sample_df, status="Open")
        assert all(result["Status"] == "Open")

    def test_filter_by_priority(self, sample_df: pd.DataFrame) -> None:
        result = filter_tickets(sample_df, priority="High")
        assert all(result["Priority"] == "High")

    def test_filter_no_args_returns_all(self, sample_df: pd.DataFrame) -> None:
        result = filter_tickets(sample_df)
        assert len(result) == len(sample_df)

    def test_filter_combined(self, sample_df: pd.DataFrame) -> None:
        result = filter_tickets(sample_df, status="Open", priority="High")
        assert all(result["Status"] == "Open")
        assert all(result["Priority"] == "High")


class TestCountByStatus:
    def test_counts_correct(self, sample_df: pd.DataFrame) -> None:
        counts = count_by_status(sample_df)
        assert counts["Open"] == 1
        assert counts["In Progress"] == 1
        assert counts["Closed"] == 1

    def test_returns_dict(self, sample_df: pd.DataFrame) -> None:
        counts = count_by_status(sample_df)
        assert isinstance(counts, dict)
