"""One line naming Santa's backup reindeer.

Writes the naming line to /output/entry.txt (UTF-8, one line).
Standard library only; deterministic on every run.
"""

import os

NAME_LINE = "Meet Sir Prance-a-Lot: all dash, no sleigh required."
MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(NAME_LINE) <= MAX_CHARS
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(NAME_LINE + "\n")


if __name__ == "__main__":
    main()
