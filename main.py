"""Entry for make.fun bounty u-motasimfuad-rename-the-planet-094b0369.

Writes one line (under 200 characters) to /output/entry.txt: a funny new
name for a planet in our solar system, plus the why, in the same breath.
"""

import os

ENTRY = 'Mars is now "Anxiety": its only two moons are named Fear and Panic, and honestly, same.'


def main():
    # The gate accepts 1-200 characters of UTF-8 text; fail loudly rather
    # than write an entry the scorer would refuse.
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise ValueError("entry must be 1-200 non-blank characters")
    out_path = os.path.join("/output", "entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
