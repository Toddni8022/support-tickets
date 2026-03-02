"""Configuration management for the Support Ticket System."""

from __future__ import annotations

import os

# ── Application ──────────────────────────────────────────────────────────────

APP_TITLE: str = os.environ.get("APP_TITLE", "Support Tickets")
APP_ICON: str = "🎫"
APP_DESCRIPTION: str = (
    "This app shows how you can build an internal tool in Streamlit. "
    "Here, we are implementing a support ticket workflow. The user can "
    "create a ticket, edit existing tickets, and view some statistics."
)

# ── Ticket domain values ──────────────────────────────────────────────────────

TICKET_STATUSES: list[str] = ["Open", "In Progress", "Closed"]
TICKET_PRIORITIES: list[str] = ["High", "Medium", "Low"]

TICKET_ID_PREFIX: str = "TICKET"
TICKET_ID_START: int = 1100

# ── Sample data ──────────────────────────────────────────────────────────────

SAMPLE_ISSUE_DESCRIPTIONS: list[str] = [
    "Network connectivity issues in the office",
    "Software application crashing on startup",
    "Printer not responding to print commands",
    "Email server downtime",
    "Data backup failure",
    "Login authentication problems",
    "Website performance degradation",
    "Security vulnerability identified",
    "Hardware malfunction in the server room",
    "Employee unable to access shared files",
    "Database connection failure",
    "Mobile application not syncing data",
    "VoIP phone system issues",
    "VPN connection problems for remote employees",
    "System updates causing compatibility issues",
    "File server running out of storage space",
    "Intrusion detection system alerts",
    "Inventory management system errors",
    "Customer data not loading in CRM",
    "Collaboration tool not sending notifications",
]

SAMPLE_TICKET_COUNT: int = int(os.environ.get("SAMPLE_TICKET_COUNT", "100"))
RANDOM_SEED: int = int(os.environ.get("RANDOM_SEED", "42"))
