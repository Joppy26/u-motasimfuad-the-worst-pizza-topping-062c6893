"""u-motasimfuad-the-worst-pizza-topping-062c6893 entry: write one funny
line pitching the worst pizza topping to /output/entry.txt.

Deterministic: the line is a fixed string. No randomness, no clock, no
network, no input other than this file, so two runs write identical bytes.
Python 3.13, standard library only.
"""

import os

ENTRY = "New topping: a whole raw onion on your pizza, so it bullies you into crying before the first bite."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(ENTRY)}")
    if not ENTRY.strip():
        raise ValueError("entry must not be only white space")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
