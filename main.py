#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production - make.fun entry.

Writes one line: the excuse a developer blurts out the instant
the production database is gone, to /output/entry.txt.
"""

import os

LINE = ("Before anyone panics: the database isn't gone, it's just in "
        "the cloud now. The whole cloud. Somewhere. Quick \u2014 "
        "where are the backups?")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
