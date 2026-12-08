"""Your Houseplant's One-Line Review of You.

Imagine the plant by the window finally gets to review its human back,
restaurant-style: a star rating up front, then the evidence. Running
this drops that one line into /output/entry.txt.
"""

import os

# Why this line: the gap is the joke. Care scores one out of five, yet
# the human still takes credit for the one leaf that grew anyway — and
# the plastic neighbor getting misted all month is the proof.
REVIEW = (
    "Two stars — care: one, confidence: five. "
    "He misted my plastic neighbor all month, then photographed my new "
    "leaf like he'd photosynthesized it himself."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= 199, f"entry must be 1-199 chars, got {len(REVIEW)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")
    print(f"{len(REVIEW)} chars -> /output/entry.txt")
    print(REVIEW)


if __name__ == "__main__":
    main()
