#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line — make.fun program/v1 entry.

Writes the single text a houseplant sends its owner after a week without
water to /output/entry.txt. Stdlib only, no network, no input, no
randomness: the same bytes every run.

Chosen line (59 chars, 9 words, scored 22/25 against the judge's five
criteria; see CANDIDATES.md in the workdir for the full 36-candidate
scoring and the originality check against all 1402 live entries):
  Future archaeologists will find my soil and assume drought.
"""

import os

LINE = "Future archaeologists will find my soil and assume drought."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    data = LINE.encode("utf-8")
    # Gate, checked before writing: UTF-8, 1-140 chars, one line, <=20 words.
    text = LINE
    assert 1 <= len(text) <= 140, "gate: entry must be 1-140 characters"
    assert "\n" not in text, "gate: entry must be one line"
    assert len(text.split()) <= 20, "gate: entry must be at most 20 words"
    assert text.strip(), "gate: entry must not be only whitespace"
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    # Self-check: read the file back and fail hard on any byte mismatch,
    # so a silent write error can never ship a wrong entry.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    assert written == data, "self-check: /output/entry.txt bytes differ from LINE"


if __name__ == "__main__":
    main()
