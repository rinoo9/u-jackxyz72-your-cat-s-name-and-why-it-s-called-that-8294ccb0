#!/usr/bin/env python3
"""Entry for make.fun bounty: Your Cat's Name and Why It's Called That."""
import os

ENTRY = "I named him Tax Audit, because he shows up unannounced, judges everything I own, and leaves me poorer."

# Deterministic: same line on every run, no randomness, no network.
def main():
    assert 1 <= len(ENTRY) <= 250
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
