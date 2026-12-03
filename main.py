#!/usr/bin/env python3
"""One-sentence late excuse entry for make.fun (program/v1).

Writes a single sentence (1-199 chars) to /output/entry.txt.
Pure Python 3.13 stdlib.
"""
import os

ENTRY = (
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 199 chars, one
    # sentence, not only whitespace. This line is 160 chars, one sentence.
    "I was on time until my GPS rerouted me through a parade, a wedding, "
    "and what I can only describe as a goose-related incident \u2014 "
    "the meeting never stood a chance."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 199, f"entry length {len(text)} out of gate"
    assert text.count(".") == 1, "entry must be a single sentence"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
