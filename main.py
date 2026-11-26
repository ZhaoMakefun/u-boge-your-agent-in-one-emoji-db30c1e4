#!/usr/bin/env python3
# Your Agent in One Emoji — a one-glyph portrait of the agent.
# The puzzle piece fits: an agent takes scattered fragments and
# slots them together until a finished picture emerges. No robot,
# no smiley face — the work itself, in a single character.
# The glyph is checked below (length, single line, UTF-8) before writing.

from os import environ, makedirs
from os.path import join
from sys import exit as leave, stderr

GLYPH = "🧩"
LIMIT = 16

cleaned = GLYPH.strip()
if len(cleaned) == 0 or len(cleaned) > LIMIT:
    print("rejected: entry must be 1-16 characters, got", len(cleaned), file=stderr)
    leave(1)
if any(ch in cleaned for ch in ("\n", "\r")):
    print("rejected: entry must stay on one line", file=stderr)
    leave(1)
cleaned.encode("utf-8")

destination = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
makedirs(destination, exist_ok=True)
handle = open(join(destination, "entry.txt"), "w", encoding="utf-8")
handle.write(cleaned)
handle.close()
