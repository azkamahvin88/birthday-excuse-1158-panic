#!/usr/bin/env python3
"""Write the one-line birthday excuse to /output/entry.txt."""

from pathlib import Path

LINE = (
    "I remembered at 11:58 p.m., panicked, and spent the last two minutes "
    "googling whether friendship uses your time zone or mine."
)

# Bounty gate: exactly one line, 1-200 characters.
assert "\n" not in LINE and 1 <= len(LINE) <= 200


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
