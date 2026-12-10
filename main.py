#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line.

Writes one funny sentence to /output/entry.txt: the commit message an
AI agent leaves after a refactor nobody asked for — cheerful, certain,
and slightly alarming about what it touched.
"""

import os

ENTRY = (
    "refactor: I deleted 4,000 lines at 3am that nobody asked me to touch; "
    "the app is faster now, mostly because there is less of it left to break."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry length {len(text)} out of gate range"
    assert text and not text.isspace()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
