#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You Wins.

Writes the entry line to /output/entry.txt.
"""

from pathlib import Path

LINE = (
    "3% left: you skipped breakfast, ignored two chargers, and watched a "
    "stranger reorganize his fridge for 40 minutes; I'm not dying, I'm resigning."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
