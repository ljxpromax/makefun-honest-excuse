#!/usr/bin/env python3
"""The Honest Excuse: write one honest deadline excuse to /output/entry.txt."""

import os

LINE = (
    "I missed the deadline because I spent Monday fixing a bug I "
    "introduced Friday, Tuesday in meetings about the bug, and "
    "Wednesday too embarrassed to tell you either of those things."
)


def main() -> None:
    # The grader mounts a writable /output; MAKEFUN_OUTPUT_DIR lets the
    # same program be tested locally without touching the root filesystem.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
