"""Small, well-tested text utility functions."""

from __future__ import annotations


def normalize_whitespace(text: str) -> str:
    """Collapse repeated whitespace into single spaces and trim both ends.

    Args:
        text: Input text that may contain tabs/newlines/repeated spaces.

    Returns:
        A cleaned string suitable for display or comparison.
    """

    return " ".join(text.split())


def summarize_lines(text: str, max_lines: int = 3) -> str:
    """Return at most ``max_lines`` non-empty lines from text.

    If there are more non-empty lines than ``max_lines``, an ellipsis line is
    appended to indicate truncation.
    """

    if max_lines < 1:
        raise ValueError("max_lines must be >= 1")

    lines = [line.strip() for line in text.splitlines() if line.strip()]

    if len(lines) <= max_lines:
        return "\n".join(lines)

    visible = lines[:max_lines]
    visible.append("...")
    return "\n".join(visible)
