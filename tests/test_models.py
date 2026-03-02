"""Tests for support_tickets.models."""

from __future__ import annotations

import datetime

import pytest

from support_tickets.models import Ticket


class TestTicketCreation:
    def test_basic_fields(self, sample_ticket: Ticket) -> None:
        assert sample_ticket.id == "TICKET-1001"
        assert sample_ticket.issue == "Test issue"
        assert sample_ticket.status == "Open"
        assert sample_ticket.priority == "High"
        assert sample_ticket.date_submitted == datetime.date(2024, 1, 15)
        assert sample_ticket.assignee is None

    def test_to_dict_keys(self, sample_ticket: Ticket) -> None:
        d = sample_ticket.to_dict()
        assert set(d.keys()) == {"ID", "Issue", "Status", "Priority", "Date Submitted", "Assignee"}

    def test_to_dict_values(self, sample_ticket: Ticket) -> None:
        d = sample_ticket.to_dict()
        assert d["ID"] == "TICKET-1001"
        assert d["Status"] == "Open"
        assert d["Assignee"] is None

    def test_from_dict_roundtrip(self, sample_ticket: Ticket) -> None:
        reconstructed = Ticket.from_dict(sample_ticket.to_dict())
        assert reconstructed.id == sample_ticket.id
        assert reconstructed.issue == sample_ticket.issue
        assert reconstructed.status == sample_ticket.status
        assert reconstructed.priority == sample_ticket.priority
        assert reconstructed.date_submitted == sample_ticket.date_submitted

    def test_from_dict_string_date(self) -> None:
        ticket = Ticket.from_dict(
            {
                "ID": "TICKET-9",
                "Issue": "VPN down",
                "Status": "Open",
                "Priority": "Low",
                "Date Submitted": "2024-03-01",
                "Assignee": None,
            }
        )
        assert ticket.date_submitted == datetime.date(2024, 3, 1)

    def test_from_dict_bad_date_falls_back_to_today(self) -> None:
        ticket = Ticket.from_dict(
            {
                "ID": "TICKET-10",
                "Issue": "Bad date",
                "Status": "Open",
                "Priority": "Low",
                "Date Submitted": "not-a-date",
                "Assignee": None,
            }
        )
        assert ticket.date_submitted == datetime.date.today()


class TestTicketMethods:
    def test_is_open_true(self, sample_ticket: Ticket) -> None:
        assert sample_ticket.is_open() is True

    def test_is_open_false_when_closed(self, sample_ticket: Ticket) -> None:
        sample_ticket.status = "Closed"
        assert sample_ticket.is_open() is False

    def test_is_closed_false(self, sample_ticket: Ticket) -> None:
        assert sample_ticket.is_closed() is False

    def test_is_closed_true(self, sample_ticket: Ticket) -> None:
        sample_ticket.status = "Closed"
        assert sample_ticket.is_closed() is True

    def test_close_sets_status(self, sample_ticket: Ticket) -> None:
        sample_ticket.close()
        assert sample_ticket.status == "Closed"

    def test_assign_sets_assignee(self, sample_ticket: Ticket) -> None:
        sample_ticket.assign("bob")
        assert sample_ticket.assignee == "bob"
