"""Helpers for robust JSON extraction from LLM responses."""

from __future__ import annotations

import json


def strip_markdown_fences(text: str) -> str:
    """Remove optional markdown fences around JSON output."""
    stripped = text.strip()
    if not stripped.startswith("```"):
        return stripped

    stripped = stripped.strip("`").strip()
    if stripped.lower().startswith("json"):
        stripped = stripped[4:].strip()
    return stripped


def extract_json_object(text: str) -> str:
    """Return the first top-level JSON object found in text."""
    cleaned = strip_markdown_fences(text)
    start = cleaned.find("{")
    end = cleaned.rfind("}")
    if start == -1 or end == -1 or end <= start:
        raise ValueError("No JSON object found in response content.")
    return cleaned[start : end + 1]


def loads_first_json_object(text: str) -> dict:
    """Parse the first JSON object found in text."""
    payload = extract_json_object(text)
    data = json.loads(payload)
    if not isinstance(data, dict):
        raise ValueError("Expected a JSON object at top level.")
    return data

