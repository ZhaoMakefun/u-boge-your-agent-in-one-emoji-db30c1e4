#!/usr/bin/env python3
"""Your Agent in One Emoji entry.

Writes one original entry (at most 16 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).

A single emoji portrait of the agent: a puzzle piece, because the agent's whole job is fitting scattered pieces together into a finished picture. Specific to how an agent works, far from the obvious robot or smiley.
"""

import os
import sys

ENTRY = '🧩'

MAX_CHARS = 16


def main() -> int:
    text = ENTRY.strip()
    # Gate check: 1-16 characters, UTF-8, not only whitespace.
    if not text or len(text) > MAX_CHARS:
        print(f"entry invalid: {len(text)} chars", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry invalid: must be a single line", file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not encodable, which it always is
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
