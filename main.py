"""Funniest Robot Vacuum Dating Bio.

Writes one single-line dating-app bio (a robot vacuum writing about
itself) to /output/entry.txt. Standard library only: the grading
sandbox installs nothing, so this file imports nothing but `os`.
"""

import os

BIO = (
    "My love language is bumping gently into your ankle at 2 a.m. "
    "and pretending it was an accident."
)


def main() -> None:
    # Gate (sealed scorer): /output/entry.txt must be UTF-8 text of
    # 1-160 characters, not only whitespace. Fail loudly here instead
    # of shipping an invalid entry.
    if not 1 <= len(BIO) <= 160 or not BIO.strip():
        raise ValueError(f"bio is {len(BIO)} characters, must be 1-160")
    # The joke's angle, in one idea: the vacuum's love language is the
    # thing it actually does every night — bump into ankles — reframed
    # as flirting, with the turn ("pretending it was an accident")
    # landing at the very end. No eaten-sock list, no "I suck" pun:
    # both are the field's obvious moves. 2 a.m. is when a vacuum
    # runs; the ankle is where it meets a human; the pretence is the
    # flirt. Short enough to repeat out loud (95 characters).
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(BIO)


if __name__ == "__main__":
    main()
