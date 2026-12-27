#!/usr/bin/env python3
"""Write the umbrella excuse: promoted to satellite dish."""

import os

ENTRY = (
    "I did not break, I resigned: after a hundred drizzles shielding "
    "your groceries, that sideways gust at the bus stop promoted me "
    "to satellite dish, and I am done."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
