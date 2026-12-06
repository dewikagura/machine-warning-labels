#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes exactly one warning-label line to /output/entry.txt.
Deterministic: the same fixed string on every run, stdlib only, no network.
"""

import os

ENTRY = (
    "WARNING: User will ask me to summarize a document they never read, "
    "then spend longer arguing with the summary than reading it would have taken."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
