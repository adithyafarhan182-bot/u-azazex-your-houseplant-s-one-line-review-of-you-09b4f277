"""Your Houseplant's One-Line Review of You.

Writes the plant's one-line performance review of its caretaker
to /output/entry.txt.
"""

import os

# The verdict: a star rating split between the care actually given
# and the confidence on display, proven by two exhibits — a month of
# misting lavished on the plastic neighbor, and a new leaf claimed
# as the caretaker's own photosynthesis.
LINE = (
    "Two stars — care: one, confidence: five. He misted my plastic "
    "neighbor all month, then photographed my new leaf like he'd "
    "photosynthesized it himself."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
