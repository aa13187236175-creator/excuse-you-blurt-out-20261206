#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production — make.fun entry.

The first words out of a developer's mouth the instant the
production database is gone. The program drops its one line into
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

LIMIT = 140

LINE = (
    "Before anyone panics: the database isn't gone, it's just in "
    "the cloud now. The whole cloud. Somewhere. Quick — "
    "where are the backups?"
)


def main():
    # Self-check against the competition gate before writing.
    assert 0 < len(LINE) <= LIMIT and "\n" not in LINE, "line fails gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
