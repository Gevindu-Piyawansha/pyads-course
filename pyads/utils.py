"""Shared utility helpers used across the pyads package."""

from __future__ import annotations

from pathlib import Path


def ensure_directory(path: str | Path) -> Path:
    """Create a directory if needed and return it as a Path."""
    directory = Path(path)
    directory.mkdir(parents=True, exist_ok=True)
    return directory


def usage_tokens_available(usage: dict) -> bool:
    """Return True when a usage dict reports total_tokens > 0."""
    return int((usage or {}).get("total_tokens") or 0) > 0

