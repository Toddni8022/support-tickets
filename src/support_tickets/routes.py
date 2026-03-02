"""Streamlit UI route components for the Support Ticket System."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from support_tickets.config import TICKET_PRIORITIES, TICKET_STATUSES
from support_tickets.database import create_ticket


def render_add_ticket_form() -> None:
    """Render the 'Add a ticket' section.

    On successful submission the new ticket is prepended to
    ``st.session_state.df`` and a confirmation is displayed.
    """
    st.header("Add a ticket")

    with st.form("add_ticket_form"):
        issue = st.text_area("Describe the issue")
        priority = st.selectbox("Priority", TICKET_PRIORITIES)
        submitted = st.form_submit_button("Submit")

    if submitted:
        updated_df, new_ticket = create_ticket(
            st.session_state.df, issue=issue, priority=priority
        )
        st.session_state.df = updated_df
        st.write("Ticket submitted! Here are the ticket details:")
        st.dataframe(
            pd.DataFrame([new_ticket.to_dict()]),
            use_container_width=True,
            hide_index=True,
        )


def render_ticket_table() -> None:
    """Render the editable 'Existing tickets' table.

    Stores the edited DataFrame back into ``st.session_state.df``.
    """
    st.header("Existing tickets")
    st.write(f"Number of tickets: `{len(st.session_state.df)}`")

    st.info(
        "You can edit the tickets by double clicking on a cell. Note how the "
        "plots below update automatically! You can also sort the table by "
        "clicking on the column headers.",
        icon="✍️",
    )

    edited_df = st.data_editor(
        st.session_state.df,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Status": st.column_config.SelectboxColumn(
                "Status",
                help="Ticket status",
                options=TICKET_STATUSES,
                required=True,
            ),
            "Priority": st.column_config.SelectboxColumn(
                "Priority",
                help="Priority",
                options=TICKET_PRIORITIES,
                required=True,
            ),
        },
        disabled=["ID", "Date Submitted"],
    )

    # Persist edits so the statistics charts reflect the latest data.
    st.session_state.df = edited_df


def render_statistics() -> None:
    """Render the 'Statistics' section with metrics and charts."""
    import altair as alt

    st.header("Statistics")

    df = st.session_state.df

    col1, col2, col3 = st.columns(3)
    num_open = len(df[df["Status"] == "Open"])
    col1.metric(label="Number of open tickets", value=num_open, delta=10)
    col2.metric(label="First response time (hours)", value=5.2, delta=-1.5)
    col3.metric(label="Average resolution time (hours)", value=16, delta=2)

    st.write("")
    st.write("##### Ticket status per month")
    status_plot = (
        alt.Chart(df)
        .mark_bar()
        .encode(
            x="month(Date Submitted):O",
            y="count():Q",
            xOffset="Status:N",
            color="Status:N",
        )
        .configure_legend(orient="bottom", titleFontSize=14, labelFontSize=14, titlePadding=5)
    )
    st.altair_chart(status_plot, use_container_width=True, theme="streamlit")

    st.write("##### Current ticket priorities")
    priority_plot = (
        alt.Chart(df)
        .mark_arc()
        .encode(theta="count():Q", color="Priority:N")
        .properties(height=300)
        .configure_legend(orient="bottom", titleFontSize=14, labelFontSize=14, titlePadding=5)
    )
    st.altair_chart(priority_plot, use_container_width=True, theme="streamlit")
