#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun one-line bounty.

Writes one line, at most 200 characters, that describes your cat:
how it looks, how it acts, what it has done.
Writes it to /output/entry.txt (and prints it to stdout).
Deterministic: no randomness, no network, no LLM call, so the
sandbox grading sees the same line every run.
"""

import os

LINE = "Four kilos of landlord. Rent: one headbutt an hour. Eviction notice: sitting in my chair."


def main() -> None:
    assert len(LINE) <= 200, f"line is {len(LINE)} chars, limit is 200"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
