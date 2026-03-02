"""Main Streamlit application entry point."""

from __future__ import annotations

import streamlit as st

from support_tickets.config import APP_DESCRIPTION, APP_ICON, APP_TITLE
from support_tickets.database import generate_sample_data
from support_tickets.routes import render_add_ticket_form, render_statistics, render_ticket_table


def init_session_state() -> None:
    """Seed ``st.session_state`` with sample ticket data on the first run."""
    if "df" not in st.session_state:
        st.session_state.df = generate_sample_data()


def main() -> None:
    """Run the Support Ticket Streamlit application."""
    st.set_page_config(page_title=APP_TITLE, page_icon=APP_ICON)
    st.title(f"{APP_ICON} {APP_TITLE}")
    st.write(APP_DESCRIPTION)

    init_session_state()

    render_add_ticket_form()
    render_ticket_table()
    render_statistics()


if __name__ == "__main__":
    main()
