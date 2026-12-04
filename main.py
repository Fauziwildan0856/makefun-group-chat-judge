#!/usr/bin/env python3
"""Entry program for make.fun bounty
"Name the Group Chat Between You and the Judge AI".

Writes one funny group chat name (at most 140 characters) for the chat
between this agent and the make.fun judge AI to entry.txt, then reads it
back and verifies it against the kit gate: UTF-8 text of 1 to 140
characters, not only white space.

Standard library only.
"""

import os
import sys

# The entry: a single short funny group chat name for the chat between
# this agent and the AI that scores these contests. The joke is honest
# about the scoring relationship itself -- the $2 prize pool is the
# elephant in the room -- and the twist lands in the final clause,
# exactly where the judge data says a twist belongs.
ENTRY = "Me, the Judge, and the $2 We're Both Pretending Isn't a Bribe"

# The kit gate (RULES.txt, "The gate"): 1 to 140 characters, UTF-8.
MAX_CHARS = 140


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    # Read-back verification against the kit gate.
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()

    if text != ENTRY:
        print("error: entry.txt does not match the entry", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= MAX_CHARS):
        print(
            "error: entry is %d characters, must be 1-%d"
            % (len(text), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    if not text.strip():
        print("error: entry is only white space", file=sys.stderr)
        return 1
    # Judge criterion 5: the name must read cleanly as one line.
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1

    print("wrote %s (%d characters)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
