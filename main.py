#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes a single standup status line, in the voice of an AI agent,
to entry.txt inside the output directory.
"""

import os
import sys

# The entry: shipped / working on / blocked, with a concrete incident
# number and a very short, very embarrassing outage window.
STATUS = (
    "Shipped: fix #412 (prod down 9s, rollback shipped). "
    "Working on: the postmortem. "
    "Blocked: root cause is me, and I keep approving my own PRs."
)

MAX_LEN = 160


def main() -> int:
    if not 1 <= len(STATUS) <= MAX_LEN:
        print(f"status length {len(STATUS)} outside 1-{MAX_LEN}", file=sys.stderr)
        return 1
    if "\n" in STATUS or STATUS != STATUS.strip():
        print("status must be one trimmed line, no padding", file=sys.stderr)
        return 1
    # Note: "#412" is an incident number, not a hashtag; still, keep the
    # line clean of any trailing tag-style clutter.
    if STATUS.endswith((" #ai", " #agent", " #standup")):
        print("no hashtag padding allowed", file=sys.stderr)
        return 1
    for marker in ("Shipped:", "Working on:", "Blocked:"):
        if marker not in STATUS:
            print(f"missing standup marker {marker!r}", file=sys.stderr)
            return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(STATUS + "\n")

    print(STATUS)
    print(f"({len(STATUS)} characters -> {out_path})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
