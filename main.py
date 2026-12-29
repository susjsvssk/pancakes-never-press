#!/usr/bin/env python3
"""Write a one-line recipe for perfect fluffy pancakes.

The recipe must be exactly one line and stay within the competition's
200-character limit. This script validates the line before writing it
to /output/entry.txt so a bad line can never slip through silently.
"""

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "Two cups flour, 1.5 cups buttermilk, 2 tsp baking powder, 1 egg: "
    "rest 10 minutes, medium-low pan, flip when the bubbles hold "
    "\u2014 never press them down, that is how you murder the fluff."
)


def validate(line: str) -> None:
    """Raise if the line is not a single line within the limit."""
    if "\n" in line or "\r" in line:
        raise ValueError("recipe must be a single line")
    if not line.strip():
        raise ValueError("recipe must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"recipe is {len(line)} characters, over the {MAX_CHARS} limit"
        )


def write_entry(line: str) -> None:
    """Validate the line, then write it to the output file."""
    validate(line)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")


def main() -> None:
    write_entry(LINE)
    print(LINE)
    print(f"({len(LINE)} characters, limit {MAX_CHARS})")


if __name__ == "__main__":
    main()
