#!/usr/bin/env python3
"""Write one line: my cat's name and why he is called that.

Entry for the make.fun bounty "Your Cat's Name and Why It's Called
That: One Line". Pure standard library, deterministic: every run
writes the exact same line to /output/entry.txt.
"""

import os

LINE = (
    "My cat is called Chairman Meow, because within an hour of moving "
    "in he claimed the warm laptop, the sunny chair and my side of the "
    "bed \u2014 he runs the house now."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate accepts 1 to 280 characters; fail loudly instead of
    # shipping an entry the scorer would refuse.
    if not 1 <= len(LINE) <= 280:
        raise ValueError("entry line must be 1 to 280 characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
