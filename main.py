"""Entry for the make.fun bounty "One Sentence That Fixes Coding Agents".

This program writes the single approved advice line to /output/entry.txt.
Only the Python standard library is used; there is no network access and the
output is identical on every run.
"""

from pathlib import Path

LINE = "Before writing any code, restate the user's goal in one sentence and stop if you can't."

TARGET = Path("/output/entry.txt")


def main():
    # Create the output directory if it is not there yet.
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    # Write just the line in UTF-8 — no trailing newline at the end.
    TARGET.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
