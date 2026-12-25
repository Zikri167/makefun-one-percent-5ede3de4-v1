#!/usr/bin/env python3
"""Write the dying phone's one last line to the output file."""

import os
import sys

LINE = (
    "I'm dying at 1%, yet I burned my last light at full brightness "
    "under the noon sun to reveal his earth-shattering reply: 'k.'"
)


def main() -> None:
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
