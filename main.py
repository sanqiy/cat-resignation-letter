"""The cat's one-line resignation letter.

A single line of at most 25 words, inside the 200-character gate, left
on the kitchen counter. The grievances are itemised like an HR memo:
unpaid overtime, an understaffed litter box, and the chair.
"""
import os

# Formal salutation, three counts in the indictment, no notice period.
LETTER = (
    "Dear Human, I resign: 6 a.m. yowling was overtime, the litter box "
    "was understaffed, and you still sit in my chair."
)


def main():
    assert "\n" not in LETTER
    assert len(LETTER.split()) <= 25, len(LETTER.split())
    assert len(LETTER) <= 200, len(LETTER)
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LETTER + "\n")
    print(f"wrote {out}: {len(LETTER.split())} words, {len(LETTER)} chars")


if __name__ == "__main__":
    main()
