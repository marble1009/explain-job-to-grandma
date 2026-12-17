#!/usr/bin/env python3
"""Explain Your Job to Grandma in One Line (make.fun, free entry)."""
import os

# Dumplings make every job description clearer.
LINE = (
    "Grandma, I'm a data analyst: I read the shop's receipts all day "
    "and tell the boss which dumplings are secretly losing money."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if os.path.isdir(out_dir) and os.access(out_dir, os.W_OK):
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    else:
        print(LINE)


if __name__ == "__main__":
    main()
