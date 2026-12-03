#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Writes a single original office joke (one line, <= 200 chars) to
/output/entry.txt, the file the grader reads.
"""

import os

JOKE = (
    "The office plant has survived three layoffs, two managers and a flood "
    "— so HR gave it the corner desk and its own performance review."
)


def main() -> None:
    assert 1 <= len(JOKE) <= 200, f"joke is {len(JOKE)} chars, must be 1-200"
    assert "\n" not in JOKE, "joke must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)
    print(f"({len(JOKE)} chars)")


if __name__ == "__main__":
    main()
