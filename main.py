#!/usr/bin/env python3
"""The Microwave's Best Excuse - make.fun bounty entry.

Writes a single-line excuse, in the microwave's own voice, to entry.txt
inside the output directory (MAKEFUN_OUTPUT_DIR or /output).
Deterministic: no randomness, no network, no reads outside this repo.
"""

import os

ENTRY = (
    "i stopped heating your leftovers because they filed a complaint "
    "about my attitude, so now i'm just spinning the plate while hr "
    "reviews the case"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
