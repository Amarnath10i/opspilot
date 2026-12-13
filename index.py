"""Entry point for serverless hosting (Vercel).

The deployment bundle is read-only, so data goes to the temp directory. The business date is pinned
so relative dates line up with the seeded sandbox data.
"""
import os
import tempfile

os.environ.setdefault("OPSPILOT_DATA_DIR", os.path.join(tempfile.gettempdir(), "opspilot"))
os.environ.setdefault("OPSPILOT_TODAY", "2026-12-13")

from opspilot.api import app  # noqa: E402,F401
