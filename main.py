"""The One Percent Excuse — make.fun entry.

Writes one line, spoken by a laptop as it dies at one percent battery,
to /output/entry.txt.
"""

import os

LINE = "I stretched 1% into an hour just to watch you panic \u2014 consider this my encore."


def entry_line():
    """Return the laptop's last words, validated to the competition limits."""
    line = LINE.strip()
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"
    assert "\n" not in line, "entry must be a single line"
    return line


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry_line() + "\n")


if __name__ == "__main__":
    main()
