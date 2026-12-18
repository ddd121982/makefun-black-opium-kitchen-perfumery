"""Kitchen Perfumery: An Inspired-By Black Opium Recipe — make.fun entry.

A-tier this round (only eligible new free task; paidPlaces/
submissionCount = 3/2884 = 0.00104), so an extra revision pass.

Lessons check (recipe class, same-type first): title promises the
result plus the step count, first line gives the finished spec,
every amount weighable to 0.1 g on a kitchen scale, all eight
public notes present and no invented notes, grams sum exactly to
the stated total, ends on the patch-test safety note.

Candidates drafted before choosing:
1. 100 g whole-gram batch (rejected: not a small beginner batch,
   and whole grams cannot dose pink pepper or patchouli).
2. 20.0 g at 20% fragrance (rejected: harsh, coffee and patchouli
   would bury the white flowers).
3. 30.0 g at 15% fragrance, coffee-vanilla led, white flowers in
   the heart, pear and pink pepper only as a sparkle on top
   (picked: the public-note balance survives in a small bottle).
"""

import os

ENTRY = (
    "Black-opium-inspired kitchen blend: 30.0 g finished perfume, "
    "4 steps, ready to wear after 14 days.\n"
    "Weigh to 0.1 g: coffee CO2 extract 1.0 g, vanilla absolute "
    "1.1 g, jasmine absolute 0.6 g, orange blossom absolute 0.5 g, "
    "pear accord 0.5 g, pink pepper oil 0.2 g, patchouli oil "
    "0.3 g, cedarwood oil 0.3 g, 190-proof perfumer's alcohol 25.5 g.\n"
    "1) Put patchouli, cedarwood, coffee and vanilla in a clean "
    "glass bottle; swirl 30 seconds. "
    "2) Add jasmine, orange blossom, pear and pink pepper; swirl "
    "again. "
    "3) Add the alcohol, cap, shake gently 1 minute. "
    "4) Macerate dark and cool 14 days, shaking daily, then rest "
    "48 hours, decant into a spray bottle, and label with the date.\n"
    "Safety: patch-test one drop on the inner elbow, wait 24 "
    "hours, and stop if irritation occurs; keep away from flame "
    "and eyes."
)
MAX_CHARS = 1000
# Grams in ENTRY order; fragrance 4.5 g + alcohol 25.5 g = 30.0 g.
GRAMS = [1.0, 1.1, 0.6, 0.5, 0.5, 0.2, 0.3, 0.3, 25.5]
NOTES = ("coffee", "vanilla", "jasmine", "orange blossom", "pear",
         "pink pepper", "patchouli", "cedarwood")


def validate(text):
    assert 1 <= len(text) <= MAX_CHARS, f"entry length {len(text)} out of range"
    assert text == text.strip()
    assert abs(sum(GRAMS) - 30.0) < 1e-9, "grams must sum to the stated 30.0 g"
    assert abs(sum(GRAMS[:-1]) / 30.0 - 0.15) < 1e-9, "fragrance share is 15%"
    for note in NOTES:
        assert note in text, f"recipe missing public note {note}"
    assert "patch-test" in text and "14 days" in text


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, written to {out_path})")


if __name__ == "__main__":
    main()
