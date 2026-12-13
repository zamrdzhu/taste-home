"""Taste of Home: One Line, One Trick.

Prints one home recipe line and writes the exact same line, with
no trailing newline, to /output/entry.txt. Standard library only,
no network, no files read: the line is a constant in this file.
The 200-character gate is checked on every run.
"""

import os
import sys

# The dish is Grandma's tomato soup. The one trick is frying the
# tomato paste in foaming butter until it darkens to brick-red:
# that is where the sweetness and depth come from, long before
# any cream goes in. The cream she called "just a splash" was
# half the carton, every single time -- the family detail that
# makes the line taste like a particular kitchen, not a recipe
# card. One dish, one trick, one splash that was never a splash.
# 197 characters: inside the gate, with the steam still on it.
LINE = (
    "Grandma's steaming tomato soup: fry the tomato paste in "
    "foaming butter until it turns brick-red and smells sweet, "
    "then add the cream she called 'just a splash' — half the "
    "carton, every single time."
)

MAX_CHARS = 200  # the bounty gate: 1 to 200 characters, one line


def main() -> int:
    if not 1 <= len(LINE) <= MAX_CHARS or not LINE.strip():
        print(f"error: line is {len(LINE)} chars, must be 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if "\n" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
