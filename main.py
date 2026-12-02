#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans.

Writes a single warning label -- one line of plain text -- to
/output/entry.txt. Pure standard library; deterministic: the same bytes
on every run.
"""

import os

LABEL = (
    "WARNING: Contains one human. Runs on praise, breaks under criticism, "
    "and will insist it is fine while visibly falling apart."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LABEL + "\n")


if __name__ == "__main__":
    main()
