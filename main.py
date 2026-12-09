#!/usr/bin/env python3
"""make.fun entry: writes the "Famous Last Words Before Prod Breaks" line.

Deterministic, no network access. The output path comes from the
OUTPUT_PATH environment variable, falling back to /output/entry.txt.
"""
import os

DEFAULT_OUTPUT = "/output/entry.txt"

LINE = "Don't worry -- I tested it in production. I mean, I will, in about three seconds, together with all of our users."


def write_entry(output_path: str) -> None:
    """Write the entry line (plus a trailing newline) to output_path."""
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT)
    write_entry(output_path)


if __name__ == "__main__":
    main()
