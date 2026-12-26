#!/usr/bin/env python3
"""Sesame Bun, 100g Patty — a one-line cheeseburger recipe.

Entry for the make.fun "One-Line Cheeseburger Recipe" bounty.
The whole recipe is a single line of at most 160 characters, written
to /output/entry.txt as UTF-8. Standard library only, no network.
"""

import os
import sys

# The recipe, exactly one line: toasted sesame bun, a 100g beef patty
# seared three minutes a side, one melted cheese slice, and a teaspoon
# each of diced pickles, onion, ketchup and mustard.
RECIPE = (
    "Toast a sesame bun; sear a 100g beef patty 3 min/side, melt 1 "
    "cheese slice; add 1 tsp each diced pickles, onion, ketchup & mustard."
)

MIN_CHARS = 1
MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Return the line unchanged, or raise ValueError if it breaks the rules."""
    if "\n" in line or "\r" in line:
        raise ValueError("recipe must be a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            "recipe length %d outside %d-%d characters"
            % (len(line), MIN_CHARS, MAX_CHARS)
        )
    line.encode("utf-8")  # raises if not encodable as UTF-8
    return line


def write_entry(line, path=OUTPUT_PATH):
    """Write the recipe plus a trailing newline, creating the folder first."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return path


def main():
    try:
        line = validate(RECIPE)
    except ValueError as error:
        print("invalid recipe: %s" % error, file=sys.stderr)
        return 1
    path = write_entry(line)
    print("wrote %d-char recipe to %s" % (len(line), path))
    return 0


# Revision (finisher audit): entrypoint guard kept explicit so importing
# this module never writes the entry file as a side effect.
if __name__ == "__main__":
    sys.exit(main())
