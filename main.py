#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes a single brutally honest roast line to /output/entry.txt.
"""

import os

ENTRY = (
    "config.yaml has 47 flags nobody dares delete, because the last engineer "
    "who tried took down login for a day and now works in marketing."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
