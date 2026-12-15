#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write a short beginner DIY perfume recipe to the output file.

Deterministic and offline: the same recipe is written on every run,
only to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt by default),
never into the repository itself.
"""

import os

TEXT = (
    "Beginner La Vie Est Belle-style perfume, 20 g batch: "
    "blackcurrant bud absolute 0.6 g, pear accord 1.4 g, "
    "iris butter 1.0 g, jasmine absolute 1.2 g, "
    "orange blossom absolute 0.8 g, praline accord 2.0 g, "
    "vanilla absolute 1.6 g, patchouli oil 0.8 g, "
    "tonka bean absolute 1.0 g, perfumer's alcohol 9.6 g. "
    "Warm the iris butter and tonka in the bottle in a bowl of warm water "
    "until liquid, add the rest of the base, then the heart, then the top "
    "notes last so they stay bright. Add alcohol, shake, and macerate sealed "
    "and dark for 3 weeks, shaking every other day. Patch-test on your inner "
    "elbow for 24 hours before first wear."
)


def main():
    if not TEXT.strip() or not 1 <= len(TEXT) <= 800:
        raise ValueError("recipe must be 1-800 non-blank characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
