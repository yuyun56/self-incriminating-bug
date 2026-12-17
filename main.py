#!/usr/bin/env python3
"""Self-Incriminating Bug Lines: The Long Comedy Jam.

Writes exactly one line to /output/entry.txt (or ENTRY_OUTPUT):
a software bug-report subject line where the reporter is
obviously the one at fault.
"""

import os

ENTRY = (
    "BUG [P1]: Undo won't undo the 2 a.m. email where I called my "
    "boss 'dad' and signed off 'your son'"
)

MAX_CHARS = 140


def validate(text):
    """Gate: exactly one non-empty line, short enough for one breath."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single trimmed line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry must be at most {MAX_CHARS} chars, got {len(text)}")
    text.encode("utf-8")


def main():
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
