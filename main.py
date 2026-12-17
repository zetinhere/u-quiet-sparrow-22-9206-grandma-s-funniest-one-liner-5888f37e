#!/usr/bin/env python3
"""Write Grandma's one-line text to /output/entry.txt."""

import os

LINE = (
    "Saved you the last pie slice, dear. Your cousin asked, so I said "
    "it's for a grandchild I like. Eat fast! Love, Grandma"
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, "line must fit the 120-character cap"
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
