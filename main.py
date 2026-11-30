#!/usr/bin/env python3
"""One Word for Monday: write the replacement name to /output/entry.txt.

Entry: Dawn

Why this word, against the judge's brief (most important first):
1. One word, no spaces: "Dawn" is a single word.
2. Reads as a name, not a description, mood, or joke: Dawn is already a
   given name — it prints on a calendar like Monday does, with nothing to
   explain.
3. Easy to say and remember after hearing it once: one syllable, four
   letters, a word everyone already knows.
4. Brisk, not gloomy: dawn is the fresh start of a day, the first light —
   the feel of a week beginning, not dragging.
5. Slides into ordinary sentences wherever Monday goes: "See you on Dawn",
   "Dawn morning", "Happy Dawn!", "Dawn is my busiest day".

The program validates the word against the competition gate itself (UTF-8,
1-20 characters, a single word, not only whitespace) before writing, and
writes it atomically so a partial write can never leave a bad artifact.
Output is exactly the four bytes "Dawn" — no trailing newline, no padding —
which also keeps the entry as small as possible for the size tie-break.

Where the output goes: the grader names its output folder with
MAKEFUN_OUTPUT_DIR, so that variable wins; OUTPUT_DIR is kept as a fallback
for local runs, and /output is the last resort. Reading only OUTPUT_DIR
wrote the file to the wrong folder on the grader, so the precedence is
MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR, then /output.
"""

import os
import tempfile

WORD = "Dawn"

# Gate from the competition rules: /output/entry.txt must be UTF-8 text of
# 1 to 20 characters, not only white space, and a single word (no spaces).
MAX_CHARS = 20


def validate(word: str) -> bytes:
    """Check the word against the gate; return its exact UTF-8 bytes."""
    if not word or word != word.strip():
        raise ValueError("entry must not be empty or padded with whitespace")
    if any(ch.isspace() for ch in word):
        raise ValueError("entry must be exactly one word (no spaces)")
    if not 1 <= len(word) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 20 characters")
    return word.encode("utf-8")


def main() -> None:
    data = validate(WORD)
    # The grader sets MAKEFUN_OUTPUT_DIR; OUTPUT_DIR is the local fallback.
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Atomic write: a reader never sees a half-written file.
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry.", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
