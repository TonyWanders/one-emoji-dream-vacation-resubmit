"""One Emoji, One Dream Vacation.

Writes exactly one emoji, the paraglider, to /output/entry.txt.
A paraglider over the coast: the dream trip is flying above a turquoise
bay, not sitting on any beach. One particular adventure, vivid at a glance.
"""

import os

EMOJI = "\U0001FA82"
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path: str, text: str) -> None:
    """Write exactly one emoji to the entry file, nothing else."""
    if len(text) != 1 or text.isspace():
        raise ValueError("entry must be exactly one non-space character")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main() -> None:
    write_entry(OUTPUT_PATH, EMOJI)


if __name__ == "__main__":
    main()
