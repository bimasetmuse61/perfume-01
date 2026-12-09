#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume.

Writes one original DIY recipe for an 'inspired by' Madam Moiselle
perfume, built from its public scent notes, to /output/entry.txt
(1-280 characters, UTF-8).
Standard library only, fully deterministic, no network, no API keys.
"""

import os

# Drops of each essential oil per 30 ml of perfumer's alcohol,
# grouped by the Madam Moiselle scent pyramid from its public notes.
TOP = {"orange": 3, "mandarin": 2, "bergamot": 2, "orange blossom": 2}
HEART = {"Turkish rose": 2, "jasmine": 2, "ylang ylang": 1, "mimosa": 1}
BASE = {"patchouli": 2, "musk": 2, "vanilla": 1, "vetiver": 1,
        "tonka": 1, "opoponax": 1}


def _blend(notes):
    return ", ".join(f"{name} {drops}" for name, drops in notes.items())


LINE = (
    f"In 30ml alcohol blend top {_blend(TOP)}; "
    f"heart {_blend(HEART)}; base {_blend(BASE)}. "
    "Macerate 4wks dark, shake daily, strain. "
    "Patch-test; never use undiluted."
)


def main() -> None:
    # The gate accepts UTF-8 text of 1 to 280 characters, not only whitespace.
    if not 1 <= len(LINE) <= 280 or not LINE.strip():
        raise ValueError("entry line must be 1-280 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
