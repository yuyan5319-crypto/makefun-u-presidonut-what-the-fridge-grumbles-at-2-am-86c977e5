#!/usr/bin/env python3
"""What the Fridge Grumbles at 2 AM — one-line fridge complaint."""

import os

LINE = (
    "You named the sourdough, kept breakup ice cream since March, "
    "and at 2 AM still open me hoping for a second, better fridge inside."
)


def check(line: str) -> None:
    # Gate: UTF-8 text of 1 to 139 characters, not only white space.
    # The brief also asks for a single line, so reject newlines outright.
    if not 1 <= len(line) <= 139:
        raise ValueError(f"line is {len(line)} characters, gate allows 1-139")
    if not line.strip():
        raise ValueError("line is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")


def main() -> None:
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
