"""Ticket data models for the Support Ticket System."""

from __future__ import annotations

import datetime
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class Ticket:
    """Represents a single support ticket."""

    id: str
    issue: str
    status: str
    priority: str
    date_submitted: datetime.date
    assignee: Optional[str] = field(default=None)

    def to_dict(self) -> dict:
        """Return a plain-dict representation suitable for DataFrame creation."""
        return {
            "ID": self.id,
            "Issue": self.issue,
            "Status": self.status,
            "Priority": self.priority,
            "Date Submitted": self.date_submitted,
            "Assignee": self.assignee,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Ticket":
        """Construct a Ticket from a plain dict."""
        date_value = data.get("Date Submitted")
        if isinstance(date_value, str):
            try:
                date_value = datetime.date.fromisoformat(date_value)
            except ValueError:
                date_value = datetime.date.today()
        elif not isinstance(date_value, datetime.date):
            date_value = datetime.date.today()

        return cls(
            id=str(data.get("ID", "")),
            issue=str(data.get("Issue", "")),
            status=str(data.get("Status", "Open")),
            priority=str(data.get("Priority", "Medium")),
            date_submitted=date_value,
            assignee=data.get("Assignee"),
        )

    def is_open(self) -> bool:
        """Return True if the ticket status is 'Open'."""
        return self.status == "Open"

    def is_closed(self) -> bool:
        """Return True if the ticket status is 'Closed'."""
        return self.status == "Closed"

    def close(self) -> None:
        """Mark this ticket as closed."""
        self.status = "Closed"

    def assign(self, assignee: str) -> None:
        """Assign this ticket to the given person."""
        self.assignee = assignee
