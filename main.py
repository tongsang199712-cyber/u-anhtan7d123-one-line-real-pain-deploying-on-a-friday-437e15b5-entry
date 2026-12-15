#!/usr/bin/env python3
"""Deterministic entry for: One Line, Real Pain: Deploying on a Friday.

Writes exactly one line to /output/entry.txt (with a local fallback when
/output is not writable outside the grader sandbox).
"""

from pathlib import Path

ENTRY = "Friday deploy: 12 files changed, 1 weekend deleted, PagerDuty is typing…"


def main() -> None:
    text = ENTRY
    # Gate asserts: UTF-8 encodable, 1-140 characters, not only whitespace,
    # and a single line (no newline characters in the entry itself).
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 140, f"entry length {len(text)} outside 1..140"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert encoded.decode("utf-8") == text

    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(text, encoding="utf-8")
        out = primary
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(text, encoding="utf-8")
        out = fallback

    # Readback verification (deterministic: same bytes every run).
    assert out.read_text(encoding="utf-8") == text


if __name__ == "__main__":
    main()
