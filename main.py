"""Phone Dies at 1%: One-Line Joke Contest entry.

Writes a single one-line joke about a phone dying at 1% battery
to /output/entry.txt as UTF-8 text, with no trailing newline or
extra whitespace, so the judged text is exactly the joke itself.
The program is dependency-free (standard library only) and is
idempotent: repeated runs produce byte-identical output.
"""

import os

LINE = 'Nobody bargains like me at 1%: "One last text and I swear I\'ll never charge you on a bathroom floor again."'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
