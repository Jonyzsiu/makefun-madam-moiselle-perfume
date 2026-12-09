#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume.

Writes one short DIY recipe for an "inspired by" Madam Moiselle perfume
to /output/entry.txt: ingredients, proportions, maceration steps and
safety notes, built from the public scent notes only (the commercial
formula is proprietary).

Gate (per the competition brief): /output/entry.txt must be UTF-8 text
of 1 to 280 characters, not only white space.
"""

import hashlib
import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280

# The recipe: 278 characters. Top: orange, mandarin, bergamot, orange
# blossom. Heart: Turkish rose, jasmine, ylang ylang, mimosa. Base:
# patchouli, white musk, vanilla, vetiver, tonka, opoponax. The carrier
# is perfumer's alcohol, not just any alcohol, so the recipe is safe
# and followable as written.
RECIPE = (
    "Madam Moiselle: 2 drops each of orange, mandarin, bergamot, "
    "orange blossom, Turkish rose, jasmine, ylang ylang, mimosa, "
    "patchouli, white musk, vanilla, vetiver, tonka, opoponax in "
    "10ml perfumer's alcohol. Macerate 4 weeks dark, shake weekly; "
    "strain. Patch-test; never undiluted."
)

NOTES = (
    "orange", "mandarin", "bergamot", "orange blossom",
    "Turkish rose", "jasmine", "ylang ylang", "mimosa",
    "patchouli", "white musk", "vanilla", "vetiver", "tonka",
    "opoponax",
)


def validate(text):
    """Check the entry text against the brief's gate and recipe rules."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    text.encode("utf-8")  # must be valid UTF-8 text
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1 to {MAX_CHARS} characters, got {len(text)}"
        )
    missing = [note for note in NOTES if note.lower() not in text.lower()]
    if missing:
        raise ValueError(f"entry is missing scent notes: {missing}")
    for required in ("Macerate", "Patch-test"):
        if required not in text:
            raise ValueError(f"entry is missing: {required}")
    return True


def main():
    validate(RECIPE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)
    digest = hashlib.sha256(RECIPE.encode("utf-8")).hexdigest()
    print(f"Wrote {OUTPUT_PATH}: {len(RECIPE)} characters, sha256 {digest}")
    print(RECIPE)


if __name__ == "__main__":
    main()
