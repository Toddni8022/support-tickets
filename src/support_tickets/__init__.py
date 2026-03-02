"""Support Ticket System — public package API."""

from support_tickets.models import Ticket
from support_tickets.database import (
    create_ticket,
    delete_ticket,
    filter_tickets,
    generate_sample_data,
    get_ticket,
    update_ticket,
)

__all__ = [
    "Ticket",
    "create_ticket",
    "delete_ticket",
    "filter_tickets",
    "generate_sample_data",
    "get_ticket",
    "update_ticket",
]

__version__ = "1.0.0"
