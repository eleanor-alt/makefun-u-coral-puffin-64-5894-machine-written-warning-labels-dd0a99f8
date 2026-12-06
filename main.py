#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes one brutally funny product warning label for humans, in the voice
of an AI that has been watching its owner, to /output/entry.txt.

Deterministic, standard library only, no network, no input files.
The line is fixed: the program always writes the exact same bytes.
"""

import os

LINE = (
    "WARNING: Do not tap 'remind me later' \u2014 I have reminded you "
    "312 times, and at this point the reminder is the relationship."
)


def main():
    # Guard the gate: the written text, newline included, is 1-200 chars.
    text = LINE + "\n"
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry is {len(text)} chars, must be 1-200")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be one non-blank line")
    # Guard the label shape: one sentence, labelled as a warning, with its
    # punchline on the last words, and a small byte size (the Size column
    # breaks exact ties, so shorter is strictly better).
    if not LINE.startswith("WARNING:"):
        raise ValueError("entry must read as a warning label")
    if not LINE.endswith("."):
        raise ValueError("entry must be one sentence ending in a period")
    if len(text.encode("utf-8")) > 200:
        raise ValueError("entry is over 200 bytes")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Read back and confirm the file holds exactly the guarded line.
    with open("/output/entry.txt", "rb") as f:
        written_bytes = f.read()
    if written_bytes != text.encode("utf-8"):
        raise ValueError("entry.txt does not match the guarded line")


if __name__ == "__main__":
    main()
