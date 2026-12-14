"""Overslept excuse entry for make.fun.

Running this program with no arguments writes the one-line entry,
followed by a single newline, to /output/entry.txt. Set the
OUTPUT_PATH environment variable to write to a different location
(for example, when testing). Parent directories are created as
needed, and the output is byte-identical on every run.
"""

import os
from pathlib import Path

LINE = "I didn't oversleep; dream-me and real-me double-booked the same bed, and dream-me refused to check out."


def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
