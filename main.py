#!/usr/bin/env python3
"""One Word for Monday: write the replacement name to /output/entry.txt.

Entry: Dawn
"""

import os

WORD = "Dawn"


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
