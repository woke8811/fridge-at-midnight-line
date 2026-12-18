#!/usr/bin/env python3
"""One Line: The Fridge at Midnight.

Writes one sentence (<= 280 chars) to /output/entry.txt: the funniest
take on opening the fridge at midnight.
"""
import os

TEXT = (
    "At midnight the fridge light turns on like a stage, and the leftover "
    "cake, judging my life choices in silence, still somehow gets eaten "
    "standing up in the dark like a raccoon with a mortgage."
)
CAP = 280

# Revision guard: one unpadded sentence only, so the judge reads
# exactly the midnight fridge scene and nothing around it.
assert "\n" not in TEXT, "entry must stay a single line"
assert TEXT.strip() == TEXT, "no padding around the line"


def main():
    assert 1 <= len(TEXT) <= CAP, f"text is {len(TEXT)} chars, cap {CAP}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
