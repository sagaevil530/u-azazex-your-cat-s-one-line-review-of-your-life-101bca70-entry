#!/usr/bin/env python3
"""Write the cat's one-line review of its human's life choices.

Deterministic: no randomness, no network, no input files. The review is
a single fixed string, written as UTF-8 to <output dir>/entry.txt.
The gate allows 1 to 199 characters, so the program refuses to write
an over-long review instead of handing in an invalid entry.
The output directory comes from MAKEFUN_OUTPUT_DIR when set, else /output.
"""

import os
import sys

REVIEW = (
    "You swapped sunlight for a glowing box, your salary for kibble you "
    "guard like treasure, and my lap for people who sneeze at my fur. "
    "One star. Would not purr again."
)

MAX_CHARS = 199


MAX_CHARS = 199


def main() -> int:
    text = REVIEW.strip()
    if not text:
        print("error: review is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"error: review is {len(text)} chars, over the {MAX_CHARS} limit",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

    print(f"wrote {len(text)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
