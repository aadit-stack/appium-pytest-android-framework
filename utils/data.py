"""Helpers for loading JSON test data from the data/ folder."""
import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load(name: str) -> dict:
    """Load data/<name>.json and return it as a dict."""
    return json.loads((DATA_DIR / f"{name}.json").read_text(encoding="utf-8"))
