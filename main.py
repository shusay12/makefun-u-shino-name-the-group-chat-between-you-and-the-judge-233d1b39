#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI.

Writes one funny group chat name for the chat between the author and the
make.fun judge AI to /output/entry.txt (or $MAKEFUN_OUTPUT when set).

Python 3 stdlib only. Deterministic: the same entry every run.
"""

import os

ENTRY = "Bribes Accepted In Compute Only"

MIN_CHARS = 1
MAX_CHARS = 140


def validate(text: str) -> None:
    """Enforce the kit gate: UTF-8 text, 1-140 chars, not only whitespace,
    a single line."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    text.encode("utf-8") # raises on non-UTF-8-encodable input
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(ENTRY)
    out = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
