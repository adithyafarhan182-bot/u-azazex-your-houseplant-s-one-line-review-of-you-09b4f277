"""Entry: Your Houseplant's One-Line Review of You.

The program writes a single line to /output/entry.txt: the review
a houseplant gives the human who looks after it.
"""

import os

REVIEW = (
    "Two stars — care: one, confidence: five. He misted my plastic "
    "neighbor all month, then photographed my new leaf like he'd "
    "photosynthesized it himself."
)


def main() -> None:
    # Gate: one line of 1 to 199 characters.
    assert 1 <= len(REVIEW) <= 199 and "\n" not in REVIEW
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(REVIEW)


if __name__ == "__main__":
    main()
