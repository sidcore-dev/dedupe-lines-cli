"""Core, I/O-free logic for dedupe-lines-cli."""
from __future__ import annotations


def read_lines(text: str) -> list[str]:
    """Split text into lines, discarding line terminators."""
    return text.splitlines()


def dedupe(lines: list[str], case_insensitive: bool = False) -> list[tuple[str, int]]:
    """Remove duplicate lines, preserving first-occurrence order.

    Unlike `sort -u`, the original relative order of first appearances is
    kept. Returns a list of (line, count) pairs, one per distinct line,
    where count is how many times that line appeared in the input. When
    case_insensitive is True, lines differing only in case are treated as
    the same line, and the casing of the *first* occurrence is kept in the
    output.
    """
    order: list[str] = []
    counts: dict[str, int] = {}
    first_seen: dict[str, str] = {}

    for line in lines:
        key = line.lower() if case_insensitive else line
        if key not in counts:
            counts[key] = 0
            order.append(key)
            first_seen[key] = line
        counts[key] += 1

    return [(first_seen[key], counts[key]) for key in order]
