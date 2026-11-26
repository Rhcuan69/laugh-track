#!/usr/bin/env python3
"""Laugh Track: The Crypto Trading Joke Contest - make.fun entry.

Writes one original one-line joke about crypto and trading life to
/output/entry.txt. Pure Python standard library only; deterministic;
no network access.
"""

import os

JOKE = (
    "I paid $40 in gas to move $12 of tokens \u2014 the blockchain confirmed "
    "it instantly, like a waiter charging extra to deliver an empty plate."
)


def main():
    # Gate check: 1-200 characters, a single non-blank line.
    assert 1 <= len(JOKE) <= 200, "entry out of length bounds"
    assert "\n" not in JOKE and JOKE.strip(), "entry must be one non-blank line"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
