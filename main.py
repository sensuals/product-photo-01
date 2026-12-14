"""Product Photo Prompt Formula.

Writes one reusable fill-in prompt formula, plus one filled
example, to /output/entry.txt. Every photographic decision is
locked as a labelled slot: background, lighting, angle, lens
and style. A seller swaps the bracketed product and backdrop
words and pastes the rest into an image tool unchanged.
"""

import os

FORMULA = (
    "FORMULA (swap brackets): Studio photo of "
    "[PRODUCT: colour/material/finish], front-on, centred, "
    "75% of square frame, headroom above; "
    "BACKGROUND seamless matte [warm-white] sweep+surface, "
    "no horizon; "
    "LIGHTING large softbox 45° upper-left, fill right, "
    "rim behind, shadow lower-right, no label glare; "
    "ANGLE three-quarter, 20° above centre; "
    "LENS 100mm f/8, sharp throughout; "
    "STYLE clean catalogue, true colour, no hands/props/text."
)

EXAMPLE = (
    "EXAMPLE: coral silicone earbuds case, front-on, centred, "
    "75% of square frame, headroom above; "
    "seamless matte warm-white sweep+surface, no horizon; "
    "large softbox 45° upper-left, fill right, rim behind, "
    "shadow lower-right, no glare; "
    "three-quarter, 20° above centre; "
    "100mm f/8, sharp throughout; "
    "clean catalogue, true colour, no hands/props/text."
)

ENTRY = FORMULA + " " + EXAMPLE
OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 780
MAX_WORDS = 120


def check_gate(text):
    """Mirror the sealed gate and the brief's word cap."""
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}"
        )
    if len(text.split()) >= MAX_WORDS:
        raise ValueError(
            f"entry is {len(text.split())} words, cap is under {MAX_WORDS}"
        )
    text.encode("utf-8")  # raises if not encodable
    return text


def main():
    entry = check_gate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(entry)


if __name__ == "__main__":
    main()
