"""Streamlit entry point — delegates to the support_tickets package."""

# Add the src directory to the path so the package is importable when running
# directly with `streamlit run streamlit_app.py` without an editable install.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from support_tickets.app import main  # noqa: E402

main()
