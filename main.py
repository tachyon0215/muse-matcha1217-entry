"""Iced matcha latte recipe in grams.

Picked from six candidates scored against the judge brief (see
SELECTION.md): 4g matcha to 160g milk stays vivid over ice, honey
dissolves in the warm whisked matcha, and 75C water avoids bitterness.
"""

import os

# Revision pass: dropped the separate ingredient block (quantities now
# sit inside the steps, in order), made the whisking concrete (fast M
# motion, 20 seconds) and the layering explicit (slow pour over ice).
TEXT = (
    "Iced Matcha Latte (1 glass)\n"
    "Sift 4g ceremonial matcha into a bowl. Add 50g water at 75C and "
    "10g honey; whisk in a fast M motion for 20 seconds until smooth "
    "and lightly foamy, with no clumps.\n"
    "Fill a glass with 120g ice, pour in 160g cold milk, then slowly "
    "pour the matcha over the ice so it layers. Stir before drinking.\n"
    "Tip: 75C water, never boiling, keeps matcha sweet, not bitter; "
    "4g to 160g milk stays vivid over ice."
)

assert 1 <= len(TEXT) <= 500
for word in ("matcha", "water", "milk", "honey"):
    assert word in TEXT


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
