#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review.

Writes a single-sentence restaurant review of the Moon to /output/entry.txt.
"""

import os

ENTRY = (
    "Under a dome where Earth hangs over the bar like a blue lampshade, "
    "the cratered-cheese board tastes of cold ash and static, and the "
    "$48,000 bill \u2014 air surcharge included \u2014 is the only thing on "
    "the menu with any weight to it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
