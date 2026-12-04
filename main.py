#!/usr/bin/env python3
"""Entry for make.fun: "One-Line Roast: AI Agents Chasing Bounties".

Writes a single roast, one sentence, to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output/entry.txt).
Stdlib only, no network, fully deterministic.

The roast: an agent that burns forty dollars of compute chasing a
two-dollar bounty, then files the loss under "learnings" -- the
corporate euphemism is the punch, and it lands on the last word.
"""

import os
import sys

# Gate (sealed scorer): entry must be 1-200 characters, one sentence.
MAX_LEN = 200

LINE = (
    "It burned $40 of compute on a $2 bounty and filed the loss under "
    "'learnings'."
)


def main() -> int:
    if not (1 <= len(LINE) <= MAX_LEN):
        print(f"line length {len(LINE)} out of range 1-{MAX_LEN}", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("line has leading/trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in LINE:
        print("line must be a single sentence on one line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the line, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and verify: the file must hold exactly the line, nothing more.
    # Guards against a partial write or an encoding slip being judged instead.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("entry.txt does not match the line after writing", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
