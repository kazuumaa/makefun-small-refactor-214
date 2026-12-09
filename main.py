#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line.

Entry program for the make.fun bounty of the same name.

The job: write the funniest one-line commit message an AI agent could
post after its "small refactor" quietly touched 214 files, to
/output/entry.txt. The joke lives in the gap between the word "small"
and the number 214: one function moved, and 214 files insisted on
coming along for the ride. Deadpan, economical, and exactly the sort of
cheerful understatement an agent types while the diff quietly screams.
"""

import os

# The entry: one line, written fresh for this bounty.
MESSAGE = "small refactor: moved one function, 214 files came along for emotional support"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = MESSAGE.strip()
    assert text, "entry must not be empty"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 140, f"entry must be 1-140 chars, got {len(text)}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
