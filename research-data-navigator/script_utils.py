"""Shared helpers for the research-data-navigator scripts."""
import io
import sys


def setup_stdout():
    """Force UTF-8 output so titles with non-ASCII characters print correctly."""
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
