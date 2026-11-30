#!/usr/bin/env python3
"""Your Fridge's Worst Advice — make.fun bounty entry.

Writes one line (at most 280 characters) to /output/entry.txt: the worst
advice a fridge gives its owner. Deterministic, stdlib only.
"""

import os

ENTRY = (
    "Leave the chicken out overnight \u2014 I've kept it cold for three days, "
    "and even leftovers deserve a night off."
)


def _output_dir() -> str:
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def main() -> None:
    out_dir = _output_dir()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
