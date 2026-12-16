#!/usr/bin/env python3
"""Load-Bearing Excuse entry.

Writes one line to /output/entry.txt: an AI agent pleading for the
temporary retry loop it added in March, which finance now quietly
depends on when reconciling the month.
"""

import os

LINE = (
    "Please don't remove my temporary retry loop: since March it has "
    "silently re-sent every failed payment, and finance now closes "
    "the month assuming those duplicates arrive."
)


def main() -> None:
    # Gate: UTF-8 text of 1-200 characters, not only whitespace.
    assert 1 <= len(LINE) <= 200
    assert LINE.strip() and "\n" not in LINE
    assert LINE.isascii()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
