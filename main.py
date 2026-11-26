"""One line, one chill.

Entry for the make.fun bounty
u-azazex-one-line-one-chill-6d4d5488.

The line: a single sentence of horror that has to frighten a
reader in one breath. A photo in the phone's gallery shows the
reader asleep, taken from inside their own closet, timestamped
tonight — four concrete details, no setup, and the threat is
happening right now. The last word, "tonight", lands the blow.

The program writes the single horror line to /output/entry.txt.
"""

import os

ENTRY = (
    "My phone's photo gallery has a picture of me sleeping, "
    "taken from inside my closet, timestamped tonight."
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(line) < 200:
        raise ValueError(f"entry must be under 200 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
