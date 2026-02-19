# Support Ticket System

An AI-assisted support ticket management system built with Streamlit. Upload CSV files, security logs, or any structured log data and automatically generate, track, and visualize support tickets.

**Live Demo:** [support-tickets-template.streamlit.app](https://support-tickets-template.streamlit.app/)

---

## What It Does

- **Upload logs** — Attach CSV files, security logs, or any log format
- **Auto-generate tickets** — Parses uploaded data and creates structured support tickets
- **Track & manage** — View, update, and resolve tickets from a clean dashboard
- **Visualize** — Charts and summaries of ticket status, priority, and trends

---

## Use Cases

- Security operations teams triaging alerts from log files
- IT support teams managing incidents from exported CSV data
- Developers tracking issues from application logs
- Anyone who needs to turn raw log data into actionable tickets

---

## Tech Stack

- **Python 3**
- **Streamlit** — Web dashboard
- **Pandas** — CSV and log parsing
- **Plotly** — Data visualization

---

## Installation

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

---

## Requirements

See `requirements.txt` for full dependency list.
